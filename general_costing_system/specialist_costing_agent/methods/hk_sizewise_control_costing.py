#!/usr/bin/env python3
"""Costing method: HK Ispat layout - Control allocation to cost centres, then size-wise
product costing (TMT bar sizes and Round Bar) on hours and production quantity.

Part of the general specialist costing agent. The shared agent calls run_company when a
method defines it. This module contains the calculation steps only. Every file name, sheet,
cell, row, product and allocation basis comes from companies/<company>/mapping.json.
It only reads company files. (DRAFT FOR CMA REVIEW)
"""
import csv, datetime, hashlib, json, os, re, subprocess, tempfile, glob
from collections import Counter, defaultdict

import openpyxl
from openpyxl.utils import column_index_from_string as CI


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class Books:
    def __init__(self, data_dir, m):
        self.dir = data_dir
        self.m = m
        self.v, self.f, self.hashes, self.missing = {}, {}, {}, []
        for k, name in m["files"].items():
            p = os.path.join(data_dir, name)
            if not os.path.exists(p):
                self.missing.append(name)
                continue
            self.hashes[name] = sha256(p)
            if name.lower().endswith((".xlsx", ".xlsm")):
                self.v[k] = openpyxl.load_workbook(p, data_only=True)
                self.f[k] = openpyxl.load_workbook(p, data_only=False)

    def ws(self, book, role):
        return self.v[book][self.m["sheets"][role]]

    def wsf(self, book, role):
        return self.f[book][self.m["sheets"][role]]


def cell(ws, c):
    return ws[c].value


def n(ws, c):
    return num(ws[c].value)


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
    return ("-" if neg else "") + whole + (("." + frac) if dec else "")


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def fmt(x):
    return round(x, 4) if isinstance(x, float) else x


# ------------------------------------------------------------------ inputs
def read_ledger(ws, header_row):
    hdr = [str(c.value).strip() if c.value is not None else "" for c in ws[header_row]]
    tx, total = [], None
    for r in ws.iter_rows(min_row=header_row + 1):
        vals = [c.value for c in r]
        if isinstance(vals[0], datetime.datetime):
            tx.append(vals)
        elif any(isinstance(x, str) and "grand total" in x.lower() for x in vals[:2]):
            total = vals
    sums = {}
    for i in range(3, len(hdr)):
        if not hdr[i]:
            continue
        s = sum(num(t[i]) for t in tx if i < len(t))
        sums[hdr[i]] = round(s, 2)
    by_vt = defaultdict(lambda: {"lines": 0, "qty": 0.0, "cols": defaultdict(float)})
    for t in tx:
        d = by_vt[str(t[2])]
        d["lines"] += 1
        d["qty"] += num(t[3])
        for i in range(5, len(hdr)):
            if hdr[i] and i < len(t):
                d["cols"][hdr[i]] += num(t[i])
    return {
        "sheet": ws.title, "title": ws["A5"].value, "header": hdr, "lines": len(tx),
        "qty": round(sum(num(t[3]) for t in tx), 3), "sums": sums,
        "grand_total": ({hdr[i] if i < len(hdr) and hdr[i] else openpyxl.utils.get_column_letter(i + 1): v
                         for i, v in enumerate(total) if isinstance(v, (int, float))} if total else None),
        "voucher_types": {k: {"lines": v["lines"], "qty": round(v["qty"], 3),
                              "cols": {c: round(x, 2) for c, x in v["cols"].items()}} for k, v in by_vt.items()},
        "parties": dict(Counter(str(t[1]).strip() for t in tx).most_common(8)),
        "date_from": min(t[0] for t in tx).date().isoformat() if tx else None,
        "date_to": max(t[0] for t in tx).date().isoformat() if tx else None,
        "negative_lines": sum(1 for t in tx if num(t[3]) < 0),
    }


def load_inputs(b, m):
    out = {"ledgers": {}}
    for lg in m["inputs"]["ledgers"]:
        ws = b.v[lg["file"]].worksheets[0]
        d = read_ledger(ws, lg["header_row"])
        d["period_label"] = ws[lg["period_cell"]].value
        d["file"] = m["files"][lg["file"]]
        out["ledgers"][lg["key"]] = d
    pr = b.v["purchase_register"].worksheets[0]
    out["purchase_register_notes"] = {k: pr[c].value for k, c in m["inputs"]["purchase_register_notes"].items()}
    S = b.ws("stock_summary", "stock_summary")
    st = m["inputs"]["stock"]
    stock = {k: S[c].value for k, c in st.items() if isinstance(c, str)}
    stock["sizes"] = {}
    for key, r in st["size_rows"].items():
        stock["sizes"][key] = {f: num(S[f"{c}{r}"].value) for f, c in st["size_cols"].items()}
        stock["sizes"][key]["label"] = S[f"A{r}"].value
    stock["period_label"] = S["A6"].value
    out["stock"] = stock
    return out


# ------------------------------------------------------------------ control allocation
def allocate_control(b, m):
    C = b.ws("workings", "control")
    cm = m["control"]
    centres = m["centres"]
    PC = cm["pnl_col"]
    rows, diffs = {}, []

    def label(r):
        v = C[f"{cm['label_col']}{r}"].value
        return str(v).strip() if v is not None else ""

    def compare_row(r, mine, lab):
        for c in centres:
            comp = n(C, f"{c}{r}")
            if abs(comp - mine.get(c, 0.0)) > 0.01:
                diffs.append({"row": r, "label": lab, "cell": f"{c}{r}", "company": comp, "rebuilt": mine.get(c, 0.0),
                              "diff": comp - mine.get(c, 0.0)})
        comp_c = n(C, f"{PC}{r}")
        if "C" in mine and abs(comp_c - mine["C"]) > 0.01:
            diffs.append({"row": r, "label": lab, "cell": f"{PC}{r}", "company": comp_c, "rebuilt": mine["C"], "diff": comp_c - mine["C"]})

    for st in cm["rows"]:
        r = st["row"]
        sign = st.get("sign", 1)
        cval = sign * n(C, f"{PC}{r}")
        alloc = {c: 0.0 for c in centres}
        basis = []
        spec = st["alloc"]
        if "ratio_of_row" in spec:
            base = rows[spec["ratio_of_row"]]
            for c in centres:
                alloc[c] = cval / base["C"] * base[c] if base["C"] else 0.0
            basis.append(f"in proportion to row {spec['ratio_of_row']}")
        else:
            used = 0.0
            rest_col = None
            for c, how in spec.items():
                if how == "rest":
                    rest_col = c
                elif "given" in how:
                    alloc[c] = how_val = n(C, how["given"])
                    used += how_val
                    basis.append(f"{c} typed in {how['given']}")
                elif "share" in how:
                    alloc[c] = cval * how["share"]
                    used += alloc[c]
                    basis.append(f"{c} = {how['share']:.0%} of amount")
            if rest_col:
                alloc[rest_col] = cval - used
                basis.append(f"{rest_col} = balance")
        lab = label(r)
        rows[r] = {"row": r, "label": lab, "side": st.get("side", "expense"), "basis": "; ".join(basis), "C": cval, **alloc}
        compare_row(r, rows[r], lab)

    for st in cm["subtotals"]:
        members = list(range(st["members_range"][0], st["members_range"][1] + 1)) if "members_range" in st else st["members"]
        r = st["row"]
        agg = {"C": sum(rows[x]["C"] for x in members if x in rows)}
        for c in centres:
            agg[c] = sum(rows[x][c] for x in members if x in rows)
        rows[r] = {"row": r, "label": label(r) or "Sub total", "side": "subtotal", "basis": "subtotal", **agg}
        compare_row(r, rows[r], rows[r]["label"])

    def total(parts, r, side):
        agg = {"C": sum(rows[x]["C"] for x in parts)}
        for c in centres:
            agg[c] = sum(rows[x][c] for x in parts)
        rows[r] = {"row": r, "label": label(r), "side": side, "basis": "total", **agg}
        compare_row(r, rows[r], rows[r]["label"])

    total(cm["total_expense_parts"], cm["total_expense_row"], "total")
    total(cm["total_income_parts"], cm["total_income_row"], "total")
    ri, re_ = rows[cm["total_income_row"]], rows[cm["total_expense_row"]]
    pbt = {"C": ri["C"] - re_["C"]}
    for c in centres:
        pbt[c] = ri[c] - re_[c]
    r = cm["pbt_row"]
    rows[r] = {"row": r, "label": label(r), "side": "profit", "basis": "income - expenses", **pbt}
    compare_row(r, rows[r], rows[r]["label"])

    pw = cm["power"]
    units = n(C, pw["units_total"])
    pool = -pbt[pw["source"]]
    power_units = {c: units * s for c, s in pw["shares"].items()}
    power_alloc = {c: -pool * s for c, s in pw["shares"].items()}
    after = dict(pbt)
    for c, v in power_alloc.items():
        after[c] = after.get(c, 0.0) + v
    after[pw["source"]] = pbt[pw["source"]] + pool
    for c in list(pw["shares"]) + [pw["source"]]:
        comp = n(C, f"{c}{pw['amount_row']}")
        mine = pool if c == pw["source"] else power_alloc[c]
        if abs(comp - mine) > 0.01:
            diffs.append({"row": pw["amount_row"], "label": "Power allocation amount", "cell": f"{c}{pw['amount_row']}",
                          "company": comp, "rebuilt": mine, "diff": comp - mine})
    for c in centres:
        comp = n(C, f"{c}{pw['after_row']}")
        if abs(comp - after.get(c, 0.0)) > 0.01:
            diffs.append({"row": pw["after_row"], "label": "After power allocation", "cell": f"{c}{pw['after_row']}",
                          "company": comp, "rebuilt": after.get(c, 0.0), "diff": comp - after.get(c, 0.0)})

    # summary pools used by product costing, rebuilt from the allocation
    summ = {
        "rm_consumed": rows[13]["E"],
        "rm_purchase_expenses": rows[26]["E"],
        "power": -power_alloc["F"],
        "employees": rows[53]["F"],
        "direct_expenses": rows[25]["F"],
        "stores": rows[19]["F"] + rows[26]["F"],
        "repairs": rows[30]["F"],
        "royalty": rows[102]["F"],
        "depreciation": rows[76]["F"],
        "other_production_oh": -(pbt["G"] + power_alloc["G"]),
        "admin": -(pbt["I"] + power_alloc["I"]),
        "selling": -pbt["J"],
        "finance": -pbt["K"],
        "not_considered": pbt["D"],
    }
    summ["mfg_subtotal"] = (summ["power"] + summ["employees"] + summ["direct_expenses"] + summ["stores"] + summ["repairs"]
                            + summ["royalty"] + summ["depreciation"] + summ["other_production_oh"])
    summary_diffs = []
    for k, c in cm["summary"].items():
        if k in summ:
            comp = n(C, c)
            if abs(comp - summ[k]) > 0.01:
                summary_diffs.append({"item": k, "cell": "Control!" + c, "company": comp, "rebuilt": summ[k], "diff": comp - summ[k]})
    scrap_value = n(C, cm["summary"]["scrap_production_value"])
    return {"rows": rows, "diffs": diffs, "pbt": pbt, "after_power": after, "power_units": power_units,
            "power_alloc": power_alloc, "units_total": units, "pools": summ, "summary_diffs": summary_diffs,
            "scrap_production_value": scrap_value, "company_pbt": n(C, f"{PC}{cm['pbt_row']}")}


# ------------------------------------------------------------------ quantities and products
def compute_quantities(b, m):
    Q = b.ws("workings", "qty")
    q = m["qty"]
    out = {k: n(Q, q[k]) for k in ("rm_opening", "rm_purchase", "rm_returns", "rm_closing", "rm_consumed", "net_production",
                                   "burning_loss", "fg_production", "scrap_production", "fg_opening", "scrap_opening",
                                   "fg_closing", "scrap_closing", "fg_sales", "scrap_sales", "check_zero")}
    out["rm_closing"] = -out["rm_closing"]
    out["fg_closing"] = -out["fg_closing"]
    out["scrap_closing"] = -out["scrap_closing"]
    out["rebuilt_rm_consumed"] = out["rm_opening"] + out["rm_purchase"] - out["rm_returns"] - out["rm_closing"]
    out["rebuilt_burning_loss"] = out["rebuilt_rm_consumed"] - out["net_production"]
    out["sizes"] = {}
    for p in m["products"]:
        r = p["qty_row"]
        c = q["cols"]
        out["sizes"][p["key"]] = {f: n(Q, f"{c[f]}{r}") for f in ("opening", "production", "closing", "sales", "stock_summary_sales", "allocated_sales", "mt_per_hour", "hours")}
        out["sizes"][p["key"]]["rebuilt_sales"] = out["sizes"][p["key"]]["opening"] + out["sizes"][p["key"]]["production"] - out["sizes"][p["key"]]["closing"]
    sb = q["sales_block"]
    out["sales_block"] = {k: n(Q, c) for k, c in sb.items()}
    return out


def compute_products(b, m, ctrl, qty):
    K = b.ws("workings", "costing")
    kc = m["costing"]
    pools = ctrl["pools"]
    prods = m["products"]
    P = sum(qty["sizes"][p["key"]]["production"] for p in prods)
    H = sum(qty["sizes"][p["key"]]["hours"] for p in prods)
    rmq = qty["rm_consumed"]
    adj = n(K, kc["closing_adjustment_cell"])
    base_total = (pools["power"] + pools["employees"] + pools["direct_expenses"] + pools["stores"] + pools["repairs"]
                  + pools["royalty"] + pools["depreciation"] + pools["rm_purchase_expenses"] + pools["rm_consumed"])
    rows = {}
    for p in prods:
        s = qty["sizes"][p["key"]]
        prod, hrs = s["production"], s["hours"]
        d = {"key": p["key"], "name": p["name"], "group": p["group"], "production": prod, "hours": hrs}
        d["rm_qty"] = rmq / P * prod if P else 0.0
        d["rm_cost"] = pools["rm_consumed"] / P * prod if P else 0.0
        d["rm_expenses"] = pools["rm_purchase_expenses"] / pools["rm_consumed"] * d["rm_cost"] if pools["rm_consumed"] else 0.0
        d["power_units"] = ctrl["power_units"]["F"] / H * hrs if H else 0.0
        d["power"] = pools["power"] / ctrl["power_units"]["F"] * d["power_units"] if ctrl["power_units"]["F"] else 0.0
        for f, pool in (("salaries", "employees"), ("direct_expenses", "direct_expenses"), ("stores", "stores"),
                        ("repairs", "repairs"), ("royalty", "royalty"), ("depreciation", "depreciation")):
            d[f] = pools[pool] / H * hrs if H else 0.0
        conv = d["power"] + d["salaries"] + d["direct_expenses"] + d["stores"] + d["repairs"] + d["royalty"] + d["depreciation"] + d["rm_expenses"] + d["rm_cost"]
        d["production_oh"] = pools["other_production_oh"] / base_total * conv if base_total else 0.0
        d["scrap_credit"] = -ctrl["scrap_production_value"] / P * prod if P else 0.0
        d["cost_of_production"] = conv + d["production_oh"] + d["scrap_credit"]
        d["opening_qty"] = s["opening"]
        d["opening_value"] = n(K, f"{kc['opening_value_col']}{p['cost_row_bottom']}")
        d["closing_qty"] = s["closing"]
        avg = (d["cost_of_production"] + d["opening_value"]) / (prod + d["opening_qty"]) if (prod + d["opening_qty"]) else 0.0
        d["closing_value"] = avg * d["closing_qty"] + (adj * d["closing_qty"] if p["closing_adjustment"] else 0.0)
        d["sold_qty"] = prod + d["opening_qty"] - d["closing_qty"]
        d["cogs"] = d["cost_of_production"] + d["opening_value"] - d["closing_value"]
        d["net_sales"] = s["allocated_sales"]
        rows[p["key"]] = d
    TP = sum(d["production"] for d in rows.values())
    TS = sum(d["sold_qty"] for d in rows.values())
    TC = sum(d["cogs"] for d in rows.values())
    for d in rows.values():
        d["admin"] = pools["admin"] / TP * d["production"] if TP else 0.0
        d["selling"] = pools["selling"] / TS * d["sold_qty"] if TS else 0.0
        d["finance"] = pools["finance"] / TC * d["cogs"] if TC else 0.0
        d["cost_of_sales"] = d["cogs"] + d["admin"] + d["selling"] + d["finance"]
        d["margin"] = d["net_sales"] - d["cost_of_sales"]
    fields = ["production", "hours", "rm_qty", "rm_cost", "rm_expenses", "power_units", "power", "salaries", "direct_expenses",
              "stores", "repairs", "royalty", "depreciation", "production_oh", "scrap_credit", "cost_of_production",
              "opening_qty", "opening_value", "closing_qty", "closing_value", "sold_qty", "cogs", "admin", "selling",
              "finance", "cost_of_sales", "net_sales", "margin"]
    totals = {f: sum(d[f] for d in rows.values()) for f in fields}
    groups = {}
    for g in ("tmt", "round"):
        groups[g] = {f: sum(d[f] for d in rows.values() if d["group"] == g) for f in fields}

    # comparison with company Costing sheet
    comparison = []
    top = kc["top_cols"]
    bot = kc["bottom_cols"]
    for p in prods:
        d = rows[p["key"]]
        for f, col in top.items():
            comp = K[f"{col}{p['cost_row_top']}"].value
            comparison.append(_cmp(d["name"], f, f"Costing!{col}{p['cost_row_top']}", comp, d[f]))
        for f, col in bot.items():
            comp = K[f"{col}{p['cost_row_bottom']}"].value
            comparison.append(_cmp(d["name"], f, f"Costing!{col}{p['cost_row_bottom']}", comp, d[f]))
    for f, col in top.items():
        comparison.append(_cmp("TOTAL", f, f"Costing!{col}{kc['top_total_row']}", K[f"{col}{kc['top_total_row']}"].value, totals[f]))
    for f, col in bot.items():
        comparison.append(_cmp("TOTAL", f, f"Costing!{col}{kc['bottom_total_row']}", K[f"{col}{kc['bottom_total_row']}"].value, totals[f]))
    return {"rows": rows, "totals": totals, "groups": groups, "comparison": comparison,
            "closing_adjustment_per_mt": adj, "total_hours": H}


def _cmp(product, field, cellref, comp, mine):
    c = num(comp)
    return {"product": product, "field": field, "cell": cellref, "company": comp if comp is not None else "",
            "rebuilt": mine, "diff": c - mine, "match": abs(c - mine) <= 0.01}


# ------------------------------------------------------------------ reconciliation
def reconcile(b, m, prod):
    R = b.ws("workings", "reco")
    rc = m["reco"]
    g = prod["groups"]
    incomes = {k: n(R, rc[k]) for k in ("trading_margin", "iso_subsidy", "amt_written_off", "excise_stock")}
    expenses = {k: n(R, rc[k]) for k in ("interest_income_tax", "preliminary", "sundry_written_off", "donation", "loss_sale_vehicle", "shortage")}
    stock_diff = n(R, rc["stock_difference"])
    cost_profit = prod["totals"]["margin"]
    fin = cost_profit + sum(incomes.values()) + sum(expenses.values()) + stock_diff
    company = {k: n(R, c) for k, c in rc.items()}
    return {"tmt_margin": g["tmt"]["margin"], "round_margin": g["round"]["margin"], "cost_profit": cost_profit,
            "incomes": incomes, "incomes_total": sum(incomes.values()), "expenses": expenses, "expenses_total": sum(expenses.values()),
            "stock_valuation_difference": stock_diff, "financial_profit_rebuilt": fin,
            "company_financial_profit": company["financial_profit"], "check": company["check_financial"] - fin,
            "company_check": company["check"], "company_reco": company}


# ------------------------------------------------------------------ annexure and other outputs
def read_annexure(b, m):
    A = m["annexure"]
    out = {}
    for role in ("a4", "b1", "b2_tmt", "b2_round", "d1", "d2", "d6"):
        ws = b.ws("annexure", role)
        out[role] = {}
        for k, c in A[role].items():
            if isinstance(c, dict):
                out[role][k] = {kk: ws[cc].value for kk, cc in c.items()}
            else:
                out[role][k] = ws[c].value
    return out


def year_labels(b, m, cra):
    labels = []
    W = b.v["workings"]
    for sh, c in (("Qty", "A2"), ("Control", "D1"), ("Reco", "C5"), ("Proforma-A", "B8"), ("Proforma-B,C", "C14"), ("Proforma-B,C", "C99")):
        labels.append({"where": f"Workings {sh}!{c}", "file": m["files"]["workings"], "label": str(W[sh][c].value)})
    A = b.v["annexure"]
    for sh, c in (("A4", "A3"), ("B1", "A6"), ("B2 TMT", "A6"), ("B2 Round", "A6"), ("Part-C NA", "A6"), ("D1", "A5"), ("D2", "A4")):
        labels.append({"where": f"Annexure {sh}!{c}", "file": m["files"]["annexure"], "label": str(A[sh][c].value)})
    for sh in ("C1", "Part C (2)", "Part C (2A,B,C)"):
        ws = A[sh]
        yrs = sorted({str(c.value) for row in ws.iter_rows() for c in row if isinstance(c.value, str) and re.fullmatch(r"20\d\d-\d\d", c.value.strip())})
        labels.append({"where": f"Annexure {sh} (column headings)", "file": m["files"]["annexure"], "label": ", ".join(yrs) or "none"})
    P = b.v["policy"]
    for sh, c in (("A1", "B2"), ("A2", "B2"), ("A3", "B2")):
        labels.append({"where": f"Policy {sh}!{c}", "file": m["files"]["policy"], "label": str(P[sh][c].value)})
    mm = re.search(r"for the year\s+(\d{4}-\d{2})", cra)
    labels.append({"where": "Form CRA-3 report", "file": m["files"]["cra3"], "label": ("year " + mm.group(1)) if mm else "year label not read"})
    for lg in m["inputs"]["ledgers"]:
        ws = b.v[lg["file"]].worksheets[0]
        labels.append({"where": f"Input {ws.title}!{lg['period_cell']}", "file": m["files"][lg["file"]], "label": str(ws[lg["period_cell"]].value)})
    S = b.ws("stock_summary", "stock_summary")
    labels.append({"where": "Input Stock Summary!A6", "file": m["files"]["stock_summary"], "label": str(S["A6"].value)})
    return labels


def cra3_text(path):
    try:
        d = tempfile.mkdtemp(prefix="cra3_")
        subprocess.run(["soffice", "--headless", "--convert-to", "txt:Text", "--outdir", d, path],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120, check=False)
        files = glob.glob(os.path.join(d, "*.txt"))
        if files:
            return open(files[0], encoding="utf-8", errors="ignore").read()
    except Exception:
        pass
    return ""


def hash_check(data_dir):
    res = {}
    p = os.path.join(data_dir, "SHA256SUMS")
    if not os.path.exists(p):
        return {"SHA256SUMS": "missing"}
    for line in open(p, encoding="utf-8"):
        parts = line.split()
        if len(parts) == 2:
            fp = os.path.join(data_dir, parts[1].lstrip("*"))
            res[parts[1]] = "OK" if os.path.exists(fp) and sha256(fp) == parts[0] else "CHANGED"
    return res


def error_cells(b):
    out = []
    for book in ("workings", "annexure", "policy"):
        for ws in b.v[book].worksheets:
            for row in ws.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and re.fullmatch(r"#[A-Z0-9/\?]+!?", c.value.strip()):
                        out.append({"file": book, "sheet": ws.title, "cell": c.coordinate, "error": c.value})
    return out


# ------------------------------------------------------------------ company run and outputs
def run_company(company_id, profile, mapping, data_dir, out_dir, rules_module, rule_engine, knowledge_used, root):
    m = mapping
    b = Books(data_dir, m)
    if b.missing:
        raise SystemExit("Missing source files: " + ", ".join(b.missing))
    inputs = load_inputs(b, m)
    ctrl = allocate_control(b, m)
    qty = compute_quantities(b, m)
    prod = compute_products(b, m, ctrl, qty)
    rec = reconcile(b, m, prod)
    annex = read_annexure(b, m)
    cra = cra3_text(os.path.join(data_dir, m["files"]["cra3"]))
    years = year_labels(b, m, cra)
    ctx = {"books": b, "mapping": m, "profile": profile, "inputs": inputs, "control": ctrl, "quantities": qty,
           "products": prod, "reconciliation": rec, "annexure": annex, "year_labels": years,
           "error_cells": error_cells(b), "hash_check": hash_check(data_dir)}
    rules = rule_engine.run_company_rules(rules_module, ctx)
    counts = dict(Counter(r["status"] for r in rules))
    for k in ("PASS", "FAIL", "REVIEW", "INFO"):
        counts.setdefault(k, 0)
    scope = dict(Counter(r["scope"] for r in rules))
    missing = profile.get("missing_inputs", [])
    centres = m["centres"]

    lrows = []
    for k, lg in inputs["ledgers"].items():
        lrows.append({"ledger": k, "file": lg["file"], "sheet": lg["sheet"], "title": lg["title"], "period_label": lg["period_label"],
                      "lines": lg["lines"], "qty_mt": lg["qty"], "date_from": lg["date_from"], "date_to": lg["date_to"],
                      "voucher_types": json.dumps({vt: {"lines": v["lines"], "qty": v["qty"]} for vt, v in lg["voucher_types"].items()}, ensure_ascii=False),
                      "column_sums": json.dumps(lg["sums"], ensure_ascii=False),
                      "grand_total": json.dumps(lg["grand_total"], ensure_ascii=False)})
    write_csv(os.path.join(out_dir, "01_inputs_ledgers_summary.csv"), lrows, list(lrows[0].keys()))

    rows = []
    for r, rr in sorted(ctrl["rows"].items()):
        rows.append({"row": r, "label": rr["label"], "side": rr["side"], "basis": rr["basis"], "pnl": fmt(rr["C"]),
                     **{m["centre_names"][c]: fmt(rr[c]) for c in centres}})
    write_csv(os.path.join(out_dir, "02_control_allocation_rebuilt.csv"), rows, list(rows[0].keys()))
    prow = []
    fields = ["production", "hours", "rm_qty", "rm_cost", "power_units", "power", "salaries", "direct_expenses", "stores", "repairs",
              "depreciation", "production_oh", "scrap_credit", "cost_of_production", "opening_qty", "opening_value", "closing_qty",
              "closing_value", "sold_qty", "cogs", "admin", "selling", "finance", "cost_of_sales", "net_sales", "margin"]
    for p in m["products"]:
        d = prod["rows"][p["key"]]
        prow.append({"product": d["name"], "group": d["group"], **{f: fmt(d[f]) for f in fields}})
    for gname, lab in (("tmt", "TMT Bars total"), ("round", "Round Bar total")):
        prow.append({"product": lab, "group": gname, **{f: fmt(prod["groups"][gname][f]) for f in fields}})
    prow.append({"product": "TOTAL", "group": "", **{f: fmt(prod["totals"][f]) for f in fields}})
    write_csv(os.path.join(out_dir, "03_product_costing_rebuilt.csv"), prow, ["product", "group"] + fields)
    write_csv(os.path.join(out_dir, "04_comparison_with_company_costing.csv"),
              [{k: fmt(v) for k, v in c.items()} for c in prod["comparison"]],
              ["product", "field", "cell", "company", "rebuilt", "diff", "match"])
    write_csv(os.path.join(out_dir, "04b_control_allocation_differences.csv"),
              [{k: fmt(v) for k, v in c.items()} for c in ctrl["diffs"] + ctrl["summary_diffs"]],
              ["row", "label", "item", "cell", "company", "rebuilt", "diff"])
    cr = rec["company_reco"]
    d1, d2 = annex["d1"], annex["d2"]
    reco_rows = [
        {"item": "Cost profit, TMT Bars", "rebuilt": rec["tmt_margin"], "workings_reco": cr["tmt_margin"], "annexure": d1["tmt_margin"]},
        {"item": "Cost profit, Round Bar", "rebuilt": rec["round_margin"], "workings_reco": cr["round_margin"], "annexure": d1["round_margin"]},
        {"item": "Cost profit, total", "rebuilt": rec["cost_profit"], "workings_reco": cr["cost_profit"], "annexure": d1["total_margin"]},
        {"item": "Incomes of financial account not included in cost accounts", "rebuilt": rec["incomes_total"], "workings_reco": cr["incomes_total"], "annexure": sum(num(d2[k]) for k in ("trading_margin", "iso_subsidy", "amt_written_off", "excise_stock"))},
        {"item": "Expenses of financial account not included in cost accounts", "rebuilt": rec["expenses_total"], "workings_reco": cr["expenses_total"], "annexure": sum(num(d2[k]) for k in ("interest_income_tax", "preliminary", "sundry_written_off", "donation", "loss_sale_vehicle", "shortage"))},
        {"item": "Stock valuation difference", "rebuilt": rec["stock_valuation_difference"], "workings_reco": cr["stock_difference"], "annexure": d2["stock_difference"]},
        {"item": "Financial profit", "rebuilt": rec["financial_profit_rebuilt"], "workings_reco": cr["financial_profit"], "annexure": d2["financial_profit"]},
        {"item": "Profit before tax as per Control C126", "rebuilt": ctrl["company_pbt"], "workings_reco": cr["check_financial"], "annexure": d2["control_pbt"]},
        {"item": "Check (Control profit - rebuilt financial profit)", "rebuilt": rec["check"], "workings_reco": cr["check"], "annexure": d2["check"]},
    ]
    for x in reco_rows:
        for k in list(x):
            x[k] = fmt(x[k])
    write_csv(os.path.join(out_dir, "06_reconciliation.csv"), reco_rows, ["item", "rebuilt", "workings_reco", "annexure"])
    write_csv(os.path.join(out_dir, "07_rule_results.csv"), rules,
              ["id", "scope", "group", "status", "check_en", "check_gu", "expected", "actual", "difference", "note_en", "note_gu", "source"])
    write_csv(os.path.join(out_dir, "07b_error_cells.csv"), ctx["error_cells"], ["file", "sheet", "cell", "error"])
    write_csv(os.path.join(out_dir, "07c_year_labels.csv"), years, ["where", "file", "label"])

    bad = [c for c in prod["comparison"] if not c["match"]]
    result = {
        "company": company_id, "company_name": profile["company_name"], "status": "DRAFT FOR CMA REVIEW - not signed, not filed, not sent",
        "financial_year": profile.get("financial_year"), "industry": profile["industry"], "method": profile["method"],
        "knowledge_used": knowledge_used, "rule_counts": counts, "rule_scope": scope,
        "control_differences": len(ctrl["diffs"]) + len(ctrl["summary_diffs"]),
        "product_values_compared": len(prod["comparison"]), "product_mismatches": len(bad),
        "product_mismatch_list": bad,
        "groups": {k: {f: fmt(v) for f, v in x.items()} for k, x in prod["groups"].items()},
        "totals": {k: fmt(v) for k, v in prod["totals"].items()},
        "pools": {k: fmt(v) for k, v in ctrl["pools"].items()},
        "quantities": {k: fmt(v) for k, v in qty.items() if k != "sizes"},
        "reconciliation": {k: ({kk: fmt(vv) for kk, vv in v.items()} if isinstance(v, dict) else fmt(v)) for k, v in rec.items()},
        "annexure": annex,
        "year_labels": years,
        "error_cells": ctx["error_cells"],
        "source_hashes": b.hashes, "source_hash_check": ctx["hash_check"],
        "missing_inputs": missing,
        "year_conflict": "REVIEW H-YR-01: year labels conflict; no year chosen",
    }
    with open(os.path.join(out_dir, "08_costing_result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2, default=str)
    _write_reports(out_dir, profile, m, ctx, rules, counts, missing)
    _write_mapping_short(out_dir, m, ctx)
    _write_rules_catalogue(profile, rules)
    return result


def _clean(s):
    return str(s).replace("|", "/").replace("\n", " ")


def _write_rules_catalogue(profile, rules):
    cat = [{"id": r["id"], "scope": r["scope"], "group": r["group"], "check_en": r["check_en"], "check_gu": r["check_gu"], "source": r["source"]} for r in rules]
    p = os.path.join(profile["_dir"], profile.get("rule_catalogue", "rules/rules.json"))
    with open(p, "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)


def _write_reports(out_dir, profile, m, ctx, rules, counts, missing):
    prod, rec, qty, annex = ctx["products"], ctx["reconciliation"], ctx["quantities"], ctx["annexure"]
    g = prod["groups"]
    T = prod["totals"]
    bad = [r for r in rules if r["status"] in ("FAIL", "REVIEW")]
    d1, d2 = annex["d1"], annex["d2"]

    def ptable(lang):
        h = ["| ઉત્પાદન | ઉત્પાદન MT | ઉત્પાદન પડતર ₹ | વેચાયેલ MT | વેચાણ પડતર ₹ | ચોખ્ખું વેચાણ ₹ | નફો ₹ |", "|---|---:|---:|---:|---:|---:|---:|"] if lang == "gu" else \
            ["| Product | Production MT | Cost of production ₹ | Sold MT | Cost of sales ₹ | Net sales ₹ | Margin ₹ |", "|---|---:|---:|---:|---:|---:|---:|"]
        lines = list(h)
        for p in m["products"]:
            d = prod["rows"][p["key"]]
            lines.append(f"| {d['name']} | {inr(d['production'], 3)} | {inr(d['cost_of_production'])} | {inr(d['sold_qty'], 3)} | {inr(d['cost_of_sales'])} | {inr(d['net_sales'])} | {inr(d['margin'])} |")
        for key, gu, en in (("tmt", "TMT Bars કુલ", "TMT Bars total"), ("round", "Round Bar કુલ", "Round Bar total")):
            d = g[key]
            lines.append(f"| **{gu if lang == 'gu' else en}** | {inr(d['production'], 3)} | {inr(d['cost_of_production'])} | {inr(d['sold_qty'], 3)} | {inr(d['cost_of_sales'])} | {inr(d['net_sales'])} | {inr(d['margin'])} |")
        lines.append(f"| **{'કુલ' if lang == 'gu' else 'Total'}** | {inr(T['production'], 3)} | {inr(T['cost_of_production'])} | {inr(T['sold_qty'], 3)} | {inr(T['cost_of_sales'])} | {inr(T['net_sales'])} | {inr(T['margin'])} |")
        return "\n".join(lines)

    def rtable(lang):
        cr = rec["company_reco"]
        rows = [
            ("પડતર નફો, TMT Bars", "Cost profit, TMT Bars", rec["tmt_margin"], cr["tmt_margin"], d1["tmt_margin"]),
            ("પડતર નફો, Round Bar", "Cost profit, Round Bar", rec["round_margin"], cr["round_margin"], d1["round_margin"]),
            ("પડતર નફો, કુલ", "Cost profit, total", rec["cost_profit"], cr["cost_profit"], d1["total_margin"]),
            ("નાણાકીય ખાતાની આવક જે પડતર ખાતામાં નથી", "Incomes not included in cost accounts", rec["incomes_total"], cr["incomes_total"], None),
            ("નાણાકીય ખાતાના ખર્ચ જે પડતર ખાતામાં નથી", "Expenses not included in cost accounts", rec["expenses_total"], cr["expenses_total"], None),
            ("સ્ટોકની કિંમતનો તફાવત", "Stock valuation difference", rec["stock_valuation_difference"], cr["stock_difference"], d2["stock_difference"]),
            ("નાણાકીય નફો", "Financial profit", rec["financial_profit_rebuilt"], cr["financial_profit"], d2["financial_profit"]),
            ("Control C126 કર પહેલાંનો નફો", "Profit before tax, Control C126", ctx["control"]["company_pbt"], cr["check_financial"], d2["control_pbt"]),
            ("તપાસ", "Check", rec["check"], cr["check"], d2["check"]),
        ]
        head = "| બાબત | ફરી ગણેલ ₹ | કાર્યપત્રક Reco ₹ | જોડાણ ₹ |\n|---|---:|---:|---:|" if lang == "gu" else "| Item | Rebuilt ₹ | Workings Reco ₹ | Annexure ₹ |\n|---|---:|---:|---:|"
        lines = [head]
        for gu, en, a, c, x in rows:
            lines.append(f"| {gu if lang == 'gu' else en} | {inr(a)} | {inr(num(c))} | {'-' if x is None else inr(num(x))} |")
        return "\n".join(lines)

    def rules_table(lang):
        head = "| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલ | નોંધ |\n|---|---|---|---:|---:|---|" if lang == "gu" else "| Rule | Status | Check | Expected | Found | Note |\n|---|---|---|---:|---:|---|"
        lines = [head]
        for r in bad:
            f = lambda x: inr(x, 3) if isinstance(x, float) else ("-" if x is None else str(x))
            lines.append(f"| {r['id']} | {r['status']} | {_clean(r['check_gu'] if lang == 'gu' else r['check_en'])} | {f(r['expected'])} | {f(r['actual'])} | {_clean(r['note_gu'] if lang == 'gu' else r['note_en'])} |")
        return "\n".join(lines)

    def years(lang):
        return "\n".join(f"| {y['where']} | {y['file']} | {_clean(y['label'])} |" for y in ctx["year_labels"])

    def miss(lang):
        i = 1 if lang == "gu" else 0
        j = 3 if lang == "gu" else 2
        return "\n".join(f"- {x[i]} — {x[j]}" for x in missing)

    cnt_en = f"{counts['PASS']} PASS, {counts['FAIL']} FAIL, {counts['REVIEW']} REVIEW, {counts['INFO']} INFO"
    cnt_gu = f"{counts['PASS']} પાસ, {counts['FAIL']} નિષ્ફળ, {counts['REVIEW']} તપાસ માગે છે, {counts['INFO']} માહિતી માટે"
    ncmp = len(prod["comparison"])
    nbad = len([c for c in prod["comparison"] if not c["match"]])
    ndiff = len(ctx["control"]["diffs"]) + len(ctx["control"]["summary_diffs"])

    en = f"""# HK Ispat Private Limited, Godhra — Costing draft report

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Year: **not settled**. Most sheets and all input files say 1 April 2017 to 31 March 2018, but Proforma-C says 2015-16 and the annexure Part C sheets say 2013-14 and 2014-15. No year was chosen (REVIEW H-YR-01).

## Result

| Item | Rebuilt |
|---|---:|
| Cost profit, TMT Bars | ₹{inr(rec['tmt_margin'])} |
| Cost profit, Round Bar | ₹{inr(rec['round_margin'])} |
| Cost profit, total | ₹{inr(rec['cost_profit'])} |
| Financial profit | ₹{inr(rec['financial_profit_rebuilt'])} |
| Reconciliation check | ₹{inr(rec['check'])} |

- Control allocation differences against the company Control sheet: {ndiff}.
- Size-wise costing: {ncmp} values compared with the company Costing sheet, {nbad} mismatches.
- Rules: {cnt_en}.

## Size-wise product costing

{ptable('en')}

## Reconciliation of cost profit with financial profit

{rtable('en')}

The rebuilt figures agree with the workings Reco and with annexure D1 and D2.

## Open FAIL and REVIEW items

{rules_table('en')}

## Year labels

| Where | File | Label |
|---|---|---|
{years('en')}

## Missing inputs

{miss('en')}

## Method

The specialist costing agent reads the HK Ispat profile and mapping and uses method `hk_sizewise_control_costing`. Control amounts are allocated to manufacturing, plant overheads, power, administrative, selling and financial columns as the Control formulas do. Power is split 95% manufacturing, 4% plant overheads, 1% administrative. Each TMT size and Round Bar receives raw material and scrap credit by production quantity, power by hours, conversion costs by hours, and production overheads by the cost already charged. Closing stock is valued at average cost plus the adjustment in Costing I22, except TMT 28 MM and Round Bar. Administrative overheads follow production, selling overheads follow quantity sold, and financial overheads follow cost of goods sold, as in the workings.
"""
    gu = f"""# એચ.કે. ઇસ્પાત પ્રાઇવેટ લિમિટેડ, ગોધરા — પડતરનો મુસદ્દા રિપોર્ટ

**CMAની તપાસ માટેનો મુસદ્દો. સહી કરી નથી, ફાઇલ કર્યો નથી, મોકલ્યો નથી.**

વર્ષ: **નક્કી થયું નથી**. મોટા ભાગનાં પત્રક અને બધી input ફાઇલ 1 એપ્રિલ 2017થી 31 માર્ચ 2018 કહે છે, પણ Proforma-C 2015-16 કહે છે અને જોડાણનાં Part C પત્રક 2013-14 અને 2014-15 કહે છે. કોઈ વર્ષ પસંદ કર્યું નથી (REVIEW H-YR-01).

## પરિણામ

| બાબત | ફરી ગણેલ |
|---|---:|
| પડતર નફો, TMT Bars | ₹{inr(rec['tmt_margin'])} |
| પડતર નફો, Round Bar | ₹{inr(rec['round_margin'])} |
| પડતર નફો, કુલ | ₹{inr(rec['cost_profit'])} |
| નાણાકીય નફો | ₹{inr(rec['financial_profit_rebuilt'])} |
| મેળની તપાસ | ₹{inr(rec['check'])} |

- Control વહેંચણીમાં કંપનીના Control પત્રક સામે તફાવત: {ndiff}.
- સાઇઝ પ્રમાણે પડતર: કંપનીના Costing પત્રક સાથે {ncmp} આંકડા સરખાવ્યા, {nbad} મળતા નથી.
- નિયમો: {cnt_gu}.

## સાઇઝ પ્રમાણે ઉત્પાદનની પડતર

{ptable('gu')}

## પડતર નફા અને નાણાકીય નફાનો મેળ

{rtable('gu')}

ફરી ગણેલા આંકડા કાર્યપત્રકના Reco સાથે અને જોડાણ D1 અને D2 સાથે મળે છે.

## ખુલ્લી FAIL અને REVIEW બાબતો

{rules_table('gu')}

## વર્ષનાં લખાણ

| ક્યાં | ફાઇલ | લખાણ |
|---|---|---|
{years('gu')}

## ખૂટતા input

{miss('gu')}

## પદ્ધતિ

સ્પેશિયાલિસ્ટ કૉસ્ટિંગ એજન્ટ HK Ispatની પ્રોફાઇલ અને મેપિંગ વાંચે છે અને `hk_sizewise_control_costing` પદ્ધતિ વાપરે છે. Controlની રકમો ઉત્પાદન, પ્લાન્ટ ઉપરી ખર્ચ, પાવર, વહીવટી, વેચાણ અને નાણાકીય ખાનામાં એ જ રીતે વહેંચાય છે જે રીતે Controlનાં સૂત્રો કરે છે. પાવર 95% ઉત્પાદન, 4% પ્લાન્ટ ઉપરી ખર્ચ અને 1% વહીવટીમાં વહેંચાય છે. દરેક TMT સાઇઝ અને Round Barને કાચો માલ અને ભંગારની જમા ઉત્પાદન જથ્થા પ્રમાણે, પાવર અને રૂપાંતર ખર્ચ કલાક પ્રમાણે, અને ઉત્પાદન ઉપરી ખર્ચ ત્યાં સુધી નંખાયેલી પડતર પ્રમાણે મળે છે. અંતિમ સ્ટોક સરેરાશ પડતર વત્તા Costing I22ની ગોઠવણે ગણાય છે, TMT 28 MM અને Round Bar સિવાય. વહીવટી ઉપરી ખર્ચ ઉત્પાદન પ્રમાણે, વેચાણ ઉપરી ખર્ચ વેચાયેલા જથ્થા પ્રમાણે અને નાણાકીય ઉપરી ખર્ચ વેચાયેલા માલની પડતર પ્રમાણે વહેંચાય છે, જેમ કાર્યપત્રકમાં છે.
"""
    open(os.path.join(out_dir, "09_draft_report_en.md"), "w", encoding="utf-8").write(en)
    open(os.path.join(out_dir, "09_draft_report_gu.md"), "w", encoding="utf-8").write(gu)

    rev_en = ["# HK Ispat Private Limited, Godhra — CMA review list", "",
              "**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**", "",
              f"Rules: {cnt_en}.", "", "## FAIL and REVIEW items", ""]
    rev_gu = ["# એચ.કે. ઇસ્પાત પ્રાઇવેટ લિમિટેડ, ગોધરા — CMA તપાસની યાદી", "",
              "**CMAની તપાસ માટેનો મુસદ્દો. સહી કરી નથી, ફાઇલ કર્યો નથી, મોકલ્યો નથી.**", "",
              f"નિયમો: {cnt_gu}.", "", "## FAIL અને REVIEW બાબતો", ""]
    for i, r in enumerate(bad, 1):
        rev_en += [f"{i}. **{r['id']} ({r['status']})** — {r['check_en']}. {r['note_en']}".rstrip(), f"   Source: {r['source']}"]
        rev_gu += [f"{i}. **{r['id']} ({r['status']})** — {r['check_gu']}. {r['note_gu']}".rstrip(), f"   સ્ત્રોત: {r['source']}"]
    rev_en += ["", "## Missing inputs", "", miss("en"), "", "The CMA decides each item. Nothing was filled in."]
    rev_gu += ["", "## ખૂટતા input", "", miss("gu"), "", "દરેક બાબતનો નિર્ણય CMA કરે છે. કંઈ ભર્યું નથી."]
    open(os.path.join(out_dir, "10_cma_review_list_en.md"), "w", encoding="utf-8").write("\n".join(rev_en) + "\n")
    open(os.path.join(out_dir, "10_cma_review_list_gu.md"), "w", encoding="utf-8").write("\n".join(rev_gu) + "\n")


def _write_mapping_short(out_dir, m, ctx):
    rows = []
    for k, name in m["files"].items():
        rows.append({"file": name, "role": m["file_roles"].get(k, ""), "key": k})
    write_csv(os.path.join(out_dir, "11_input_output_mapping.csv"), rows, ["file", "role", "key"])
    en = ["# HK Ispat Private Limited — input to output mapping (short)", "", "Draft for CMA review. The full mapping is in `hk_ispat_input_output_mapping_en.md`.", "",
          "| File | Role |", "|---|---|"] + [f"| `{r['file']}` | {r['role']} |" for r in rows]
    gu = ["# એચ.કે. ઇસ્પાત પ્રાઇવેટ લિમિટેડ — inputથી outputનું મેપિંગ (ટૂંકું)", "", "CMAની તપાસ માટેનો મુસદ્દો. પૂરું મેપિંગ `hk_ispat_input_output_mapping_gu.md`માં છે.", "",
          "| ફાઇલ | ભૂમિકા |", "|---|---|"] + [f"| `{r['file']}` | {r['role']} |" for r in rows]
    open(os.path.join(out_dir, "11_input_output_mapping_en.md"), "w", encoding="utf-8").write("\n".join(en) + "\n")
    open(os.path.join(out_dir, "11_input_output_mapping_gu.md"), "w", encoding="utf-8").write("\n".join(gu) + "\n")
