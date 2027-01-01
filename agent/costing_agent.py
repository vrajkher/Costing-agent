#!/usr/bin/env python3
"""Kothi Steel Limited, Godhra - specialist costing agent (DRAFT FOR CMA REVIEW).

End-to-end local flow:
  inputs -> validation rules -> cost-centre allocation -> product costing
  -> comparison with the company's own costing sheets -> reconciliation -> draft report.

The program only reads the company files in data/company_source/. It never signs,
files, emails or uploads anything. Every output is a draft for CMA review.
"""
import argparse, csv, datetime, hashlib, json, os, re, sys
from collections import Counter

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data", "company_source")

FILES = {
    "workings": "01_costing_workings.xlsx",
    "annexure": "02_cost_audit_annexure.xlsx",
    "policy": "03_cost_accounting_policy_converted.xlsx",
    "tb": "04_input_trial_balance.xlsx",
    "summary": "05_input_sales_excise_vat_rm_summary.xlsx",
    "godhra_casting": "06_input_godhra_billet_and_casting_sales.xlsx",
    "godhra": "07_input_godhra_billet_sales.xlsx",
    "awakhal": "08_input_awakhal_billet_sales.xlsx",
    "noname": "09_input_billet_sales_plant_not_named.xlsx",
    "combined": "10_input_combined_billet_sales.xlsx",
    "tmt": "11_input_tmt_sales.xlsx",
}

CENTRES = ["G", "H", "I", "J", "K", "L", "M", "N", "O"]
CENTRE_NAMES = {
    "G": "Godhra Rolling Mill (CTD Bars)", "H": "Godhra Plant (Ingots, CI Mould, Casting, Billets)",
    "I": "Shreejal Plant, Awakhal (Billets)", "J": "Narmada Plant, Mamsa (Billets & TMT)",
    "K": "Godhra Power", "L": "Godhra Factory Overheads", "M": "Common Admin Overheads",
    "N": "Common Selling & Distribution Overheads", "O": "Common Financial Overheads",
}
PRODUCTS = [
    # key, name, costing row, plant
    ("ingots", "M.S. Ingots (Godhra)", 31, "Godhra"),
    ("casting", "Casting (Godhra)", 32, "Godhra"),
    ("cimould", "C.I. Mould (Godhra)", 33, "Godhra"),
    ("billets_g", "Billets (Godhra)", 34, "Godhra"),
    ("ctd", "CTD Bars (Godhra)", 38, "Godhra"),
    ("billets_a", "Billets (Awakhal)", 40, "Awakhal"),
    ("billets_m", "Billets (Mamsa)", 42, "Mamsa"),
    ("tmt", "TMT Bars (Mamsa)", 44, "Mamsa"),
]
COST_ROW = {"ingots": 7, "casting": 8, "cimould": 9, "billets_g": 10, "ctd": 15,
            "billets_a": 17, "billets_m": 19, "tmt": 21}


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ---------------------------------------------------------------- loading
class Books:
    def __init__(self, data_dir):
        self.dir = data_dir
        self.v, self.f = {}, {}
        self.hashes = {}
        for k, name in FILES.items():
            p = os.path.join(data_dir, name)
            if not os.path.exists(p):
                raise FileNotFoundError(p)
            self.hashes[name] = sha256(p)
            self.v[k] = openpyxl.load_workbook(p, data_only=True)
            self.f[k] = openpyxl.load_workbook(p, data_only=False)

    def val(self, book, sheet, cell):
        return self.v[book][sheet][cell].value

    def n(self, book, sheet, cell):
        return num(self.val(book, sheet, cell))

    def formula(self, book, sheet, cell):
        v = self.f[book][sheet][cell].value
        return v if isinstance(v, str) and v.startswith("=") else None


# ---------------------------------------------------------------- ledgers
def read_ledger(ws):
    rows = list(ws.iter_rows(values_only=True))
    hdr = None
    for i, r in enumerate(rows):
        if r and any(isinstance(x, str) and x.strip() == "Date" for x in r):
            hdr = i
            break
    header = [str(x).strip() if x is not None else "" for x in rows[hdr]]
    tx, totals = [], None
    for i, r in enumerate(rows[hdr + 1:], start=hdr + 1):
        if isinstance(r[0], datetime.datetime):
            tx.append({"row": i + 1, "date": r[0], "party": r[1], "vtype": r[2], "vch": r[3],
                       "qty": r[4], "value": r[7], "gross": r[8], "salescol": r[9],
                       "excise": r[10] if len(r) > 10 else None})
        elif r and any(isinstance(x, str) and "grand total" in x.lower() for x in r[:2]):
            totals = {"row": i + 1, "qty": r[4], "value": r[7], "gross": r[8], "salescol": r[9],
                      "excise": r[10] if len(r) > 10 else None}
    qty = sum(num(t["qty"]) for t in tx)
    value = sum(num(t["value"]) for t in tx)
    salescol = sum(num(t["salescol"]) for t in tx)
    excise = sum(num(t["excise"]) for t in tx)
    neg = [t for t in tx if num(t["qty"]) < 0 or num(t["value"]) < 0]
    noqty = [t for t in tx if t["qty"] in (None, 0)]
    return {"sheet": ws.title, "header": header, "tx": tx, "grand_total_row": totals,
            "lines": len(tx), "qty": round(qty, 3), "value": round(value, 2),
            "salescol": round(salescol, 2), "excise": round(excise, 2),
            "negative_lines": len(neg), "lines_without_qty": [(t["row"], t["party"], t["vtype"]) for t in noqty],
            "voucher_types": dict(Counter(t["vtype"] for t in tx)),
            "date_from": min(t["date"] for t in tx).date().isoformat() if tx else None,
            "date_to": max(t["date"] for t in tx).date().isoformat() if tx else None}


def tkey(t):
    return (t["date"], str(t["vtype"]), str(t["vch"]), t["qty"], t["value"], str(t["party"]))


def load_ledgers(b):
    L = {}
    wb = b.v["godhra_casting"]
    L["godhra_billet_dup"] = read_ledger(wb["Billet Godhra"])
    L["casting"] = read_ledger(wb["Sales of Casting"])
    L["godhra_billet"] = read_ledger(b.v["godhra"].worksheets[0])
    L["awakhal_billet"] = read_ledger(b.v["awakhal"].worksheets[0])
    L["noname_billet"] = read_ledger(b.v["noname"].worksheets[0])
    L["combined_billet"] = read_ledger(b.v["combined"].worksheets[0])
    L["tmt"] = read_ledger(b.v["tmt"].worksheets[0])
    return L


# ---------------------------------------------------------------- trial balance
def load_tb(b):
    ws = b.v["tb"]["Trial Balance"]
    tb = {}
    for r in ws.iter_rows(min_row=11, values_only=True):
        if r[0] is None:
            continue
        name = str(r[0]).strip()
        tb.setdefault(name, {"opening": num(r[1]), "debit": num(r[2]), "credit": num(r[3]), "closing": num(r[4])})
    return tb


def tb_net(tb, name):
    """Net expense (debit positive) or income (credit negative) from closing balance."""
    if name not in tb:
        return None
    return tb[name]["closing"]


# ---------------------------------------------------------------- summary input
def load_summary(b):
    s = b.v["summary"]["Print"]
    g = lambda c: s[c].value
    out = {
        "year": g("C1"),
        "products": {},
        "vat": {"input": num(g("E21")), "output": num(g("E22")), "paid": num(g("E23"))},
        "rm_awakhal": {"opening": num(g("E26")), "purchase": num(g("F26")), "closing": num(g("G26")), "consumed": num(g("H26"))},
        "rm_mamsa": {"opening": num(g("E27")), "purchase": num(g("F27")), "closing": num(g("G27")), "consumed": num(g("H27"))},
        "notes": [str(g(f"C{r}")) for r in range(31, 40) if g(f"C{r}")],
        "grand_sales": num(g("G17")), "grand_excise": num(g("H17")),
    }
    for r in range(7, 17):
        out["products"][r] = {"name": g(f"C{r}"), "qty": g(f"F{r}"), "net_sales": num(g(f"G{r}")), "excise": num(g(f"H{r}"))}
    return out


# ---------------------------------------------------------------- company workings inputs
def load_company_inputs(b):
    """Inputs that exist only inside the company's workings workbook (Qty./Control/Costing)."""
    Q = lambda c: b.n("workings", "Qty.", c)
    C = lambda c: b.n("workings", "Control", c)
    K = lambda c: b.n("workings", "Costing", c)
    inp = {
        "rm_qty": {
            "opening": {"godhra": Q("C11"), "ctd": Q("G11"), "awakhal": Q("H11"), "mamsa": Q("I11"), "company": Q("K11")},
            "purchases": {"godhra": Q("C13"), "ctd": Q("G13"), "awakhal": Q("H13"), "mamsa": Q("I13"), "company": Q("K13")},
            "sales": {"godhra": -Q("C14"), "awakhal": -Q("H14"), "mamsa": -Q("I14"), "company": -Q("K14")},
            "closing": {"godhra": -Q("C16"), "awakhal": -Q("H16"), "mamsa": -Q("I16"), "company": -Q("K16")},
        },
        "production": {"ingots": Q("D34"), "casting": Q("E34"), "cimould": Q("F34"), "billets_g": Q("H34"),
                       "billets_a": Q("I34"), "billets_m": Q("J34"), "tmt": Q("K34"), "ctd": Q("G34")},
        "fg_opening_qty": {"ingots": Q("D36"), "casting": Q("E36"), "cimould": Q("F36"), "billets_g": Q("H36"),
                           "billets_a": Q("I36"), "billets_m": Q("J36"), "tmt": Q("K36"), "ctd": Q("G36")},
        "fg_closing_qty": {"ingots": -Q("D38"), "casting": -Q("E38"), "cimould": -Q("F38"), "billets_g": -Q("H38"),
                           "billets_a": -Q("I38"), "billets_m": -Q("J38"), "tmt": -Q("K38"), "ctd": -Q("G38")},
        "rm_weight": {"ingots": Q("D65"), "casting": Q("E65"), "cimould": Q("F65"), "ctd": Q("G65"),
                      "billets_g": Q("H65"), "billets_a": Q("I65"), "billets_m": Q("J65"), "tmt": Q("K65")},
        "staff": {c: C(f"{c}9") for c in CENTRES},
        "workers": {c: C(f"{c}10") for c in CENTRES},
        "stores_pct": {c: C(f"{c}11") for c in CENTRES},
        "power_units_total": C("F120"),
        "power_pct": {"L": C("L121"), "M": C("M121"), "G": C("G121")},
        "fg_opening_value": {}, "fg_closing_extra": {},
    }
    for key, _, row, _ in PRODUCTS:
        inp["fg_opening_value"][key] = K(f"H{row}")
    # closing-stock additions written into the formulas of Costing column J
    for key, _, row, _ in PRODUCTS:
        f = b.formula("workings", "Costing", f"J{row}") or ""
        m = re.search(r"\)\s*\*\s*I\d+\s*\+\s*\(?([0-9\.\*\s]+)\)?\s*$", f)
        extra = 0.0
        if m:
            expr = m.group(1).strip()
            if re.fullmatch(r"[0-9\.\*\s]+", expr):
                extra = 1.0
                for part in expr.split("*"):
                    extra *= float(part)
        inp["fg_closing_extra"][key] = {"amount": extra, "formula": f}
    return inp


# ---------------------------------------------------------------- control allocation
def allocate_control(b, inp):
    """Rebuild Control sheet allocation (Proforma F) from the P&L column and the allocation bases."""
    C = lambda c: b.n("workings", "Control", c)
    staff, workers, stores = inp["staff"], inp["workers"], inp["stores_pct"]
    tot_staff = sum(staff.values())
    tot_sw = tot_staff + sum(workers.values())
    tot_stores = sum(stores.values())
    rows = {}
    rebuilt = {}
    diffs = []

    def base_row(r):
        return {"C": C(f"C{r}"), "D": C(f"D{r}"), "E": C(f"E{r}")}

    def put(r, alloc, label, basis):
        d = base_row(r)
        F = d["C"] - d["D"] - d["E"]
        full = {c: 0.0 for c in CENTRES}
        full.update(alloc)
        rebuilt[r] = {"label": label, "basis": basis, "C": d["C"], "D": d["D"], "E": d["E"], "F": F, **full}
        for c in CENTRES + ["F"]:
            comp = C(f"{c}{r}")
            mine = F if c == "F" else full[c]
            if abs(comp - mine) > 0.01:
                diffs.append({"row": r, "label": label, "cell": f"{c}{r}", "company": comp, "rebuilt": mine, "diff": comp - mine})

    def by_staff(r, F):
        return {c: F / tot_staff * staff[c] for c in CENTRES}

    def by_sw(r, F):
        return {c: F / tot_sw * (staff[c] + workers[c]) for c in CENTRES}

    def residual_H(alloc):
        alloc = dict(alloc)
        alloc["H"] = 0.0
        alloc["H"] = sum(alloc.get("_F", [0]))  # placeholder replaced by caller
        return alloc

    # Row 13 raw materials: Godhra = total - Awakhal - Mamsa (plant split given in I13, J13)
    d = base_row(13)
    r13 = {"E": d["C"] - C("I13") - C("J13"), "I": C("I13"), "J": C("J13")}
    rebuilt[13] = {"label": "Raw Materials - Total", "basis": "Plant split given by company (Awakhal I13, Mamsa J13); Godhra = balance, shown as direct treatment (column E)",
                   "C": d["C"], "D": d["D"], "E": r13["E"], "F": C("I13") + C("J13"), **{c: 0.0 for c in CENTRES}, "I": C("I13"), "J": C("J13")}
    for c, mine in [("E", r13["E"]), ("I", C("I13")), ("J", C("J13"))]:
        if abs(C(f"{c}13") - mine) > 0.01:
            diffs.append({"row": 13, "label": "Raw Materials - Total", "cell": f"{c}13", "company": C(f"{c}13"), "rebuilt": mine, "diff": C(f"{c}13") - mine})
    _unused = (None,
        "Plant split given by company (Awakhal I13, Mamsa J13); Godhra = balance")
    put(15, {}, "Share Trading", "Not for costing" if C("D15") else "-")

    for r, label, kind in [(17, "Salaries & Wages", "staff"), (19, "PF and Leave Encashments", "staff"),
                           (20, "Staff and Labour Welfare", "sw_Jratio"), (21, "Bonus", "sw_Jratio")]:
        d = base_row(r)
        F = d["C"] - d["D"] - d["E"]
        alloc = by_staff(r, F) if kind == "staff" else by_sw(r, F)
        if kind != "staff":
            alloc["J"] = rebuilt[17]["J"] / rebuilt[17]["F"] * F
        alloc["H"] = 0.0
        alloc["H"] = F - sum(alloc[c] for c in CENTRES if c != "H")
        put(r, alloc, label, {"staff": "Staff numbers", "staff_Jratio": "Staff numbers; Mamsa in salary ratio",
                              "sw_Jratio": "Staff + workers; Mamsa in salary ratio"}[kind])
    for r, label, col in [(18, "Director Salary", "M"), (22, "Gratuity", "M")]:
        d = base_row(r)
        put(r, {col: d["C"] - d["D"] - d["E"]}, label, "All to Admin")

    # section 4 onwards: explicit mapping of where each expense goes (as in the company's Control sheet)
    direct_map = {
        25: ("stores", "Stores & Spares"),
        26: ("power", "Power"),
        27: ({"L": 0.5, "N": 0.5}, "Fuel - Furnace Oil / Diesel (Truck)"),
        28: ({"H": 1}, "Labour Charges (Godhra Plant)"),
        29: ("notcost", "Donations & Gifts"),
        30: ({"M": 1}, "Rates & Taxes"),
        31: ({"M": 1}, "Legal & Professional Charges"),
        32: ({"L": 1}, "Hire charges of lifting crane"),
        33: ({"H": 1}, "Repairs & Maintenance - Plant"),
        34: ({"M": 1}, "Repairs & Maintenance - Others"),
        35: ({"M": 1}, "Compensation Cess"),
        36: ({"L": 1}, "Water Exps."),
        37: ({"L": 1}, "Rent of portacryo tank - Godhra"),
        38: ({"M": 1}, "Travelling Exps."),
        39: ({"M": 1}, "Auditor's Remuneration"),
        40: ({"M": 1}, "Telephone, Postage, Communication"),
        41: ({"M": 1}, "Insurance Charges"),
        42: ({"N": 1}, "Freight & Octroi on Sales"),
        43: ("notcost", "Loss on Sale of Vehicles & Fixed Assets"),
        44: ({"O": 1}, "Bank Charges & Commission"),
        45: ({"M": 1}, "Misc. Exps."),
        46: ("directE", "Insurance Charges - Marine"),
        47: ("directE", "Discount & Commission"),
        48: ({"N": 1}, "Freight - Misc."),
        49: ({"M": 1}, "Professional Tax"),
        50: ({"M": 1}, "Penalty"),
        51: ({"M": 1}, "Swachh Bharat Cess 0.5% & KKC"),
        52: ({"L": 1}, "Rent - Land"),
        53: ("directE", "Sales Tax - Purchase"),
        54: ({"N": 1}, "Vat Exps."),
        55: ({"N": 1}, "Advt. Exps."),
        56: ("notcost", "Income Tax exps."),
        57: ({"O": 1}, "Interest on Excise duty & Income tax"),
        58: ("security", "Security Expenses"),
        59: ({"O": 1}, "Interest"),
        60: ({"I": 1}, "Rent - Shreejal Plant - Awakhal"),
        61: ({"J": 1}, "Rent - Narmada Plant - Mamsa"),
        62: ({"M": 1}, "Vehicle Exps."),
        63: ("notcost", "Bad Debt / Balance W/Off"),
        64: ("notcost", "Preliminary Expenses Written Off"),
        65: ({"N": 1}, "Shortage Of Finished Goods"),
        66: ({"N": 1}, "Service Tax on Freight Outward"),
    }
    for r, (where, label) in direct_map.items():
        d = base_row(r)
        F = d["C"] - d["D"] - d["E"]
        if where == "notcost" or where == "directE":
            put(r, {}, label, "Not for costing" if where == "notcost" else "Direct treatment (column E)")
        elif where == "stores":
            put(r, {c: F / tot_stores * stores[c] for c in CENTRES}, label, "Stores consumption %")
        elif where == "power":
            put(r, {"I": C("I26"), "J": C("J26"), "K": F - C("I26") - C("J26")}, label,
                "Awakhal and Mamsa power given directly; Godhra power = balance")
        elif where == "security":
            put(r, {"I": C("I58"), "J": C("J58"), "L": F - C("I58") - C("J58")}, label,
                "Awakhal and Mamsa security given directly; balance to Godhra factory overheads")
        else:
            put(r, {c: F * p for c, p in where.items()}, label, "Direct to " + ", ".join(CENTRE_NAMES[c] for c in where))

    # excise rows 69-76: direct treatment (column E), plant split for billets
    for r in range(69, 77):
        label = b.val("workings", "Control", f"B{r}")
        d = base_row(r)
        alloc = {}
        if r == 74:
            alloc = {"I": C("I74"), "J": C("J74")}
        elif r == 75:
            alloc = {"J": d["C"] - d["D"] - d["E"]}
        elif r == 76:
            alloc = {"I": C("I76")}
        put(r, alloc, str(label).strip(), "Excise duty: direct treatment / plant split")
    dep_map = {80: "L", 81: "H", 82: "M", 83: "K", 84: "M", 85: "M", 86: "N", 87: "N", 88: "L", 89: "L", 90: "M", 91: "notcost"}
    for r, col in dep_map.items():
        label = "Depreciation " + str(b.val("workings", "Control", f"B{r}")).strip()
        d = base_row(r)
        put(r, {} if col == "notcost" else {col: d["C"] - d["D"] - d["E"]}, label,
            "Not for costing (closed rolling mill)" if col == "notcost" else "By nature and use of asset")
    for r, col, kind in [(95, "E", "directE"), (96, "E", "directE"), (97, "E", "directE"), (98, "E", "directE")]:
        put(r, {}, str(b.val("workings", "Control", f"B{r}")).strip(), "Sales: direct treatment")
    d = base_row(99)
    put(99, {"H": d["C"] - d["D"] - d["E"] - C("I99") - C("J99"), "I": C("I99"), "J": C("J99")}, "Sales Billets", "Plant split given")
    put(100, {"J": C("C100")}, "Sales TMT Bars", "Mamsa")
    put(101, {}, "Others Scrap sales (P&M)", "Not for costing")
    d = base_row(102)
    put(102, {"H": d["C"] - d["D"] - d["E"] - C("I102") - C("J102"), "I": C("I102"), "J": C("J102")}, "Sales Raw Materials", "Plant split (Awakhal 11%)")
    for r, col, kind in [(106, "O", "fin"), (107, "notcost", "notcost"), (108, "notcost", "notcost"), (109, "notcost", "notcost"),
                         (110, "O", "fin"), (111, "notcost", "notcost"), (112, "notcost", "notcost")]:
        d = base_row(r)
        put(r, {} if col == "notcost" else {col: d["C"] - d["D"] - d["E"]},
            str(b.val("workings", "Control", f"B{r}")).strip(), "Not for costing" if col == "notcost" else "Financial overheads")

    # subtotals used by product costing
    def subtotal(r, members, label):
        rr = {c: sum(rebuilt[m][c] for m in members) for c in ["C", "D", "E", "F"] + CENTRES}
        rebuilt[r] = {"label": label, "basis": "subtotal", **rr}
        for c in ["C"] + CENTRES:
            if abs(C(f"{c}{r}") - rr[c]) > 0.01:
                diffs.append({"row": r, "label": label, "cell": f"{c}{r}", "company": C(f"{c}{r}"), "rebuilt": rr[c], "diff": C(f"{c}{r}") - rr[c]})
    subtotal(23, [17, 18, 19, 20, 21, 22], "Employee cost sub total")
    subtotal(92, list(range(80, 92)), "Depreciation sub total")

    # totals per column before secondary allocation
    tot = {c: 0.0 for c in ["C", "D", "E", "F"] + CENTRES}
    for r, rr in rebuilt.items():
        if rr.get("basis") == "subtotal":
            continue
        for c in tot:
            tot[c] += rr[c]
    margin = {c: -tot[c] for c in tot}  # income negative, expense positive -> margin = -(sum)
    # secondary allocation: power
    pp = inp["power_pct"]
    pct = {"G": pp["G"], "L": pp["L"], "M": pp["M"]}
    pct["H"] = 100 - pct["G"] - pct["L"] - pct["M"]
    power_pool = -margin["K"]
    power_alloc = {c: -power_pool * pct[c] / 100 for c in ["G", "H", "L", "M"]}
    power_alloc["K"] = power_pool
    after_power = dict(margin)
    for c, v in power_alloc.items():
        after_power[c] += v
    # factory overheads on conversion cost basis (here: Godhra plant only, since rolling mill is zero)
    basis = {c: -after_power[c] for c in ["G", "H"]}
    foh_pool = -(after_power["L"])
    foh_alloc = {c: -foh_pool * basis[c] / sum(basis.values()) if sum(basis.values()) else 0.0 for c in ["G", "H"]}
    foh_alloc["L"] = foh_pool
    final = dict(after_power)
    for c, v in foh_alloc.items():
        final[c] += v
    company_final = {c: C(f"{c}130") for c in ["C", "D", "E", "F"] + CENTRES}
    company_margin = {c: C(f"{c}114") for c in ["C", "D", "E", "F"] + CENTRES}
    for c in company_margin:
        if abs(company_margin[c] - margin[c]) > 0.01:
            diffs.append({"row": 114, "label": "Margin before secondary allocation", "cell": f"{c}114",
                          "company": company_margin[c], "rebuilt": margin[c], "diff": company_margin[c] - margin[c]})
    for c in company_final:
        if abs(company_final[c] - final[c]) > 0.01:
            diffs.append({"row": 130, "label": "Total after power and factory overhead allocation", "cell": f"{c}130",
                          "company": company_final[c], "rebuilt": final[c], "diff": company_final[c] - final[c]})
    return {"rows": rebuilt, "margin_before": margin, "power_pct": pct, "power_alloc": power_alloc,
            "foh_alloc": foh_alloc, "final": final, "company_final": company_final, "diffs": diffs,
            "bases": {"staff_total": tot_staff, "staff_workers_total": tot_sw, "stores_pct_total": tot_stores}}


# ---------------------------------------------------------------- quantities and product costing
def compute_quantities(inp):
    rm = inp["rm_qty"]
    consumed = {}
    for p in ["godhra", "awakhal", "mamsa"]:
        consumed[p] = rm["opening"][p] + rm["purchases"][p] - rm["sales"].get(p, 0) - rm["closing"][p]
    consumed["ctd"] = rm["opening"]["ctd"] + rm["purchases"]["ctd"]
    consumed["company"] = rm["opening"]["company"] + rm["purchases"]["company"] - rm["sales"]["company"] - rm["closing"]["company"]
    prod = inp["production"]
    godhra_prod = prod["ingots"] + prod["casting"] + prod["cimould"] + prod["billets_g"]
    rm_prod = {}
    for k in ["ingots", "casting", "cimould", "billets_g"]:
        rm_prod[k] = consumed["godhra"] / godhra_prod * prod[k] if godhra_prod else 0.0
    rm_prod["billets_a"] = consumed["awakhal"]
    mm = prod["billets_m"] + prod["tmt"]
    rm_prod["billets_m"] = consumed["mamsa"] / mm * prod["billets_m"] if mm else 0.0
    rm_prod["tmt"] = consumed["mamsa"] / mm * prod["tmt"] if mm else 0.0
    rm_prod["ctd"] = consumed["ctd"]
    sold = {}
    for k in prod:
        sold[k] = prod[k] + inp["fg_opening_qty"][k] - inp["fg_closing_qty"][k]
    burning = {"godhra": consumed["godhra"] - godhra_prod, "awakhal": consumed["awakhal"] - prod["billets_a"],
               "mamsa": consumed["mamsa"] - mm}
    return {"rm_consumed": consumed, "rm_consumed_by_product": rm_prod, "sold": sold, "burning_loss": burning,
            "godhra_production": godhra_prod, "mamsa_production": mm,
            "total_production": godhra_prod + prod["billets_a"] + mm + prod["ctd"]}


def compute_products(b, inp, ctrl, qty):
    C = lambda c: b.n("workings", "Control", c)
    rows = ctrl["rows"]
    fin = ctrl["final"]
    # RM cost pools
    godhra_rm_net = rows[13]["E"] + rows[102]["E"] + rows[76]["E"]
    awakhal_rm_net = rows[13]["I"] + rows[102]["I"] + rows[76]["I"]
    mamsa_rm_net = rows[13]["J"] + rows[102]["J"] + rows[76]["J"]
    w = inp["rm_weight"]
    prod = inp["production"]
    godhra_keys = ["ingots", "casting", "cimould", "billets_g"]
    eq_g = {k: prod[k] * w[k] for k in godhra_keys}
    eq_g_total = sum(eq_g.values())
    eq_m = {"billets_m": prod["billets_m"] * w["billets_m"], "tmt": prod["tmt"] * w["tmt"]}
    eq_m_total = sum(eq_m.values())
    rm_cost = {k: godhra_rm_net / eq_g_total * eq_g[k] if eq_g_total else 0.0 for k in godhra_keys}
    rm_cost["billets_a"] = awakhal_rm_net
    for k in eq_m:
        rm_cost[k] = mamsa_rm_net / eq_m_total * eq_m[k] if eq_m_total else 0.0
    rm_cost["ctd"] = 0.0

    # cost centre pools (positive costs)
    g_pool = {
        "salaries": rows[23]["H"] + rows[28]["H"],
        "power": -ctrl["power_alloc"]["H"],
        "stores": rows[25]["H"],
        "repairs": rows[33]["H"],
        "depreciation": sum(rows[r]["H"] for r in range(80, 92) if r in rows),
        "factory_oh": -ctrl["foh_alloc"]["H"],
    }
    g_prod_total = sum(prod[k] for k in godhra_keys)
    res = {}
    for k in godhra_keys:
        share = prod[k] / g_prod_total if g_prod_total else 0.0
        d = {"rm_cost": rm_cost[k]}
        for comp in ["salaries", "power", "stores", "repairs", "depreciation"]:
            d[comp] = g_pool[comp] * share
        d["direct_expenses"] = 0.0
        res[k] = d
    base_total = sum(rm_cost[k] + sum(res[k][c] for c in ["salaries", "power", "stores", "direct_expenses", "repairs", "depreciation"]) for k in godhra_keys)
    for k in godhra_keys:
        d = res[k]
        bsum = d["rm_cost"] + sum(d[c] for c in ["salaries", "power", "stores", "direct_expenses", "repairs", "depreciation"])
        d["factory_oh"] = g_pool["factory_oh"] * bsum / base_total if base_total else 0.0
        d["recoveries"] = 0.0
    # CTD
    res["ctd"] = {"rm_cost": 0.0, "salaries": rows[23]["G"], "power": -ctrl["power_alloc"].get("G", 0.0), "stores": rows[25]["G"],
                  "direct_expenses": rows[28]["G"], "repairs": rows[33]["G"], "depreciation": sum(rows[r]["G"] for r in range(80, 92) if r in rows),
                  "factory_oh": -ctrl["foh_alloc"].get("G", 0.0), "recoveries": 0.0}
    # Awakhal: direct from centre I
    res["billets_a"] = {"rm_cost": rm_cost["billets_a"], "salaries": rows[23]["I"], "power": rows[26]["I"], "stores": rows[25]["I"],
                        "direct_expenses": rows[60]["I"], "repairs": rows[33]["I"],
                        "depreciation": sum(rows[r]["I"] for r in range(80, 92) if r in rows), "factory_oh": rows[58]["I"], "recoveries": 0.0}
    # Mamsa: centre J split by production
    mm = prod["billets_m"] + prod["tmt"]
    for k in ["billets_m", "tmt"]:
        s = prod[k] / mm if mm else 0.0
        res[k] = {"rm_cost": rm_cost[k], "salaries": rows[23]["J"] * s, "power": rows[26]["J"] * s, "stores": rows[25]["J"] * s,
                  "direct_expenses": rows[61]["J"] * s, "repairs": 0.0, "depreciation": 0.0, "factory_oh": rows[58]["J"] * s, "recoveries": 0.0}
    comps = ["rm_cost", "salaries", "power", "stores", "direct_expenses", "repairs", "depreciation", "factory_oh", "recoveries"]
    for k, d in res.items():
        d["cost_of_production"] = sum(d[c] for c in comps)
        d["production_qty"] = prod[k]
        d["cop_per_mt"] = d["cost_of_production"] / prod[k] if prod[k] else None

    # finished goods movement and overheads
    admin_total = -fin["M"]
    sd_total = -fin["N"]
    fin_total = -fin["O"]
    # net sales realisation per product from Control
    net_sales = {
        "ingots": -(C("C95") + C("C69")), "casting": -(C("C96") + C("C70")), "cimould": -(C("C97") + C("C71")),
        "ctd": -(C("C98") + C("C72")),
        "billets_g": -(C("E99") + C("E74")), "billets_a": -(C("I99") + C("I74")), "billets_m": -(C("J99") + C("J74")),
        "tmt": -(C("J100") + C("J75")),
    }
    for k, d in res.items():
        d["opening_qty"] = inp["fg_opening_qty"][k]
        d["closing_qty"] = inp["fg_closing_qty"][k]
        d["opening_value"] = inp["fg_opening_value"][k]
        avail_q = d["production_qty"] + d["opening_qty"]
        avg = (d["cost_of_production"] + d["opening_value"]) / avail_q if avail_q else 0.0
        d["avg_cost_per_mt"] = avg
        d["closing_extra"] = inp["fg_closing_extra"][k]["amount"]
        d["closing_value"] = avg * d["closing_qty"] + d["closing_extra"]
        d["sold_qty"] = qty["sold"][k]
        d["cogs"] = d["cost_of_production"] + d["opening_value"] - d["closing_value"]
        d["net_sales"] = net_sales[k]
    cogs_total = sum(d["cogs"] for d in res.values())
    sales_total = sum(d["net_sales"] for d in res.values())
    for k, d in res.items():
        d["admin"] = admin_total / cogs_total * d["cogs"] if cogs_total else 0.0
    for k, d in res.items():
        d["selling"] = sd_total / sales_total * d["net_sales"] if sales_total else 0.0
    before_fin = sum(d["cogs"] + d["admin"] + d["selling"] for d in res.values())
    for k, d in res.items():
        d["finance"] = fin_total / before_fin * (d["cogs"] + d["admin"] + d["selling"]) if before_fin else 0.0
        d["cost_of_sales"] = d["cogs"] + d["admin"] + d["selling"] + d["finance"]
        d["margin"] = d["net_sales"] - d["cost_of_sales"]
        d["cos_per_mt"] = d["cost_of_sales"] / d["sold_qty"] if d["sold_qty"] else None
    totals = {c: sum(d[c] for d in res.values()) for c in comps + ["cost_of_production", "opening_value", "closing_value", "cogs",
                                                                   "admin", "selling", "finance", "cost_of_sales", "net_sales", "margin"]}
    totals["production_qty"] = sum(d["production_qty"] for d in res.values())
    totals["opening_qty"] = sum(d["opening_qty"] for d in res.values())
    totals["closing_qty"] = sum(d["closing_qty"] for d in res.values())
    totals["sold_qty"] = sum(d["sold_qty"] for d in res.values())
    pools = {"godhra_rm_net": godhra_rm_net, "awakhal_rm_net": awakhal_rm_net, "mamsa_rm_net": mamsa_rm_net,
             "admin_total": admin_total, "sd_total": sd_total, "finance_total": fin_total, "godhra_pool": g_pool}
    return {"products": res, "totals": totals, "pools": pools}


def rows_sum(rows, rr, col):
    return sum(rows[r][col] for r in rr if r in rows)


# ---------------------------------------------------------------- reconciliation
def reconcile(b, ctrl, prod):
    C = lambda c: b.n("workings", "Control", c)
    P = prod["products"]
    cost_profit = prod["totals"]["margin"]
    incomes_not_in_cost = -C("D107") - C("D108") - C("D101") - C("D109") - C("D111")
    expenses_not_in_cost = -C("D29") - C("D43") - C("D56") - C("D57") - C("D91") - C("D50")
    stock_costing = sum(P[k]["closing_value"] - P[k]["opening_value"] for k in P) + b.n("workings", "Qty.", "D45") * 0 \
        + (b.n("workings", "Qty.", "D51") - b.n("workings", "Qty.", "D45")) + (b.n("workings", "Qty.", "H51") - b.n("workings", "Qty.", "H45"))
    stock_finance = -C("D112")
    stock_diff = stock_finance - stock_costing
    financial_profit_rebuilt = cost_profit + incomes_not_in_cost + expenses_not_in_cost + stock_diff
    financial_profit_books = C("C114")
    return {"cost_profit": cost_profit, "incomes_not_in_cost": incomes_not_in_cost,
            "expenses_not_in_cost": expenses_not_in_cost, "stock_increase_costing": stock_costing,
            "stock_increase_finance": stock_finance, "stock_valuation_difference": stock_diff,
            "financial_profit_rebuilt": financial_profit_rebuilt, "financial_profit_books": financial_profit_books,
            "difference": financial_profit_rebuilt - financial_profit_books,
            "items": {
                "add_amount_written_back": -C("D108"), "add_other_scrap_sales_pm": -C("D101"),
                "less_donations": -C("D29"), "less_loss_on_sale_of_vehicles": -C("D43"),
                "less_income_tax": -C("D56"), "less_rolling_mill_depreciation": -C("D91")}}


# ---------------------------------------------------------------- comparison with company sheets
def compare_products(b, prod):
    K = lambda c: b.n("workings", "Costing", c)
    colmap_a = {"rm_qty": "E", "rm_cost": "F", "production_qty": "G", "salaries": "H", "power": "I", "stores": "J",
                "direct_expenses": "K", "repairs": "L", "depreciation": "M", "factory_oh": "N", "recoveries": "O",
                "cost_of_production": "P"}
    colmap_b = {"opening_qty": "G", "opening_value": "H", "closing_qty": "I", "closing_value": "J", "sold_qty": "K",
                "cogs": "L", "admin": "M", "selling": "N", "finance": "O", "cost_of_sales": "Q", "net_sales": "R", "margin": "S"}
    out = []
    for key, name, row, plant in PRODUCTS:
        d = prod["products"][key]
        for field, col in colmap_a.items():
            comp = K(f"{col}{COST_ROW[key]}")
            mine = d.get(field)
            if mine is None:
                continue
            out.append({"product": name, "field": field, "cell": f"Costing!{col}{COST_ROW[key]}", "company": comp,
                        "rebuilt": mine, "diff": mine - comp, "match": abs(mine - comp) <= 1.0})
        for field, col in colmap_b.items():
            comp = K(f"{col}{row}")
            mine = d.get(field)
            out.append({"product": name, "field": field, "cell": f"Costing!{col}{row}", "company": comp,
                        "rebuilt": mine, "diff": mine - comp, "match": abs(mine - comp) <= 1.0})
    return out


# ---------------------------------------------------------------- outputs
def inr(x, dec=2):
    if x is None:
        return "-"
    if isinstance(x, str):
        return x
    neg = x < 0
    s = f"{abs(x):.{dec}f}"
    whole, _, frac = s.partition(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts + [tail])
    out = whole + ("." + frac if dec else "")
    return ("-" if neg else "") + out


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


MISSING_INPUTS = [
    ("Raw material purchase register / FIFO valuation workings", "કાચા માલની ખરીદીનું રજિસ્ટર / FIFO મૂલ્યાંકનનું કાર્યપત્રક",
     "Needed to rebuild raw material consumption value independently. Plant-wise RM value is taken from the company Control sheet and summary.",
     "કાચા માલના વપરાશની રકમ સ્વતંત્ર રીતે ફરી બનાવવા જોઈએ. પ્લાન્ટ પ્રમાણેની રકમ કંપનીના Control પત્રક અને સારાંશમાંથી લીધી છે."),
    ("Raw material stock quantities (opening, purchases, sales, closing) by plant, as a separate company input",
     "પ્લાન્ટ પ્રમાણે કાચા માલના સ્ટોકના જથ્થા (શરૂઆત, ખરીદી, વેચાણ, અંત) અલગ ઇનપુટ તરીકે",
     "Only inside the workings Qty. sheet ('As per data provided by Co.'). Summary note says purchases were entered once for all plants.",
     "ફક્ત કાર્યપત્રકના Qty. પત્રકમાં છે ('As per data provided by Co.'). સારાંશની નોંધ મુજબ ખરીદી બધા પ્લાન્ટ માટે એકસાથે નોંધાઈ છે."),
    ("Production and finished goods stock quantities by product, as a separate company input", "ઉત્પાદન અને તૈયાર માલના સ્ટોકના જથ્થા અલગ ઇનપુટ તરીકે",
     "Only inside the workings Qty. sheet.", "ફક્ત કાર્યપત્રકના Qty. પત્રકમાં છે."),
    ("Staff and worker numbers by cost centre, stores consumption %, power units and power allocation %",
     "ખર્ચ કેન્દ્ર પ્રમાણે સ્ટાફ અને કામદારોની સંખ્યા, સ્ટોર્સ વપરાશની ટકાવારી, પાવરના યુનિટ અને પાવર વહેંચણીની ટકાવારી",
     "Allocation bases are only in Control rows 9-11 and 120-121.", "વહેંચણીના આધાર ફક્ત Controlની લીટી 9-11 અને 120-121માં છે."),
    ("Depreciation schedule / fixed asset register", "ઘસારાનું પત્રક / કાયમી મિલકત રજિસ્ટર",
     "Depreciation is not a separate account in the trial balance.", "ટ્રાયલ બેલેન્સમાં ઘસારો અલગ ખાતા તરીકે નથી."),
    ("Opening finished goods stock values (previous year cost records)", "તૈયાર માલના શરૂઆતના સ્ટોકની રકમ (ગયા વર્ષના પડતર રેકોર્ડ)",
     "Taken from Costing column H of the workings.", "કાર્યપત્રકના Costingના H ખાનામાંથી લીધી છે."),
    ("Mamsa billet sales ledger named as Mamsa", "મમસા નામ સાથેનું મમસાનું બિલેટ વેચાણ ખાતું",
     "The unnamed ledger (2,808.74 MT) does not match Mamsa costing sales (2,713.385 MT).",
     "નામ વગરનું ખાતું (2,808.74 MT) મમસાના પડતર વેચાણ (2,713.385 MT) સાથે મળતું નથી."),
    ("Explanation of 61.64 MT in Godhra billet quantity and of extra amounts added to closing stock values",
     "ગોધરા બિલેટના જથ્થામાં 61.64 MT અને અંતિમ સ્ટોકની રકમમાં ઉમેરેલી વધારાની રકમની સમજૂતી",
     "Needed before the CMA can accept those adjustments.", "CMA આ ગોઠવણો સ્વીકારે તે પહેલાં જોઈએ."),
    ("Tax audit report (only figures quoted inside the workings and annexure are available)", "ટૅક્સ ઑડિટ રિપોર્ટ (ફક્ત કાર્યપત્રક અને જોડાણમાં ટાંકેલા આંકડા મળે છે)",
     "The 0.3 MT difference cannot be traced to the original report.", "0.3 MTનો તફાવત મૂળ રિપોર્ટ સુધી તપાસી શકાતો નથી."),
]


def run(data_dir=DATA, out_dir=None):
    sys.path.insert(0, os.path.join(ROOT, "rule_engine"))
    import rule_engine
    out_dir = out_dir or os.path.join(ROOT, "outputs")
    os.makedirs(out_dir, exist_ok=True)
    b = Books(data_dir)
    ctx = {"books": b, "product_list": PRODUCTS}
    ctx["ledgers"] = load_ledgers(b)
    ctx["tb"] = load_tb(b)
    ctx["summary"] = load_summary(b)
    ctx["inputs"] = load_company_inputs(b)
    ctx["control"] = allocate_control(b, ctx["inputs"])
    ctx["quantities"] = compute_quantities(ctx["inputs"])
    ctx["products"] = compute_products(b, ctx["inputs"], ctx["control"], ctx["quantities"])
    ctx["reconciliation"] = reconcile(b, ctx["control"], ctx["products"])
    ctx["comparison"] = compare_products(b, ctx["products"])
    rules = rule_engine.run_rules(ctx)
    ctx["rules"] = rules

    # 1. inputs summary
    led = []
    for k, lg in ctx["ledgers"].items():
        led.append({"ledger": k, "sheet": lg["sheet"], "lines": lg["lines"], "qty_mt": lg["qty"], "value_rs": lg["value"],
                    "net_sales_col_total": (lg["grand_total_row"] or {}).get("salescol"), "excise": lg["excise"],
                    "date_from": lg["date_from"], "date_to": lg["date_to"], "voucher_types": json.dumps(lg["voucher_types"])})
    write_csv(os.path.join(out_dir, "01_inputs_sales_ledgers.csv"), led, list(led[0].keys()))
    write_csv(os.path.join(out_dir, "02_trial_balance_vs_control.csv"), ctx.get("tb_mapping", []), 
              ["control_row", "label", "tb_accounts", "tb_value", "control_value", "difference", "status"])

    # 2. control allocation
    rows = []
    for r, rr in sorted(ctx["control"]["rows"].items()):
        rows.append({"row": r, "label": rr["label"], "basis": rr["basis"], "pnl": rr["C"], "not_for_costing": rr["D"],
                     "direct": rr["E"], "balance": rr["F"], **{CENTRE_NAMES[c]: rr[c] for c in CENTRES}})
    write_csv(os.path.join(out_dir, "03_cost_centre_allocation_rebuilt.csv"), rows, list(rows[0].keys()))

    # 3. product costing
    P = ctx["products"]["products"]
    prow = []
    for key, name, row, plant in PRODUCTS:
        d = P[key]
        prow.append({"product": name, "plant": plant, **{k: d.get(k) for k in [
            "production_qty", "rm_cost", "salaries", "power", "stores", "direct_expenses", "repairs", "depreciation",
            "factory_oh", "recoveries", "cost_of_production", "cop_per_mt", "opening_qty", "opening_value", "closing_qty",
            "closing_value", "closing_extra", "sold_qty", "cogs", "admin", "selling", "finance", "cost_of_sales",
            "net_sales", "margin", "cos_per_mt"]}})
    prow.append({"product": "TOTAL", "plant": "", **{k: v for k, v in ctx["products"]["totals"].items()}})
    write_csv(os.path.join(out_dir, "04_product_costing_rebuilt.csv"), prow, list(prow[0].keys()))
    write_csv(os.path.join(out_dir, "05_comparison_with_company_costing.csv"), ctx["comparison"],
              ["product", "field", "cell", "company", "rebuilt", "diff", "match"])
    rec = ctx["reconciliation"]
    write_csv(os.path.join(out_dir, "06_reconciliation.csv"), [{"item": k, "amount": v} for k, v in rec.items() if not isinstance(v, dict)] +
              [{"item": k, "amount": v} for k, v in rec["items"].items()], ["item", "amount"])
    write_csv(os.path.join(out_dir, "07_rule_results.csv"), rules,
              ["id", "group", "status", "check_en", "check_gu", "expected", "actual", "difference", "source", "note_en", "note_gu"])

    counts = Counter_(r["status"] for r in rules)
    result = {
        "status": "DRAFT FOR CMA REVIEW - not signed, not filed, not sent",
        "company": "Kothi Steel Limited, Godhra",
        "period": "1 April 2017 to 31 March 2018",
        "source_sha256": b.hashes,
        "rule_counts": dict(counts),
        "control_allocation_differences": ctx["control"]["diffs"],
        "product_comparison": {"values_compared": len(ctx["comparison"]),
                                "mismatches": [c for c in ctx["comparison"] if not c["match"]]},
        "totals": ctx["products"]["totals"],
        "reconciliation": rec,
        "quantities": ctx["quantities"],
        "missing_inputs": [{"en": m[0], "gu": m[1], "why_en": m[2], "why_gu": m[3]} for m in MISSING_INPUTS],
    }
    with open(os.path.join(out_dir, "08_costing_result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False, default=str)
    write_reports(out_dir, ctx, result)
    return result


def Counter_(it):
    from collections import Counter
    return Counter(it)


def write_reports(out_dir, ctx, result):
    P = ctx["products"]["products"]
    T = ctx["products"]["totals"]
    rec = ctx["reconciliation"]
    rules = ctx["rules"]
    counts = result["rule_counts"]
    bad = [r for r in rules if r["status"] in ("FAIL", "REVIEW")]
    names = {k: n for k, n, _, _ in PRODUCTS}

    def product_table(lang):
        h = ("| ઉત્પાદન | ઉત્પાદન MT | ઉત્પાદન પડતર ₹ | વેચાયેલ MT | વેચાણની પડતર ₹ | ચોખ્ખું વેચાણ ₹ | નફો ₹ |",
             "|---|---:|---:|---:|---:|---:|---:|") if lang == "gu" else (
             "| Product | Production MT | Cost of production ₹ | Sold MT | Cost of sales ₹ | Net sales ₹ | Margin ₹ |",
             "|---|---:|---:|---:|---:|---:|---:|")
        lines = list(h)
        for key, name, row, plant in PRODUCTS:
            d = P[key]
            lines.append(f"| {name} | {inr(d['production_qty'], 3)} | {inr(d['cost_of_production'])} | {inr(d['sold_qty'], 3)} | {inr(d['cost_of_sales'])} | {inr(d['net_sales'])} | {inr(d['margin'])} |")
        tot_lbl = "કુલ" if lang == "gu" else "Total"
        lines.append(f"| {tot_lbl} | {inr(T['production_qty'], 3)} | {inr(T['cost_of_production'])} | {inr(T['sold_qty'], 3)} | {inr(T['cost_of_sales'])} | {inr(T['net_sales'])} | {inr(T['margin'])} |")
        return "\n".join(lines)

    def rule_table(lang):
        lines = ["| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલ | તફાવત |", "|---|---|---|---:|---:|---:|"] if lang == "gu" else \
                ["| Rule | Status | Check | Expected | Actual | Difference |", "|---|---|---|---:|---:|---:|"]
        for r in bad:
            chk = r["check_gu"] if lang == "gu" else r["check_en"]
            f = lambda x: inr(x, 3) if isinstance(x, float) else ("-" if x is None else str(x))
            lines.append(f"| {r['id']} | {r['status']} | {chk} | {f(r['expected'])} | {f(r['actual'])} | {f(r['difference'])} |")
        return "\n".join(lines)

    pc = result["product_comparison"]
    en = f"""# Kothi Steel Limited, Godhra - Costing result (DRAFT FOR CMA REVIEW)

Period: 1 April 2017 to 31 March 2018. Prepared by the specialist costing agent. This is a draft. It is not signed, filed or sent.

## Flow

1. Inputs: trial balance, sales/excise/VAT/RM summary, sales ledgers, and the company workings (for quantities and allocation bases that are not in the input files).
2. Validation rules: {sum(counts.values())} rules run. PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.
3. Cost-centre allocation rebuilt from the P&L column and allocation bases: {len(ctx['control']['diffs'])} cells differ from the company Control sheet.
4. Product costing rebuilt and compared with the company Costing sheet: {pc['values_compared']} values compared, {len(pc['mismatches'])} differ by more than Rs. 1.
5. Reconciliation of cost profit with financial profit.
6. This draft report and the CMA review list.

## Product costing (rebuilt)

{product_table('en')}

## Reconciliation

| Item | ₹ |
|---|---:|
| Profit as per cost accounts | {inr(rec['cost_profit'])} |
| Add: incomes not considered in cost accounts | {inr(rec['incomes_not_in_cost'])} |
| Less: expenses not considered in cost accounts | {inr(rec['expenses_not_in_cost'])} |
| Stock valuation difference (finance - costing) | {inr(rec['stock_valuation_difference'])} |
| Profit as per financial accounts (rebuilt) | {inr(rec['financial_profit_rebuilt'])} |
| Profit as per financial accounts (books) | {inr(rec['financial_profit_books'])} |
| Difference | {inr(rec['difference'])} |

## Failed and review rules

{rule_table('en')}

## Inputs that are missing

""" + "\n".join(f"- {m[0]}: {m[2]}" for m in MISSING_INPUTS) + """

## CMA review

The CMA should check every FAIL and REVIEW item, decide the treatment, and only then approve. The agent does not sign or file.
"""
    gu = f"""# Kothi Steel Limited, Godhra - પડતરનું પરિણામ (CMAની તપાસ માટે મુસદ્દો)

સમયગાળો: 1 એપ્રિલ 2017થી 31 માર્ચ 2018. Specialist costing agent દ્વારા તૈયાર. આ મુસદ્દો છે. તેના પર સહી કરી નથી, તે ફાઇલ કર્યો નથી અને ક્યાંય મોકલ્યો નથી.

## કામનો ક્રમ

1. ઇનપુટ: ટ્રાયલ બેલેન્સ, વેચાણ/એક્સાઇઝ/VAT/કાચા માલનો સારાંશ, વેચાણ ખાતાં, અને કંપનીનું કાર્યપત્રક (ઇનપુટ ફાઇલોમાં ન હોય તેવા જથ્થા અને વહેંચણીના આધાર માટે).
2. તપાસના નિયમો: {sum(counts.values())} નિયમ ચલાવ્યા. PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.
3. P&L ખાના અને વહેંચણીના આધાર પરથી ખર્ચ કેન્દ્રની વહેંચણી ફરી કરી: કંપનીના Control પત્રકથી {len(ctx['control']['diffs'])} ખાનાં જુદાં છે.
4. ઉત્પાદનની પડતર ફરી ગણીને કંપનીના Costing પત્રક સાથે સરખાવી: {pc['values_compared']} આંકડા સરખાવ્યા, {len(pc['mismatches'])}માં ₹1થી વધુ તફાવત છે.
5. પડતરના નફા અને નાણાકીય નફાનો મેળ.
6. આ મુસદ્દા અહેવાલ અને CMA માટે તપાસની યાદી.

## ઉત્પાદનની પડતર (ફરી ગણેલી)

{product_table('gu')}

## મેળ

| વિગત | ₹ |
|---|---:|
| પડતર હિસાબ મુજબ નફો | {inr(rec['cost_profit'])} |
| ઉમેરો: પડતર હિસાબમાં ન લીધેલી આવક | {inr(rec['incomes_not_in_cost'])} |
| બાદ: પડતર હિસાબમાં ન લીધેલો ખર્ચ | {inr(rec['expenses_not_in_cost'])} |
| સ્ટોક મૂલ્યાંકનનો તફાવત (નાણાકીય - પડતર) | {inr(rec['stock_valuation_difference'])} |
| નાણાકીય હિસાબ મુજબ નફો (ફરી ગણેલો) | {inr(rec['financial_profit_rebuilt'])} |
| નાણાકીય હિસાબ મુજબ નફો (ચોપડા) | {inr(rec['financial_profit_books'])} |
| તફાવત | {inr(rec['difference'])} |

## નિષ્ફળ અને તપાસવાના નિયમો

{rule_table('gu')}

## જે ઇનપુટ મળ્યા નથી

""" + "\n".join(f"- {m[1]}: {m[3]}" for m in MISSING_INPUTS) + """

## CMAની તપાસ

CMAએ દરેક FAIL અને REVIEW બાબત તપાસવી, તેની ગણતરી નક્કી કરવી, અને પછી જ મંજૂરી આપવી. Agent સહી કરતો નથી કે ફાઇલ કરતો નથી.
"""
    open(os.path.join(out_dir, "09_draft_report_en.md"), "w", encoding="utf-8").write(en)
    open(os.path.join(out_dir, "09_draft_report_gu.md"), "w", encoding="utf-8").write(gu)
    # CMA review list
    lines_en = ["# CMA review list (DRAFT)", "", "| Rule | Status | Check | Note | Source |", "|---|---|---|---|---|"]
    lines_gu = ["# CMA માટે તપાસની યાદી (મુસદ્દો)", "", "| નિયમ | સ્થિતિ | તપાસ | નોંધ | સ્ત્રોત |", "|---|---|---|---|---|"]
    for r in bad:
        clean = lambda s: str(s).replace("|", "/").replace("\n", " ")
        lines_en.append(f"| {r['id']} | {r['status']} | {clean(r['check_en'])} | {clean(r['note_en'])} | {clean(r['source'])} |")
        lines_gu.append(f"| {r['id']} | {r['status']} | {clean(r['check_gu'])} | {clean(r['note_gu'])} | {clean(r['source'])} |")
    lines_en += ["", "## Missing inputs", ""] + [f"- {m[0]}: {m[2]}" for m in MISSING_INPUTS]
    lines_gu += ["", "## જે ઇનપુટ મળ્યા નથી", ""] + [f"- {m[1]}: {m[3]}" for m in MISSING_INPUTS]
    open(os.path.join(out_dir, "10_cma_review_list_en.md"), "w", encoding="utf-8").write("\n".join(lines_en) + "\n")
    open(os.path.join(out_dir, "10_cma_review_list_gu.md"), "w", encoding="utf-8").write("\n".join(lines_gu) + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Kothi Steel specialist costing agent (draft for CMA review)")
    ap.add_argument("--data", default=DATA, help="folder with the company source files")
    ap.add_argument("--out", default=None, help="output folder")
    a = ap.parse_args()
    res = run(a.data, a.out)
    print(json.dumps({"status": res["status"], "rule_counts": res["rule_counts"],
                      "control_differences": len(res["control_allocation_differences"]),
                      "product_values_compared": res["product_comparison"]["values_compared"],
                      "product_mismatches": len(res["product_comparison"]["mismatches"]),
                      "cost_profit": round(res["totals"]["margin"], 2),
                      "financial_profit_rebuilt": round(res["reconciliation"]["financial_profit_rebuilt"], 2)}, indent=1))
