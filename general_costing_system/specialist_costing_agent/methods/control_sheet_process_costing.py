#!/usr/bin/env python3
"""Costing method: Control-sheet (Proforma F) allocation + process product costing.

This module is part of the general specialist costing agent. It contains the calculation
steps, but no company file name, sheet name, cell, row, plant, product or year.
All of those come from the company mapping (companies/<company>/mapping.json), which is
passed in as `m`. A company whose workings follow the same Control-sheet layout can reuse
this method with its own mapping. (DRAFT FOR CMA REVIEW)
"""
import datetime, hashlib, os, re
from collections import Counter

import openpyxl


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


class Books:
    """Loads the company files named in the mapping. Read-only."""

    def __init__(self, data_dir, m):
        self.dir = data_dir
        self.m = m
        self.v, self.f = {}, {}
        self.hashes = {}
        for k, name in m["files"].items():
            p = os.path.join(data_dir, name)
            if not os.path.exists(p):
                raise FileNotFoundError(p)
            self.hashes[name] = sha256(p)
            self.v[k] = openpyxl.load_workbook(p, data_only=True)
            self.f[k] = openpyxl.load_workbook(p, data_only=False)

    def sheet(self, role):
        return self.m["sheets"][role]

    def val(self, book, sheet, cell):
        return self.v[book][sheet][cell].value

    def n(self, book, sheet, cell):
        return num(self.val(book, sheet, cell))

    def formula(self, book, sheet, cell):
        v = self.f[book][sheet][cell].value
        return v if isinstance(v, str) and v.startswith("=") else None


def products(m):
    return [(p["key"], p["name"], p["costing_row"], p["plant"]) for p in m["products"]]


# ---------------------------------------------------------------- ledgers
def read_ledger(ws, layout):
    col = layout["columns"]
    rows = list(ws.iter_rows(values_only=True))
    hdr = None
    for i, r in enumerate(rows):
        if r and any(isinstance(x, str) and x.strip() == layout["header_text"] for x in r):
            hdr = i
            break
    header = [str(x).strip() if x is not None else "" for x in rows[hdr]]
    tx, totals = [], None
    get = lambda r, k: r[col[k]] if len(r) > col[k] else None
    for i, r in enumerate(rows[hdr + 1:], start=hdr + 1):
        if isinstance(r[0], datetime.datetime):
            tx.append({"row": i + 1, "date": r[0], "party": get(r, "party"), "vtype": get(r, "vtype"), "vch": get(r, "vch"),
                       "qty": get(r, "qty"), "value": get(r, "value"), "gross": get(r, "gross"), "salescol": get(r, "salescol"),
                       "excise": get(r, "excise")})
        elif r and any(isinstance(x, str) and layout["grand_total_text"] in x.lower() for x in r[:2]):
            totals = {"row": i + 1, "qty": get(r, "qty"), "value": get(r, "value"), "gross": get(r, "gross"),
                      "salescol": get(r, "salescol"), "excise": get(r, "excise")}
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


def load_ledgers(b, m):
    L = {}
    for lg in m["ledgers"]:
        wb = b.v[lg["file"]]
        ws = wb[m["sheets"][lg["sheet"]]] if lg["sheet"] else wb.worksheets[0]
        L[lg["key"]] = read_ledger(ws, m["ledger_layout"])
    return L


# ---------------------------------------------------------------- trial balance
def load_tb(b, m):
    ws = b.v["tb"][b.sheet("tb")]
    lay = m["tb_layout"]
    tb = {}
    for r in ws.iter_rows(min_row=lay["first_row"], values_only=True):
        if r[lay["name"]] is None:
            continue
        name = str(r[lay["name"]]).strip()
        tb.setdefault(name, {"opening": num(r[lay["opening"]]), "debit": num(r[lay["debit"]]),
                             "credit": num(r[lay["credit"]]), "closing": num(r[lay["closing"]])})
    return tb


# ---------------------------------------------------------------- summary input
def load_summary(b, m):
    s = b.v["summary"][b.sheet("summary")]
    g = lambda c: s[c].value
    lay = m["summary_layout"]
    out = {"year": g(lay["year"]), "products": {},
           "vat": {k: num(g(c)) for k, c in lay["vat"].items()},
           "notes": [str(g(f"{lay['notes']['col']}{r}")) for r in range(lay["notes"]["rows"][0], lay["notes"]["rows"][1] + 1)
                     if g(f"{lay['notes']['col']}{r}")],
           "grand_sales": num(g(lay["grand_sales"])), "grand_excise": num(g(lay["grand_excise"]))}
    for key in lay:
        if key.startswith("rm_"):
            out[key] = {k: num(g(c)) for k, c in lay[key].items()}
    pl = lay["products"]
    for r in range(pl["rows"][0], pl["rows"][1] + 1):
        out["products"][r] = {"name": g(f"{pl['name']}{r}"), "qty": g(f"{pl['qty']}{r}"),
                              "net_sales": num(g(f"{pl['net_sales']}{r}")), "excise": num(g(f"{pl['excise']}{r}"))}
    return out


# ---------------------------------------------------------------- company workings inputs
def load_company_inputs(b, m):
    """Inputs that exist only inside the company's workings workbook."""
    qs, cs, ks = b.sheet("qty"), b.sheet("control"), b.sheet("costing")
    Q = lambda c: b.n("workings", qs, c)
    C = lambda c: b.n("workings", cs, c)
    K = lambda c: b.n("workings", ks, c)
    qi = m["qty_inputs"]
    cl = m["control_layout"]
    CENTRES = m["centres"]
    inp = {"rm_qty": {}}
    for fld, cells in qi["rm_qty"].items():
        sign = -1 if fld in ("sales", "closing") else 1
        inp["rm_qty"][fld] = {k: sign * Q(c) for k, c in cells.items()}
    for fld in ("production", "fg_opening_qty", "rm_weight"):
        inp[fld] = {k: Q(c) for k, c in qi[fld].items()}
    inp["fg_closing_qty"] = {k: -Q(c) for k, c in qi["fg_closing_qty"].items()}
    inp["staff"] = {c: C(f"{c}{cl['staff_row']}") for c in CENTRES}
    inp["workers"] = {c: C(f"{c}{cl['workers_row']}") for c in CENTRES}
    inp["stores_pct"] = {c: C(f"{c}{cl['stores_pct_row']}") for c in CENTRES}
    inp["power_units_total"] = C(cl["power_units_total"])
    inp["power_pct"] = {c: C(cell) for c, cell in cl["power_pct"].items()}
    inp["fg_opening_value"], inp["fg_closing_extra"] = {}, {}
    for key, _, row, _ in products(m):
        inp["fg_opening_value"][key] = K(f"{qi['fg_opening_value_col']}{row}")
    for key, _, row, _ in products(m):
        f = b.formula("workings", ks, f"{qi['fg_closing_formula_col']}{row}") or ""
        mm = re.search(qi["fg_closing_extra_pattern"], f)
        extra = 0.0
        if mm:
            expr = mm.group(1).strip()
            if re.fullmatch(r"[0-9\.\*\s]+", expr):
                extra = 1.0
                for part in expr.split("*"):
                    extra *= float(part)
        inp["fg_closing_extra"][key] = {"amount": extra, "formula": f}
    return inp


# ---------------------------------------------------------------- control allocation
def allocate_control(b, inp, m):
    """Rebuild Control sheet allocation from the P&L column and the allocation bases, following the mapping plan."""
    C = lambda c: b.n("workings", b.sheet("control"), c)
    CENTRES = m["centres"]
    NAMES = m["centre_names"]
    cl = m["control_layout"]
    plan = m["control_allocation"]
    PC, DC, EC, FC = cl["pnl_col"], cl["not_for_costing_col"], cl["direct_col"], cl["balance_col"]
    staff, workers, stores = inp["staff"], inp["workers"], inp["stores_pct"]
    tot_staff = sum(staff.values())
    tot_sw = tot_staff + sum(workers.values())
    tot_stores = sum(stores.values())
    rebuilt, diffs = {}, []

    def base_row(r):
        return {"C": C(f"{PC}{r}"), "D": C(f"{DC}{r}"), "E": C(f"{EC}{r}")}

    def put(r, alloc, label, basis):
        d = base_row(r)
        F = d["C"] - d["D"] - d["E"]
        full = {c: 0.0 for c in CENTRES}
        full.update(alloc)
        rebuilt[r] = {"label": label, "basis": basis, "C": d["C"], "D": d["D"], "E": d["E"], "F": F, **full}
        for c in CENTRES + [FC]:
            comp = C(f"{c}{r}")
            mine = F if c == FC else full[c]
            if abs(comp - mine) > 0.01:
                diffs.append({"row": r, "label": label, "cell": f"{c}{r}", "company": comp, "rebuilt": mine, "diff": comp - mine})

    def label_of(r):
        return str(b.val("workings", b.sheet("control"), f"{cl['label_col']}{r}")).strip()

    # raw materials row: plant split given by the company, balance to direct treatment
    rr = plan["rm_row"]
    r = rr["row"]
    d = base_row(r)
    given = {c: C(cell) for c, cell in rr["given"].items()}
    bal = d["C"] - sum(given.values())
    rebuilt[r] = {"label": rr["label"], "basis": rr["basis"], "C": d["C"], "D": d["D"], "E": bal,
                  "F": sum(given.values()), **{c: 0.0 for c in CENTRES}, **given}
    for c, mine in [(EC, bal)] + list(given.items()):
        if abs(C(f"{c}{r}") - mine) > 0.01:
            diffs.append({"row": r, "label": rr["label"], "cell": f"{c}{r}", "company": C(f"{c}{r}"), "rebuilt": mine, "diff": C(f"{c}{r}") - mine})

    for st in plan["steps"]:
        r, t, label = st["row"], st["type"], st["label"]
        d = base_row(r)
        F = d["C"] - d["D"] - d["E"]
        if t == "none":
            put(r, {}, label, st["basis_if_not_for_costing"] if d["D"] else st["basis_else"])
        elif t == "by_base_residual":
            if st["base"] == "staff":
                alloc = {c: F / tot_staff * staff[c] for c in CENTRES}
            else:
                alloc = {c: F / tot_sw * (staff[c] + workers[c]) for c in CENTRES}
            if "ratio_centre" in st:
                rc = st["ratio_centre"]
                alloc[rc["centre"]] = rebuilt[rc["ratio_row"]][rc["centre"]] / rebuilt[rc["ratio_row"]][FC] * F
            res = st["residual"]
            alloc[res] = 0.0
            alloc[res] = F - sum(alloc[c] for c in CENTRES if c != res)
            put(r, alloc, label, st["basis"])
        elif t == "all_to":
            put(r, {st["centre"]: F}, label, st["basis"])
        elif t == "by_base":
            put(r, {c: F / tot_stores * stores[c] for c in CENTRES}, label, st["basis"])
        elif t == "given_balance":
            g = {c: C(cell) for c, cell in st["given"].items()}
            g[st["balance_to"]] = F - sum(g.values())
            put(r, g, label, st["basis"])
        elif t == "shares":
            put(r, {c: F * p for c, p in st["shares"].items()}, label, "Direct to " + ", ".join(NAMES[c] for c in st["shares"]))
        elif t in ("notcost", "directE"):
            put(r, {}, label, "Not for costing" if t == "notcost" else "Direct treatment (column E)")
        else:
            raise ValueError(f"unknown allocation step {t}")

    ex = plan["excise"]
    for r in range(ex["rows"][0], ex["rows"][1] + 1):
        label = b.val("workings", b.sheet("control"), f"{cl['label_col']}{r}")
        d = base_row(r)
        alloc = {}
        for c, v in ex["special"].get(str(r), {}).items():
            alloc[c] = d["C"] - d["D"] - d["E"] if v == "balance" else C(v)
        put(r, alloc, str(label).strip(), ex["basis"])

    dep = plan["depreciation"]
    for rs, col in dep["map"].items():
        r = int(rs)
        d = base_row(r)
        put(r, {} if col == "notcost" else {col: d["C"] - d["D"] - d["E"]}, dep["label_prefix"] + str(b.val("workings", b.sheet("control"), f"{cl['label_col']}{r}")).strip(),
            dep["basis_notcost"] if col == "notcost" else dep["basis"])

    for r in plan["sales_direct"]["rows"]:
        put(r, {}, label_of(r), plan["sales_direct"]["basis"])
    for st in plan["sales_split"]:
        r, d = st["row"], base_row(st["row"])
        if st["type"] == "split_balance":
            g = {c: C(cell) for c, cell in st["given"].items()}
            g[st["balance_to"]] = d["C"] - d["D"] - d["E"] - sum(g.values())
            put(r, g, st["label"], st["basis"])
        elif st["type"] == "all_pnl_to":
            put(r, {st["centre"]: d["C"]}, st["label"], st["basis"])
        else:
            put(r, {}, st["label"], st["basis"])
    for st in plan["other_income"]:
        r, col = st["row"], st["centre"]
        d = base_row(r)
        put(r, {} if col == "notcost" else {col: d["C"] - d["D"] - d["E"]}, label_of(r),
            "Not for costing" if col == "notcost" else "Financial overheads")

    def subtotal(r, members, label):
        rr_ = {c: sum(rebuilt[mm_][c] for mm_ in members) for c in [PC, DC, EC, FC] + CENTRES}
        rebuilt[r] = {"label": label, "basis": "subtotal", **rr_}
        for c in [PC] + CENTRES:
            if abs(C(f"{c}{r}") - rr_[c]) > 0.01:
                diffs.append({"row": r, "label": label, "cell": f"{c}{r}", "company": C(f"{c}{r}"), "rebuilt": rr_[c], "diff": C(f"{c}{r}") - rr_[c]})
    for st in plan["subtotals"]:
        members = list(range(st["members"][0], st["members"][1] + 1)) if st.get("members_range") else st["members"]
        subtotal(st["row"], members, st["label"])

    tot = {c: 0.0 for c in [PC, DC, EC, FC] + CENTRES}
    for r, rr_ in rebuilt.items():
        if rr_.get("basis") == "subtotal":
            continue
        for c in tot:
            tot[c] += rr_[c]
    margin = {c: -tot[c] for c in tot}

    sec = plan["secondary"]
    pp = inp["power_pct"]
    pct = {c: pp[c] for c in sec["power_targets_given_pct"]}
    pct[sec["power_target_balance_pct"]] = 100 - sum(pct.values())
    src = sec["power_source"]
    power_pool = -margin[src]
    targets = sec["power_targets_given_pct"] + [sec["power_target_balance_pct"]]
    power_alloc = {c: -power_pool * pct[c] / 100 for c in targets}
    power_alloc[src] = power_pool
    after_power = dict(margin)
    for c, v in power_alloc.items():
        after_power[c] += v
    basis = {c: -after_power[c] for c in sec["foh_targets"]}
    fsrc = sec["foh_source"]
    foh_pool = -(after_power[fsrc])
    foh_alloc = {c: -foh_pool * basis[c] / sum(basis.values()) if sum(basis.values()) else 0.0 for c in sec["foh_targets"]}
    foh_alloc[fsrc] = foh_pool
    final = dict(after_power)
    for c, v in foh_alloc.items():
        final[c] += v
    cols = [PC, DC, EC, FC] + CENTRES
    company_final = {c: C(f"{c}{cl['final_row']}") for c in cols}
    company_margin = {c: C(f"{c}{cl['margin_row']}") for c in cols}
    for c in company_margin:
        if abs(company_margin[c] - margin[c]) > 0.01:
            diffs.append({"row": cl["margin_row"], "label": "Margin before secondary allocation", "cell": f"{c}{cl['margin_row']}",
                          "company": company_margin[c], "rebuilt": margin[c], "diff": company_margin[c] - margin[c]})
    for c in company_final:
        if abs(company_final[c] - final[c]) > 0.01:
            diffs.append({"row": cl["final_row"], "label": "Total after power and factory overhead allocation", "cell": f"{c}{cl['final_row']}",
                          "company": company_final[c], "rebuilt": final[c], "diff": company_final[c] - final[c]})
    return {"rows": rebuilt, "margin_before": margin, "power_pct": pct, "power_alloc": power_alloc,
            "foh_alloc": foh_alloc, "final": final, "company_final": company_final, "diffs": diffs,
            "bases": {"staff_total": tot_staff, "staff_workers_total": tot_sw, "stores_pct_total": tot_stores}}


# ---------------------------------------------------------------- quantities
def compute_quantities(inp, m):
    rm = inp["rm_qty"]
    groups = m["rm_groups"]
    consumed = {}
    for gname, g in groups.items():
        if g.get("no_rm_sales_or_closing"):
            consumed[gname] = rm["opening"][gname] + rm["purchases"][gname]
        else:
            consumed[gname] = rm["opening"][gname] + rm["purchases"][gname] - rm["sales"].get(gname, 0) - rm["closing"][gname]
    consumed["company"] = rm["opening"]["company"] + rm["purchases"]["company"] - rm["sales"]["company"] - rm["closing"]["company"]
    prod = inp["production"]
    rm_prod, group_prod, burning = {}, {}, {}
    for gname, g in groups.items():
        gp = sum(prod[k] for k in g["products"])
        group_prod[gname] = gp
        for k in g["products"]:
            rm_prod[k] = consumed[gname] / gp * prod[k] if gp else 0.0
        if not g.get("no_rm_sales_or_closing"):
            burning[gname] = consumed[gname] - gp
    sold = {k: prod[k] + inp["fg_opening_qty"][k] - inp["fg_closing_qty"][k] for k in prod}
    out = {"rm_consumed": consumed, "rm_consumed_by_product": rm_prod, "sold": sold, "burning_loss": burning,
           "total_production": sum(group_prod.values())}
    for gname in group_prod:
        out[f"{gname}_production"] = group_prod[gname]
    return out


# ---------------------------------------------------------------- product costing
COMPS = ["rm_cost", "salaries", "power", "stores", "direct_expenses", "repairs", "depreciation", "factory_oh", "recoveries"]


def compute_products(b, inp, ctrl, qty, m):
    C = lambda c: b.n("workings", b.sheet("control"), c)
    rows = ctrl["rows"]
    fin = ctrl["final"]
    pc = m["product_costing"]
    refs = pc["row_refs"]
    prod = inp["production"]
    w = inp["rm_weight"]

    pools = {}
    for gname, parts in pc["rm_pools"].items():
        pools[gname] = sum(rows[refs[ref]][col] for ref, col in parts)

    res = {}
    for g in pc["groups"]:
        centre = g["centre"]
        keys = g["products"]
        rm_cost = {}
        if g.get("rm_cost_zero"):
            for k in keys:
                rm_cost[k] = 0.0
        else:
            eq = {k: prod[k] * w[k] for k in keys}
            eq_total = sum(eq.values())
            for k in keys:
                rm_cost[k] = pools[g["rm_pool"]] / eq_total * eq[k] if eq_total else 0.0
        gp = sum(prod[k] for k in keys)

        def comp_value(spec):
            if spec.get("zero"):
                return 0.0
            if "secondary" in spec:
                return spec.get("sign", 1) * ctrl[spec["secondary"]].get(centre, 0.0)
            if "rows_range" in spec:
                a, z = spec["rows_range"]
                return sum(rows[r][centre] for r in range(a, z + 1) if r in rows)
            return sum(rows[r][centre] for r in spec["rows"])

        if g["type"] == "own_centre":
            for k in keys:
                d = {"rm_cost": rm_cost[k]}
                for comp, spec in g["components"].items():
                    d[comp] = comp_value(spec)
                d["recoveries"] = 0.0
                res[k] = d
        elif g["type"] == "shared_centre_split_by_production":
            for k in keys:
                share = prod[k] / gp if gp else 0.0
                d = {"rm_cost": rm_cost[k]}
                for comp, spec in g["components"].items():
                    d[comp] = comp_value(spec) * share
                d["recoveries"] = 0.0
                res[k] = d
            if "factory_oh" in g:
                fo = g["factory_oh"]
                pool = fo.get("sign", 1) * ctrl[fo["secondary"]].get(centre, 0.0)
                parts = fo["basis"].split(" + ")
                base_total = sum(sum(res[k][c] for c in parts) for k in keys)
                for k in keys:
                    bsum = sum(res[k][c] for c in parts)
                    res[k]["factory_oh"] = pool * bsum / base_total if base_total else 0.0
        else:
            raise ValueError(g["type"])

    for k, d in res.items():
        d["cost_of_production"] = sum(d[c] for c in COMPS)
        d["production_qty"] = prod[k]
        d["cop_per_mt"] = d["cost_of_production"] / prod[k] if prod[k] else None

    oh = pc["overheads"]
    admin_total = -fin[oh["admin"]["centre"]]
    sd_total = -fin[oh["selling"]["centre"]]
    fin_total = -fin[oh["finance"]["centre"]]
    net_sales = {k: pc["net_sales_sign"] * sum(C(c) * s for c, s in cells) for k, cells in pc["net_sales"].items()}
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
    totals = {c: sum(d[c] for d in res.values()) for c in COMPS + ["cost_of_production", "opening_value", "closing_value", "cogs",
                                                                   "admin", "selling", "finance", "cost_of_sales", "net_sales", "margin"]}
    for f in ("production_qty", "opening_qty", "closing_qty", "sold_qty"):
        totals[f] = sum(d[f] for d in res.values())
    pool_out = {f"{g}_rm_net": v for g, v in pools.items()}
    pool_out.update({"admin_total": admin_total, "sd_total": sd_total, "finance_total": fin_total})
    return {"products": res, "totals": totals, "pools": pool_out}


# ---------------------------------------------------------------- reconciliation
def reconcile(b, ctrl, prod, m):
    C = lambda c: b.n("workings", b.sheet("control"), c)
    Q = lambda c: b.n("workings", b.sheet("qty"), c)
    rc = m["reconciliation"]
    P = prod["products"]
    cost_profit = prod["totals"]["margin"]
    incomes_not_in_cost = -sum(C(c) for c in rc["incomes_not_in_cost"])
    expenses_not_in_cost = -sum(C(c) for c in rc["expenses_not_in_cost"])
    sv = m["qty_inputs"]["rm_stock_value"]
    stock_costing = sum(P[k]["closing_value"] - P[k]["opening_value"] for k in P) + Q(sv["opening_rm"]) * 0 \
        + (Q(sv["closing_rm"]) - Q(sv["opening_rm"])) + (Q(sv["closing_other"]) - Q(sv["opening_other"]))
    stock_finance = -C(rc["stock_finance"])
    stock_diff = stock_finance - stock_costing
    financial_profit_rebuilt = cost_profit + incomes_not_in_cost + expenses_not_in_cost + stock_diff
    financial_profit_books = C(rc["financial_profit_books"])
    return {"cost_profit": cost_profit, "incomes_not_in_cost": incomes_not_in_cost,
            "expenses_not_in_cost": expenses_not_in_cost, "stock_increase_costing": stock_costing,
            "stock_increase_finance": stock_finance, "stock_valuation_difference": stock_diff,
            "financial_profit_rebuilt": financial_profit_rebuilt, "financial_profit_books": financial_profit_books,
            "difference": financial_profit_rebuilt - financial_profit_books,
            "items": {k: -C(c) for k, c in rc["items"].items()}}


# ---------------------------------------------------------------- comparison with company sheets
def compare_products(b, prod, m):
    ks = b.sheet("costing")
    K = lambda c: b.n("workings", ks, c)
    cmp_ = m["comparison"]
    tol = cmp_["tolerance_rs"]
    out = []
    for key, name, row, plant in products(m):
        d = prod["products"][key]
        cost_row = next(p["cost_row"] for p in m["products"] if p["key"] == key)
        for field, col in cmp_["cost_rows"].items():
            comp = K(f"{col}{cost_row}")
            mine = d.get(field)
            if mine is None:
                continue
            out.append({"product": name, "field": field, "cell": f"{ks}!{col}{cost_row}", "company": comp,
                        "rebuilt": mine, "diff": mine - comp, "match": abs(mine - comp) <= tol})
        for field, col in cmp_["movement_rows"].items():
            comp = K(f"{col}{row}")
            mine = d.get(field)
            out.append({"product": name, "field": field, "cell": f"{ks}!{col}{row}", "company": comp,
                        "rebuilt": mine, "diff": mine - comp, "match": abs(mine - comp) <= tol})
    return out
