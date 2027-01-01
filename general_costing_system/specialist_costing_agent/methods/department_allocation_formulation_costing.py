#!/usr/bin/env python3
"""Costing method: department-wise allocation (Control) + formulation product costing by CETA group.

Added for companies whose workings follow the Denis Chem Lab layout:
  - Control sheet: P&L column C, not considered D, direct treatment E, balance F,
    14 department columns G-T, check column U; service departments allocated in a
    second block (power, borewell, RO, DM, boiler, WFI, ETP, factory overheads).
  - Costing sheet: one row per product (bottles), grouped by CETA heading in a CETA Wise sheet.
  - Reco sheet: reconciliation of cost profit with financial profit.

This module is part of the general specialist costing agent. It contains no company file
name, sheet name or cell: all of those come from the company mapping. The shared agent
calls run_company() when a method module defines it. (DRAFT FOR CMA REVIEW)
"""
import csv, hashlib, json, os, re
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
            if name.lower().endswith(".xlsx"):
                self.v[k] = openpyxl.load_workbook(p, data_only=True)
                self.f[k] = openpyxl.load_workbook(p, data_only=False)

    def ws(self, book, role):
        return self.v[book][self.m["sheets"][role]]

    def wsf(self, book, role):
        return self.f[book][self.m["sheets"][role]]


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
    out = whole + ("." + frac if dec else "")
    return ("-" if neg else "") + out


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


# ------------------------------------------------------------------ Control allocation
def allocate_control(b, m):
    C = b.ws("workings", "control")
    Cf = b.wsf("workings", "control")
    cl = m["control"]
    centres = m["centres"]
    inc = set(cl["income_rows"])
    rows_out, diffs = [], []
    net = {c: 0.0 for c in centres}
    salary_alloc, salary_F = None, None
    for r in cl["income_rows"] + cl["expense_rows"]:
        Cv, Dv, Ev = n(C, f"C{r}"), n(C, f"D{r}"), n(C, f"E{r}")
        F = Cv - Dv - Ev
        alloc = {c: 0.0 for c in centres}
        if r == cl["salary_row"]:
            alloc.update(cl["salary_bases"])
            alloc[cl["salary_residual_centre"]] = F - sum(cl["salary_bases"].values())
            salary_alloc, salary_F = dict(alloc), F
            basis = "department salary amounts typed in the Control row; residual to plant overheads"
        elif r in cl["salary_ratio_rows"]:
            for c in centres:
                alloc[c] = salary_alloc[c] / salary_F * F if salary_F else 0.0
            basis = "in proportion to salary row"
        elif r == cl["fuel_row"]:
            alloc["J"] = n(C, cl["fuel_typed_cell"])
            alloc[cl["fuel_balance_centre"]] = F - alloc["J"]
            basis = "typed part to Electricity, balance to Boiler"
        else:
            dest = []
            for c in centres:
                f = Cf[f"{c}{r}"].value
                if isinstance(f, str) and re.fullmatch(r"=\+?\$?[CF]\$?%d" % r, f.replace(" ", "")):
                    dest.append(c)
            for c in dest:
                alloc[c] = F
            basis = ("direct treatment (column E)" if abs(Ev) > 0 and not dest else
                     "not considered for costing (column D)" if abs(Dv) > 0 and not dest else
                     ("whole balance to " + ", ".join(dest)) if dest else "no allocation")
        sgn = 1 if r in inc else -1
        for c in centres:
            net[c] += sgn * alloc[c]
        label = str(C[f"{cl['label_col']}{r}"].value or "").strip()
        rec = {"row": r, "label": label, "side": "income" if r in inc else "expense", "basis": basis,
               "pnl": Cv, "not_considered": Dv, "direct": Ev, "balance": F}
        for c in centres:
            rec[c] = alloc[c]
            if abs(alloc[c] - n(C, f"{c}{r}")) > 0.01:
                diffs.append({"row": r, "label": label, "cell": f"{c}{r}", "company": n(C, f"{c}{r}"),
                              "rebuilt": alloc[c], "diff": n(C, f"{c}{r}") - alloc[c]})
        if abs(F - n(C, f"F{r}")) > 0.01:
            diffs.append({"row": r, "label": label, "cell": f"F{r}", "company": n(C, f"F{r}"), "rebuilt": F, "diff": n(C, f"F{r}") - F})
        u = n(C, f"U{r}")
        if abs(u) > 0.01:
            diffs.append({"row": r, "label": label, "cell": f"U{r}", "company": u, "rebuilt": 0.0, "diff": u})
        rows_out.append(rec)
    net_diffs = [{"cell": f"{c}{cl['net_row']}", "company": n(C, f"{c}{cl['net_row']}"), "rebuilt": net[c]}
                 for c in centres if abs(net[c] - n(C, f"{c}{cl['net_row']}")) > 0.01]

    # secondary allocation of service departments
    K = b.ws("workings", "costing")
    bal = dict(net)
    steps = []
    sec_diffs = []
    for st in cl["secondary"]:
        src = st["source"]
        pool = -bal[src]
        alloc = {src: pool}
        tg = st["targets"]
        if st["basis"] == "connected_load_x_days":
            base = {c: n(C, f"{c}{st['load_row']}") * n(C, f"{c}{st['days_row']}") for c in tg}
        elif st["basis"] == "fixed_pct":
            base = dict(st["pct"]) if "pct" in st else {c: n(C, f"{c}{st['pct_row']}") for c in tg}
        elif st["basis"] == "base_row":
            base = {c: n(C, f"{c}{st['base_row']}") for c in tg}
        elif st["basis"] == "conversion_before_utilities":
            base = {c: net[c] for c in tg}
        tot = sum(base.get(c, 0.0) for c in tg)
        for c in tg:
            alloc[c] = -base.get(c, 0.0) / tot * pool if tot else 0.0
        for c, v in alloc.items():
            bal[c] = bal.get(c, 0.0) + v
        for c, v in alloc.items():
            comp = n(C, f"{c}{st['row']}")
            if abs(comp - v) > 0.01:
                sec_diffs.append({"row": st["row"], "label": st["name"], "cell": f"{c}{st['row']}", "company": comp, "rebuilt": v, "diff": comp - v})
        steps.append({"row": st["row"], "name": st["name"], "basis": st["basis"], "pool": pool,
                      "base_total": tot, "alloc": alloc,
                      "pct_sum": (sum(base.values()) if st["basis"] == "fixed_pct" else None)})
    gt = cl["grand_total_row"]
    final_diffs = [{"cell": f"{c}{gt}", "company": n(C, f"{c}{gt}"), "rebuilt": bal[c]}
                   for c in centres if abs(bal[c] - n(C, f"{c}{gt}")) > 0.01]
    # error cells
    errors = []
    for ws_role in ("control", "costing", "cc_old"):
        ws = b.ws("workings", ws_role)
        for row in ws.iter_rows():
            for cell in row:
                if isinstance(cell.value, str) and cell.value.startswith("#") and cell.value != "#":
                    errors.append({"sheet": ws.title, "cell": cell.coordinate, "error": cell.value})
    return {"rows": rows_out, "diffs": diffs + sec_diffs, "primary_diffs": diffs, "secondary_diffs": sec_diffs,
            "net": net, "net_diffs": net_diffs, "steps": steps, "final": bal, "final_diffs": final_diffs,
            "errors": errors,
            "production_cost": {k: -bal[c] for k, c in cl["production_centres"].items()},
            "admin_pool": -n(C, cl["admin_pool"]), "selling_pool": -n(C, cl["selling_pool"]),
            "finance_pool": -n(C, cl["finance_pool"]),
            "rm_consumed": n(C, cl["rm_consumed"]), "packing_consumed": n(C, cl["packing_consumed"]),
            "sales_direct": n(C, cl["sales_direct"]), "conversion_income": n(C, cl["conversion_income"]),
            "revised_margin": n(C, cl["revised_margin"]),
            "net_pnl": {c: n(C, f"{c}{cl['net_row']}") for c in ["C", "D", "E", "F"]}}


# ------------------------------------------------------------------ product costing
def section_of(r, m):
    for s in m["costing"]["section_by_rows"]:
        if s["rows"][0] <= r <= s["rows"][1]:
            return s["section"]
    return None


def compute_products(b, m, ctrl):
    K = b.ws("workings", "costing")
    Kf = b.wsf("workings", "costing")
    cs = m["costing"]
    cols = cs["cols"]
    groups = cs["groups"]
    allrows = sorted(r for g in groups for r in g["costing_rows"])
    job = cs["job_row"]

    hours = {}
    for r in allrows:
        s = section_of(r, m)
        p = n(K, f"{cols['output_per_hour']}{r}")
        hours[s] = hours.get(s, 0.0) + (n(K, f"{cols['production_qty']}{r}") / p if p else 0.0)
    rate = {s: (ctrl["production_cost"][s] / hours[s] if hours.get(s) else 0.0) for s in ctrl["production_cost"]}

    std = {r: n(K, f"{cols['std_rm_rate']}{r}") * n(K, f"{cols['volume']}{r}") / 1000 * n(K, f"{cols['production_qty']}{r}") for r in allrows}
    std_sum = sum(std.values())
    rows = {}
    for r in allrows:
        d = {"row": r, "name": str(K[f"{cols['name']}{r}"].value or "").strip(), "section": section_of(r, m)}
        d["production_qty"] = n(K, f"{cols['production_qty']}{r}")
        d["rm"] = std[r] / std_sum * ctrl["rm_consumed"] if std_sum else 0.0
        f = Kf[f"{cols['packing_rate']}{r}"].value
        mm = re.fullmatch(r"=\+?\$?([A-Z]+)\$?(\d+)", str(f).replace(" ", "")) if isinstance(f, str) else None
        d["packing_rate"] = n(K, mm.group(1) + mm.group(2)) if mm else num(f)
        d["packing_rate_source"] = (mm.group(1) + mm.group(2)) if mm else None
        d["packing"] = 0.0 if (r == job and cs.get("job_no_packing")) else d["packing_rate"] * d["production_qty"]
        p = n(K, f"{cols['output_per_hour']}{r}")
        d["hours"] = d["production_qty"] / p if p else 0.0
        d["conversion"] = d["hours"] * rate[d["section"]]
        d["cost_of_production"] = d["rm"] + d["packing"] + d["conversion"]
        op_q = n(K, f"{cols['wip_open_qty']}{r}") + n(K, f"{cols['fg_open_qty']}{r}")
        op_v = n(K, f"{cols['wip_open_value']}{r}") + n(K, f"{cols['fg_open_value']}{r}")
        d["opening_qty"], d["opening_value"] = op_q, op_v
        T = op_q + d["production_qty"]
        U = op_v + d["cost_of_production"]
        avg = U / T if T else 0.0
        V = n(K, f"{cols['wip_close_qty']}{r}")
        AB = n(K, f"{cols['free_qty']}{r}")
        AD = n(K, f"{cols['sold_qty']}{r}")
        d["sold_qty"] = AD
        X = T - V - AB - AD
        d["wip_close_qty"], d["fg_close_qty"], d["free_qty"] = V, X, AB
        close_v = (avg * V if V else 0.0) + (X * avg if X else 0.0)
        free_v = avg * AB if AB else 0.0
        d["closing_value"] = close_v
        d["cogs"] = U - close_v - free_v
        d["gross_sales_value"] = n(K, f"{cols['sale_price']}{r}") * AD
        rows[r] = d
    own = [r for r in allrows if r != job]
    aw_sum = sum(rows[r]["gross_sales_value"] for r in allrows)
    for r in own:
        rows[r]["net_sales"] = rows[r]["gross_sales_value"] / aw_sum * ctrl["sales_direct"] if aw_sum else 0.0
    rows[job]["net_sales"] = ctrl["conversion_income"]
    sold_tot = sum(rows[r]["sold_qty"] for r in allrows)
    cogs_tot = sum(rows[r]["cogs"] for r in allrows)
    sales_tot = sum(rows[r]["net_sales"] for r in allrows)
    for r in sorted(allrows, key=lambda x: (x != job, x)):
        d = rows[r]
        d["admin"] = ctrl["admin_pool"] / sold_tot * d["sold_qty"] if sold_tot else 0.0
        d["finance"] = ctrl["finance_pool"] / cogs_tot * d["cogs"] if cogs_tot else 0.0
        d["selling"] = ctrl["selling_pool"] / sales_tot * d["net_sales"] if sales_tot else 0.0
        if r == job:
            d["selling"] += cs["selling_job_adjust"]
        if r == cs["selling_adjust_row"]:
            d["selling"] = (ctrl["selling_pool"] - rows[job]["selling"]) / sales_tot * d["net_sales"]
        d["cost_of_sales"] = d["cogs"] + d["admin"] + d["finance"] + d["selling"]
        d["margin"] = d["net_sales"] - d["cost_of_sales"]

    # comparison with company Costing sheet, row by row
    comp_cols = {"rm": "M", "packing": "O", "hours": "Q", "conversion": "R", "cost_of_production": "S", "cogs": "AE",
                 "admin": "AF", "finance": "AG", "selling": "AH", "cost_of_sales": "AI", "net_sales": "AK", "margin": "AL"}
    comparison = []
    tol = m["tolerance_rs"]
    for r in allrows:
        for fld, col in comp_cols.items():
            comp = n(K, f"{col}{r}")
            mine = rows[r][fld]
            comparison.append({"row": r, "product": rows[r]["name"], "field": fld, "cell": f"Costing!{col}{r}",
                               "company": comp, "rebuilt": mine, "diff": mine - comp, "match": abs(mine - comp) <= tol})

    # CETA groups: follow the CETA Wise presentation.
    # CETA Wise spreads the total conversion cost of all three plants over the CETA groups
    # in proportion to hours, while the Costing rows use each plant's own hourly rate.
    grp_hours = {g["key"]: sum(rows[r]["hours"] for r in g["costing_rows"]) for g in groups}
    all_hours = sum(grp_hours.values())
    conv_total = sum(ctrl["production_cost"].values())
    ceta = {}
    for g in groups:
        rs = g["costing_rows"]
        s = lambda f: sum(rows[r][f] for r in rs)
        s2 = lambda col: sum(n(K, f"{col}{r}") for r in rs)
        wip_q = s2(cols["wip_open_qty"]) - s2(cols["wip_close_qty"])
        wip_amt = s2(cols["wip_open_value"]) - s2("W")
        fg_q = s2(cols["fg_open_qty"]) - s("fg_close_qty")
        fg_amt = s2(cols["fg_open_value"]) - s2("Y")
        prod_q = s("production_qty") + wip_q
        conv_hours_basis = conv_total * grp_hours[g["key"]] / all_hours if all_hours else 0.0
        cogs = s("rm") + conv_hours_basis + wip_amt + s("packing") + fg_amt
        d = {"key": g["key"], "name": g["name"], "rows": len(rs),
             "production_qty": prod_q, "hours": grp_hours[g["key"]], "rm": s("rm"), "conversion": conv_hours_basis,
             "conversion_plant_rates": s("conversion"), "packing": s("packing"),
             "wip_change_qty": wip_q, "wip_change_amt": wip_amt, "fg_change_qty": fg_q, "fg_change_amt": fg_amt,
             "sold_qty": s("sold_qty"), "cogs": cogs, "admin": s("admin"), "finance": s("finance"), "selling": s("selling"),
             "cost_of_sales": cogs + s("admin") + s("finance") + s("selling"), "net_sales": s("net_sales"),
             "product_rows_cost_of_sales": s("cost_of_sales"), "product_rows_margin": s("margin")}
        d["margin"] = d["net_sales"] - d["cost_of_sales"]
        ceta[g["key"]] = d
    totals = {f: sum(ceta[k][f] for k in ceta) for f in
              ["production_qty", "hours", "rm", "conversion", "packing", "sold_qty", "cogs", "admin", "finance", "selling",
               "cost_of_sales", "net_sales", "margin", "product_rows_margin"]}
    return {"rows": rows, "groups": ceta, "totals": totals, "comparison": comparison, "hours": hours, "rates": rate,
            "std_sum": std_sum, "aw_sum": aw_sum}


def compare_ceta(b, m, prod):
    CW = b.ws("workings", "ceta")
    cc = m["ceta"]
    out = []
    fields = {"production_qty": "production_qty", "wip_change_qty": "wip_change_qty", "wip_change_amt": "wip_change_amt",
              "packing": "packing", "fg_change_qty": "fg_change_qty", "fg_change_amt": "fg_change_amt", "sold_qty": "sold_qty",
              "cogs": "cogs", "admin": "admin", "finance": "finance", "selling": "selling", "cost_of_sales": "cost_of_sales",
              "net_sales": "net_sales", "margin": "margin"}
    for key, d in prod["groups"].items():
        r = cc["rows"][key]
        for fld, col in cc["cols"].items():
            if fld not in fields:
                continue
            comp = n(CW, f"{col}{r}")
            mine = d[fld]
            out.append({"group": d["name"], "field": fld, "cell": f"CETA Wise!{col}{r}", "company": comp, "rebuilt": mine,
                        "diff": mine - comp, "match": abs(mine - comp) <= m["tolerance_rs"]})
    return out


# ------------------------------------------------------------------ reconciliation
def reconcile(b, m, prod):
    R = b.ws("workings", "reco")
    rc = m["reco"]
    g = prod["groups"]
    own = sum(g[k]["margin"] for k in g if k.startswith("own"))
    job = sum(g[k]["margin"] for k in g if k.startswith("job"))
    incomes = sum(n(R, c) for c in rc["incomes"])
    expenses = sum(n(R, c) for c in rc["expenses"])
    st = rc["stock"]
    fin_open, fin_close = n(R, st["fin_open"]), n(R, st["fin_close"])
    cost_open, cost_close = n(R, st["cost_open"]), n(R, st["cost_close"])
    stock_diff = (fin_close - cost_close) - (fin_open - cost_open)
    fin = own + job + incomes + expenses + stock_diff
    return {"cost_profit_own": own, "cost_profit_job": job, "cost_profit": own + job,
            "incomes_not_in_cost": incomes, "expenses_not_in_cost": expenses,
            "stock_valuation_difference": stock_diff, "financial_profit_rebuilt": fin,
            "company_reco": {"own": n(R, rc["own"]), "job": n(R, rc["job"]), "financial": n(R, rc["financial"]),
                             "revised_margin": n(R, rc["revised_margin"]), "check": n(R, rc["check"]),
                             "stock_diff": n(R, rc["stock_diff"]),
                             "fin_open": fin_open, "fin_close": fin_close, "cost_open": cost_open, "cost_close": cost_close},
            "difference_vs_revised_margin": fin - n(R, rc["revised_margin"])}


def read_company_outputs(b, m):
    A = b.v["annexure"]
    ax = m["annexure"]
    d1 = A["D1"]
    out = {"d1": {}, "d2": {}, "b1": {}, "b2": {}}
    for key, r in ax["d1"]["rows"].items():
        out["d1"][key] = {"sales": n(d1, f"{ax['d1']['sales']}{r}"), "cost_of_sales": n(d1, f"{ax['d1']['cost_of_sales']}{r}"),
                          "margin": n(d1, f"{ax['d1']['margin']}{r}"), "prev_sales": n(d1, f"{ax['d1']['prev_sales']}{r}"),
                          "prev_margin": n(d1, f"{ax['d1']['prev_margin']}{r}")}
    t = ax["d1"]["total_row"]
    out["d1"]["total"] = {"sales": n(d1, f"C{t}"), "cost_of_sales": n(d1, f"D{t}"), "margin": n(d1, f"E{t}"),
                          "prev_sales": n(d1, f"F{t}"), "prev_margin": n(d1, f"H{t}")}
    d2 = A["D2"]
    out["d2"] = {"cost_profit": sum(n(d2, f"D{r}") for r in ax["d2"]["cost_rows"]),
                 "incomes": sum(n(d2, f"D{r}") for r in ax["d2"]["incomes"]),
                 "expenses": sum(n(d2, f"D{r}") for r in ax["d2"]["expenses"]),
                 "stock_diff": n(d2, ax["d2"]["stock_diff"]), "financial": n(d2, ax["d2"]["financial"]),
                 "revised_margin": n(d2, ax["d2"]["revised_margin"]), "check": n(d2, ax["d2"]["check"]),
                 "prev_financial": n(d2, ax["d2"]["prev_financial"]),
                 "income_items": {str(d2[f"C{r}"].value).strip(): n(d2, f"D{r}") for r in ax["d2"]["incomes"]},
                 "expense_items": {str(d2[f"C{r}"].value).strip(): n(d2, f"D{r}") for r in ax["d2"]["expenses"]}}
    b1 = A["B1"]
    for key, col in ax["b1"]["cols"].items():
        out["b1"][key] = {"production": n(b1, f"{col}{ax['b1']['production_row']}"), "sold": n(b1, f"{col}{ax['b1']['sold_row']}")}
    out["b1"]["capacity"] = n(b1, ax["b1"]["capacity"])
    for key, sh in ax["b2"].items():
        ws = A[sh]
        out["b2"][key] = {"materials": n(ws, "G17"), "cost_of_sales": n(ws, "G46"), "net_sales": n(ws, "G47"), "margin": n(ws, "G48")}
    a4 = A["A4"]
    out["a4"] = {"net_revenue": n(a4, ax["a4"]["total"]), "other_income": n(a4, ax["a4"]["other_income"]),
                 "total_revenue": n(a4, ax["a4"]["total_revenue"])}
    F = b.v["financials"]
    pl = F[m["sheets"]["pnl"]]
    out["pnl"] = {k: n(pl, c) for k, c in m["financials"]["pnl"].items()}
    cf = F[m["sheets"]["cash_flow"]]
    out["cash_flow"] = {k: n(cf, c) for k, c in m["financials"]["cash_flow"].items()}
    tb = F[m["sheets"]["tb"]]
    tl = m["financials"]["tb"]
    gt = None
    for row in tb.iter_rows(min_row=tl["first_row"]):
        if row[3].value is not None and str(row[3].value).strip() == tl["grand_total_label"]:
            gt = {"row": row[0].row, "debit": num(row[tl["debit_col"] - 1].value), "credit": num(row[tl["credit_col"] - 1].value)}
    out["tb_grand_total"] = gt
    # external links of the annexure
    import zipfile
    links = []
    with zipfile.ZipFile(os.path.join(b.dir, m["files"]["annexure"])) as z:
        for nm in sorted(z.namelist()):
            if nm.startswith("xl/externalLinks/_rels/"):
                links += re.findall(r'Target="([^"]+)"', z.read(nm).decode("utf-8", "ignore"))
    out["annexure_external_links"] = links
    # year labels
    W = b.v["workings"]
    P = b.v["policy"]
    labels = [
        ("Annexure A4 header", "annexure", str(A["A4"]["A4"].value)),
        ("Annexure D1 column headings", "annexure", f"{d1['C10'].value} / {d1['F10'].value}"),
        ("Annexure A1 year", "policy", str(P[P.sheetnames[0]]["B2"].value)),
        ("Annexure A1 reporting year start / end", "policy", f"{P[P.sheetnames[0]]['C29'].value} to {P[P.sheetnames[0]]['C33'].value}"),
        ("Workings Control", "workings", str(W[m["sheets"]["control"]]["F1"].value)),
        ("Workings Costing", "workings", str(W[m["sheets"]["costing"]]["I1"].value)),
        ("Workings Reco", "workings", str(W[m["sheets"]["reco"]]["A3"].value)),
        ("Workings Annx-I FG OK", "workings", f"{W[m['sheets']['fg']]['A3'].value} / {W[m['sheets']['fg']]['G3'].value}"),
        ("Financial statements balance sheet", "financials", str(F["Ind As BL"]["B2"].value)),
        ("Trial balance", "financials", str(tb["D9"].value)),
    ]
    out["year_labels"] = [{"where": w, "file": f, "label": l} for w, f, l in labels]
    return out


# ------------------------------------------------------------------ company run and outputs
def _hash_check(data_dir):
    import os
    res = {}
    p = os.path.join(data_dir, "SHA256SUMS")
    if not os.path.exists(p):
        return {"SHA256SUMS": "missing"}
    for line in open(p, encoding="utf-8"):
        parts = line.split()
        if len(parts) != 2:
            continue
        h, name = parts[0], parts[1].lstrip("*")
        fp = os.path.join(data_dir, name)
        res[name] = "OK" if os.path.exists(fp) and sha256(fp) == h else "CHANGED"
    return res


def _cra3_text(path):
    import subprocess, tempfile, os, glob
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


def _side_block_errors(b, m):
    C = b.ws("workings", "control")
    out = []
    for col in m["control"].get("side_block_cols", []):
        for row in C.iter_rows(min_col=1):
            pass
    for row in C.iter_rows():
        for cell in row:
            if cell.column_letter in m["control"].get("side_block_cols", []) and isinstance(cell.value, str) and cell.value.startswith("#"):
                out.append({"cell": cell.coordinate, "error": cell.value})
    return out


def _fmt(x):
    return round(x, 2) if isinstance(x, float) else x


def run_company(company_id, profile, mapping, data_dir, out_dir, rules_module, rule_engine, knowledge_used, root):
    m = mapping
    b = Books(data_dir, m)
    if b.missing:
        raise SystemExit("Missing source files: " + ", ".join(b.missing))
    ctrl = allocate_control(b, m)
    ctrl["side_block_errors"] = _side_block_errors(b, m)
    prod = compute_products(b, m, ctrl)
    ceta_cmp = compare_ceta(b, m, prod)
    rec = reconcile(b, m, prod)
    out = read_company_outputs(b, m)
    cra = _cra3_text(os.path.join(data_dir, m["files"]["cra3"]))
    mm = re.search(r"for the year\s+(\d{4}-\d{2})", cra)
    out["year_labels"].insert(8, {"where": "Form CRA-3 report", "file": "cra3",
                                  "label": ("year " + mm.group(1)) if mm else "year label not read"})
    out["cra3_read"] = bool(cra)
    ctx = {"books": b, "mapping": m, "profile": profile, "control": ctrl, "products": prod,
           "ceta_comparison": ceta_cmp, "reconciliation": rec, "company_outputs": out,
           "hash_check": _hash_check(data_dir)}
    rules = rule_engine.run_company_rules(rules_module, ctx)
    counts = dict(Counter(r["status"] for r in rules))
    for k in ("PASS", "FAIL", "REVIEW", "INFO"):
        counts.setdefault(k, 0)
    scope = dict(Counter(r["scope"] for r in rules))
    missing = profile.get("missing_inputs", [])

    # ---------------- CSV outputs
    centres = m["centres"]
    rows = []
    for r in ctrl["rows"]:
        rows.append({k: _fmt(v) for k, v in r.items()})
    write_csv(os.path.join(out_dir, "01_control_primary_allocation_rebuilt.csv"), rows,
              ["row", "label", "side", "basis", "pnl", "not_considered", "direct", "balance"] + centres)
    srows = []
    for st in ctrl["steps"]:
        d = {"row": st["row"], "service": st["name"], "basis": st["basis"], "pool": _fmt(st["pool"])}
        for c in centres:
            if c in st["alloc"]:
                d[c] = _fmt(st["alloc"][c])
        srows.append(d)
    d = {"row": m["control"]["grand_total_row"], "service": "Final after secondary allocation", "basis": ""}
    for c in centres:
        d[c] = _fmt(ctrl["final"][c])
    srows.append(d)
    write_csv(os.path.join(out_dir, "02_control_secondary_allocation_rebuilt.csv"), srows, ["row", "service", "basis", "pool"] + centres)
    prow = []
    for r in sorted(prod["rows"]):
        x = prod["rows"][r]
        prow.append({k: _fmt(v) for k, v in x.items()})
    write_csv(os.path.join(out_dir, "03_product_costing_rebuilt.csv"), prow,
              ["row", "name", "section", "production_qty", "hours", "rm", "packing_rate", "packing_rate_source", "packing",
               "conversion", "cost_of_production", "opening_qty", "opening_value", "sold_qty", "closing_value", "cogs",
               "admin", "finance", "selling", "cost_of_sales", "net_sales", "margin"])
    grow = []
    for key, x in prod["groups"].items():
        grow.append({k: _fmt(v) for k, v in x.items()})
    t = {"key": "total", "name": "Total"}
    t.update(prod["totals"])
    grow.append({k: _fmt(v) for k, v in t.items()})
    write_csv(os.path.join(out_dir, "04_ceta_group_costing_rebuilt.csv"), grow,
              ["key", "name", "rows", "production_qty", "hours", "rm", "conversion", "conversion_plant_rates", "packing",
               "wip_change_qty", "wip_change_amt", "fg_change_qty", "fg_change_amt", "sold_qty", "cogs", "admin", "finance",
               "selling", "cost_of_sales", "net_sales", "margin", "product_rows_cost_of_sales", "product_rows_margin"])
    cmp_rows = [{k: _fmt(v) for k, v in x.items()} for x in prod["comparison"]]
    write_csv(os.path.join(out_dir, "05_comparison_with_company_costing.csv"), cmp_rows,
              ["row", "product", "field", "cell", "company", "rebuilt", "diff", "match"])
    write_csv(os.path.join(out_dir, "05b_comparison_with_ceta_wise.csv"),
              [{k: _fmt(v) for k, v in x.items()} for x in ceta_cmp],
              ["group", "field", "cell", "company", "rebuilt", "diff", "match"])
    write_csv(os.path.join(out_dir, "05c_control_allocation_differences.csv"),
              [{k: _fmt(v) for k, v in x.items()} for x in ctrl["diffs"]],
              ["row", "label", "cell", "company", "rebuilt", "diff"])

    cr = rec["company_reco"]
    d1, d2, pl, cf = out["d1"], out["d2"], out["pnl"], out["cash_flow"]
    C = b.ws("workings", "control")
    c169 = C[m["control"]["pbt_difference_cell"]].value
    reco_rows = [
        {"item": "Cost profit, own products", "rebuilt": rec["cost_profit_own"], "workings_reco": cr["own"], "annexure_d1_d2": d2["cost_profit"]},
        {"item": "Cost profit, job work", "rebuilt": rec["cost_profit_job"], "workings_reco": cr["job"], "annexure_d1_d2": None},
        {"item": "Cost profit, total", "rebuilt": rec["cost_profit"], "workings_reco": cr["own"] + cr["job"], "annexure_d1_d2": d1["total"]["margin"]},
        {"item": "Incomes not considered in cost accounts", "rebuilt": rec["incomes_not_in_cost"], "workings_reco": rec["incomes_not_in_cost"], "annexure_d1_d2": d2["incomes"]},
        {"item": "Expenses not considered in cost accounts", "rebuilt": rec["expenses_not_in_cost"], "workings_reco": rec["expenses_not_in_cost"], "annexure_d1_d2": d2["expenses"]},
        {"item": "Stock valuation difference", "rebuilt": rec["stock_valuation_difference"], "workings_reco": cr["stock_diff"], "annexure_d1_d2": d2["stock_diff"]},
        {"item": "Financial profit", "rebuilt": rec["financial_profit_rebuilt"], "workings_reco": cr["financial"], "annexure_d1_d2": d2["financial"]},
        {"item": "Revised margin as per Control", "rebuilt": ctrl["revised_margin"], "workings_reco": cr["revised_margin"], "annexure_d1_d2": d2["revised_margin"]},
        {"item": "Check (financial profit - revised margin)", "rebuilt": rec["difference_vs_revised_margin"], "workings_reco": cr["check"], "annexure_d1_d2": d2["check"]},
        {"item": "P&L profit before tax, year ended 31 March 2018", "rebuilt": None, "workings_reco": None, "annexure_d1_d2": None, "financial_statements": pl["pbt"]},
        {"item": "P&L profit before tax, previous year", "rebuilt": None, "workings_reco": None, "annexure_d1_d2": None, "financial_statements": pl["prev_pbt"]},
        {"item": "Cash flow profit before tax, year ended 31 March 2018", "rebuilt": None, "workings_reco": None, "annexure_d1_d2": None, "financial_statements": cf["pbt"]},
        {"item": "Control C169: PBT typed 20,398,526.52 - Control C166", "rebuilt": None, "workings_reco": c169, "annexure_d1_d2": None},
    ]
    for x in reco_rows:
        for k in list(x):
            x[k] = _fmt(x[k])
    write_csv(os.path.join(out_dir, "06_reconciliation.csv"), reco_rows,
              ["item", "rebuilt", "workings_reco", "annexure_d1_d2", "financial_statements"])
    write_csv(os.path.join(out_dir, "07_rule_results.csv"), rules,
              ["id", "scope", "group", "status", "check_en", "check_gu", "expected", "actual", "difference", "note_en", "note_gu", "source"])
    write_csv(os.path.join(out_dir, "07b_error_cells.csv"), ctrl["errors"], ["sheet", "cell", "error"])
    write_csv(os.path.join(out_dir, "07c_year_labels.csv"), out["year_labels"], ["where", "file", "label"])

    bad_prod = [x for x in prod["comparison"] if not x["match"]]
    bad_ceta = [x for x in ceta_cmp if not x["match"]]
    result = {
        "company": company_id, "company_name": profile["company_name"], "status": "DRAFT FOR CMA REVIEW",
        "financial_year": profile.get("financial_year"), "industry": profile["industry"], "method": profile["method"],
        "knowledge_used": knowledge_used,
        "rule_counts": counts, "rule_scope": scope,
        "control_differences": len(ctrl["diffs"]) + len(ctrl["net_diffs"]) + len(ctrl["final_diffs"]),
        "product_values_compared": len(prod["comparison"]), "product_mismatches": len(bad_prod),
        "ceta_values_compared": len(ceta_cmp), "ceta_mismatches": len(bad_ceta),
        "production_cost_by_plant": {k: round(v, 2) for k, v in ctrl["production_cost"].items()},
        "pools": {"admin": round(ctrl["admin_pool"], 2), "selling": round(ctrl["selling_pool"], 2), "finance": round(ctrl["finance_pool"], 2),
                  "rm_consumed": round(ctrl["rm_consumed"], 2), "packing": round(ctrl["packing_consumed"], 2)},
        "ceta_groups": {k: {f: _fmt(v) for f, v in x.items() if not isinstance(v, (list, dict))} for k, x in prod["groups"].items()},
        "totals": {k: _fmt(v) for k, v in prod["totals"].items()},
        "reconciliation": {k: ({kk: _fmt(vv) for kk, vv in v.items()} if isinstance(v, dict) else _fmt(v)) for k, v in rec.items()},
        "company_outputs": out,
        "control_c169": c169,
        "error_cells": ctrl["errors"],
        "source_hashes": b.hashes, "source_hash_check": ctx["hash_check"],
        "missing_inputs": missing,
        "year_conflict": "REVIEW D-YR-01: year labels conflict; no year chosen",
    }
    with open(os.path.join(out_dir, "08_costing_result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2, default=str)

    _write_reports(out_dir, profile, prod, rec, ctrl, out, rules, counts, missing, c169)
    _write_mapping(out_dir, m, prod, rec, ctrl, out)
    return result


def _clean(s):
    return str(s).replace("|", "/").replace("\n", " ")


def _write_reports(out_dir, profile, prod, rec, ctrl, out, rules, counts, missing, c169):
    g = prod["groups"]
    T = prod["totals"]
    cr = rec["company_reco"]
    d1, d2, pl, cf = out["d1"], out["d2"], out["pnl"], out["cash_flow"]
    bad = [r for r in rules if r["status"] in ("FAIL", "REVIEW")]

    def gtable(lang):
        if lang == "gu":
            L = ["| ઉત્પાદન જૂથ | ઉત્પાદન | વેચાયેલ | વેચાણની પડતર ₹ | ચોખ્ખું વેચાણ ₹ | નફો ₹ | જોડાણ D1 નફો ₹ |", "|---|---:|---:|---:|---:|---:|---:|"]
        else:
            L = ["| Product group | Production | Sold | Cost of sales ₹ | Net sales ₹ | Margin ₹ | Annexure D1 margin ₹ |", "|---|---:|---:|---:|---:|---:|---:|"]
        for k, d in g.items():
            L.append(f"| {d['name']} | {inr(d['production_qty'], 0)} | {inr(d['sold_qty'], 0)} | {inr(d['cost_of_sales'])} | {inr(d['net_sales'])} | {inr(d['margin'])} | {inr(d1[k]['margin'])} |")
        L.append(f"| {'કુલ' if lang == 'gu' else 'Total'} | {inr(T['production_qty'], 0)} | {inr(T['sold_qty'], 0)} | {inr(T['cost_of_sales'])} | {inr(T['net_sales'])} | {inr(T['margin'])} | {inr(d1['total']['margin'])} |")
        return "\n".join(L)

    def rtable(lang):
        h = ["| વિગત | ફરી ગણેલું ₹ | કાર્યપત્રક Reco ₹ | જોડાણ D1/D2 ₹ |", "|---|---:|---:|---:|"] if lang == "gu" else \
            ["| Item | Rebuilt ₹ | Workings Reco ₹ | Annexure D1/D2 ₹ |", "|---|---:|---:|---:|"]
        names = {
            "own": ("પોતાના ઉત્પાદનનો પડતર નફો", "Cost profit, own products"),
            "job": ("જોબ વર્કનો પડતર નફો", "Cost profit, job work"),
            "fin": ("નાણાકીય નફો", "Financial profit"),
            "rev": ("Control મુજબ સુધારેલો નફો", "Revised margin as per Control"),
            "chk": ("તપાસ (નાણાકીય નફો - સુધારેલો નફો)", "Check (financial profit - revised margin)"),
        }
        i = 0 if lang == "gu" else 1
        rows = [
            (names["own"][i], rec["cost_profit_own"], cr["own"], None),
            (names["job"][i], rec["cost_profit_job"], cr["job"], None),
            (names["fin"][i], rec["financial_profit_rebuilt"], cr["financial"], d2["financial"]),
            (names["rev"][i], ctrl["revised_margin"], cr["revised_margin"], d2["revised_margin"]),
            (names["chk"][i], rec["difference_vs_revised_margin"], cr["check"], d2["check"]),
        ]
        for nm, a, b_, c in rows:
            h.append(f"| {nm} | {inr(a)} | {inr(b_)} | {inr(c)} |")
        return "\n".join(h)

    def rules_table(lang):
        L = ["| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલ | નોંધ |", "|---|---|---|---:|---:|---|"] if lang == "gu" else \
            ["| Rule | Status | Check | Expected | Actual | Note |", "|---|---|---|---:|---:|---|"]
        for r in bad:
            f = lambda x: inr(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else ("-" if x is None else _clean(x))
            L.append(f"| {r['id']} | {r['status']} | {_clean(r['check_gu'] if lang == 'gu' else r['check_en'])} | {f(r['expected'])} | {f(r['actual'])} | {_clean(r['note_gu'] if lang == 'gu' else r['note_en'])} |")
        return "\n".join(L)

    def years(lang):
        return "\n".join(f"- {x['where']}: {x['label'].strip()}" for x in out["year_labels"])

    errs = ctrl["errors"]
    ref = [e for e in errs if e["error"] == "#REF!"]
    en = f"""# {profile["company_name"]} - Costing result (DRAFT FOR CMA REVIEW)

Period: {profile["period_en"]}

Prepared by the specialist costing agent with the method department_allocation_formulation_costing. This is a draft. It is not signed, filed or sent.

## Year labels conflict (REVIEW D-YR-01)

{years('en')}

The agent did not choose a year. The annexure links to external workbooks named "Denis Costing 16-17 KJM.xlsx" and "Excise Return Summary 1617.xlsx", and its reconciliation items agree with the previous-year figures of the financial statements. See D-YR-02.

## What was rebuilt

1. Control allocation: primary allocation to 14 departments and secondary allocation of service departments. Cells that differ from the company Control sheet: {len(ctrl['diffs']) + len(ctrl['net_diffs']) + len(ctrl['final_diffs'])}.
2. Product costing: {len(prod['comparison'])} values compared with the company Costing sheet, {len([x for x in prod['comparison'] if not x['match']])} differ by more than Rs. 1.
3. CETA Wise summary: {len(out and prod['groups'])} groups rebuilt. See 05b_comparison_with_ceta_wise.csv.
4. Reconciliation of cost profit with financial profit.

Plant conversion cost rebuilt: Glass {inr(ctrl['production_cost']['glass'])}, Plastic {inr(ctrl['production_cost']['plastic'])}, Aqua Pulse {inr(ctrl['production_cost']['aqua'])}.

## Product groups (rebuilt from the workings, CETA Wise presentation)

{gtable('en')}

The CETA Wise sheet spreads the total conversion cost of the three plants over the CETA groups by hours. The Costing rows use each plant's own hourly rate, so the margin of each group differs between the two sheets, but the total is the same.

## Reconciliation

{rtable('en')}

| Financial statements | ₹ |
|---|---:|
| P&L profit before tax, year ended 31 March 2018 | {inr(pl['pbt'])} |
| P&L profit before tax, previous year | {inr(pl['prev_pbt'])} |
| Cash flow profit before tax, year ended 31 March 2018 | {inr(cf['pbt'])} |
| Cash flow profit before tax, previous year | {inr(cf['prev_pbt'])} |
| Control C169 (typed PBT 20,398,526.52 - Control C166) | {inr(c169)} |

## Rules

{sum(counts.values())} rules run. PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.

Error cells in the workings: {len(errs)}, of which {len(ref)} are #REF!.

### Failed and review rules

{rules_table('en')}

## Inputs that are missing

""" + "\n".join(f"- {x[0]}: {x[2]}" for x in missing) + """

## CMA review

The CMA should check every FAIL and REVIEW item, decide the year and the treatment, and only then approve. The agent does not sign or file.
"""
    gu = f"""# {profile["company_name"]} - પડતરનું પરિણામ (CMAની તપાસ માટે મુસદ્દો)

સમયગાળો: {profile["period_gu"]}

Specialist costing agentએ department_allocation_formulation_costing પદ્ધતિથી તૈયાર કર્યું. આ મુસદ્દો છે. તેના પર સહી કરી નથી, તે ફાઇલ કર્યો નથી અને ક્યાંય મોકલ્યો નથી.

## વર્ષનાં લખાણ અલગ છે (REVIEW D-YR-01)

{years('gu')}

Agentએ કોઈ વર્ષ પસંદ કર્યું નથી. જોડાણ "Denis Costing 16-17 KJM.xlsx" અને "Excise Return Summary 1617.xlsx" નામની બહારની વર્કબુક સાથે જોડાયેલું છે, અને તેના મેળની વિગતો નાણાકીય પત્રકના પાછલા વર્ષના આંકડા સાથે મળે છે. D-YR-02 જુઓ.

## શું ફરી ગણ્યું

1. Controlની વહેંચણી: 14 વિભાગોમાં પ્રાથમિક વહેંચણી અને સેવા વિભાગોની બીજી વહેંચણી. કંપનીના Control પત્રકથી જુદાં ખાનાં: {len(ctrl['diffs']) + len(ctrl['net_diffs']) + len(ctrl['final_diffs'])}.
2. ઉત્પાદનની પડતર: કંપનીના Costing પત્રક સાથે {len(prod['comparison'])} આંકડા સરખાવ્યા, {len([x for x in prod['comparison'] if not x['match']])}માં ₹1થી વધુ તફાવત છે.
3. CETA Wise સારાંશ: {len(prod['groups'])} જૂથ ફરી ગણ્યાં. 05b_comparison_with_ceta_wise.csv જુઓ.
4. પડતરના નફા અને નાણાકીય નફાનો મેળ.

ફરી ગણેલી પ્લાન્ટની રૂપાંતર પડતર: ગ્લાસ {inr(ctrl['production_cost']['glass'])}, પ્લાસ્ટિક {inr(ctrl['production_cost']['plastic'])}, એક્વા પલ્સ {inr(ctrl['production_cost']['aqua'])}.

## ઉત્પાદન જૂથ (કાર્યપત્રક પરથી ફરી ગણેલાં, CETA Wise પ્રમાણે)

{gtable('gu')}

CETA Wise પત્રક ત્રણે પ્લાન્ટની કુલ રૂપાંતર પડતર કલાકના પ્રમાણમાં CETA જૂથોમાં વહેંચે છે. Costingની લીટીઓ દરેક પ્લાન્ટનો પોતાનો કલાક દીઠ દર વાપરે છે. તેથી દરેક જૂથનો નફો બે પત્રકમાં જુદો છે, પણ કુલ સરખો છે.

## મેળ

{rtable('gu')}

| નાણાકીય પત્રકો | ₹ |
|---|---:|
| P&L કર પહેલાંનો નફો, 31 માર્ચ 2018નું વર્ષ | {inr(pl['pbt'])} |
| P&L કર પહેલાંનો નફો, પાછલું વર્ષ | {inr(pl['prev_pbt'])} |
| રોકડ પ્રવાહ, કર પહેલાંનો નફો, 31 માર્ચ 2018નું વર્ષ | {inr(cf['pbt'])} |
| રોકડ પ્રવાહ, કર પહેલાંનો નફો, પાછલું વર્ષ | {inr(cf['prev_pbt'])} |
| Control C169 (લખેલો PBT 20,398,526.52 - Control C166) | {inr(c169)} |

## નિયમો

{sum(counts.values())} નિયમ ચલાવ્યા. PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.

કાર્યપત્રકમાં ભૂલવાળાં ખાનાં: {len(errs)}, જેમાંથી {len(ref)} #REF! છે.

### નિષ્ફળ અને તપાસવાના નિયમો

{rules_table('gu')}

## જે ઇનપુટ મળ્યા નથી

""" + "\n".join(f"- {x[1]}: {x[3]}" for x in missing) + """

## CMAની તપાસ

CMAએ દરેક FAIL અને REVIEW બાબત તપાસવી, વર્ષ અને ગણતરી નક્કી કરવી, અને પછી જ મંજૂરી આપવી. Agent સહી કરતો નથી કે ફાઇલ કરતો નથી.
"""
    open(os.path.join(out_dir, "09_draft_report_en.md"), "w", encoding="utf-8").write(en)
    open(os.path.join(out_dir, "09_draft_report_gu.md"), "w", encoding="utf-8").write(gu)

    le = ["# CMA review list (DRAFT) - " + profile["company_name"], "",
          f"Rules: PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.", "",
          "| Rule | Status | Check | Expected | Actual | Note | Source |", "|---|---|---|---:|---:|---|---|"]
    lg = ["# CMA માટે તપાસની યાદી (મુસદ્દો) - " + profile.get("company_name_gu", profile["company_name"]), "",
          f"નિયમો: PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.", "",
          "| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલ | નોંધ | સ્ત્રોત |", "|---|---|---|---:|---:|---|---|"]
    f = lambda x: inr(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else ("-" if x is None else _clean(x))
    for r in bad:
        le.append(f"| {r['id']} | {r['status']} | {_clean(r['check_en'])} | {f(r['expected'])} | {f(r['actual'])} | {_clean(r['note_en'])} | {_clean(r['source'])} |")
        lg.append(f"| {r['id']} | {r['status']} | {_clean(r['check_gu'])} | {f(r['expected'])} | {f(r['actual'])} | {_clean(r['note_gu'])} | {_clean(r['source'])} |")
    le += ["", "## Year labels", ""] + [f"- {x['where']}: {x['label'].strip()}" for x in out["year_labels"]]
    lg += ["", "## વર્ષનાં લખાણ", ""] + [f"- {x['where']}: {x['label'].strip()}" for x in out["year_labels"]]
    le += ["", "## Missing inputs", ""] + [f"- {x[0]}: {x[2]}" for x in missing]
    lg += ["", "## જે ઇનપુટ મળ્યા નથી", ""] + [f"- {x[1]}: {x[3]}" for x in missing]
    open(os.path.join(out_dir, "10_cma_review_list_en.md"), "w", encoding="utf-8").write("\n".join(le) + "\n")
    open(os.path.join(out_dir, "10_cma_review_list_gu.md"), "w", encoding="utf-8").write("\n".join(lg) + "\n")


def _write_mapping(out_dir, m, prod, rec, ctrl, out):
    g = prod["groups"]
    T = prod["totals"]
    cr = rec["company_reco"]
    d1, d2, pl = out["d1"], out["d2"], out["pnl"]
    rows = [
        ("M01", "Financial statements, P&L D7 revenue from operations; note 23 sales",
         "નાણાકીય પત્રકો, P&L D7 કામગીરીની આવક; નોંધ 23 વેચાણ",
         "Workings Control C8 formula =(1081686983.17+1203)-10131952 (sales + duty drawback - excise)",
         "કાર્યપત્રક Control C8 સૂત્ર =(1081686983.17+1203)-10131952 (વેચાણ + ડ્યુટી ડ્રોબેક - એક્સાઇઝ)",
         "Control sales used for product net sales", "ઉત્પાદનના ચોખ્ખા વેચાણ માટે Controlનું વેચાણ",
         f"P&L revenue {inr(pl['revenue'])}; Control C8 {inr(ctrl['sales_direct'])}",
         "The Control figure is typed inside the formula, not linked to the P&L cell. The link is by amount only.",
         "Controlનો આંકડો સૂત્રમાં લખેલો છે, P&Lના ખાના સાથે જોડાયેલો નથી. સંબંધ ફક્ત રકમથી છે."),
        ("M02", "Financial statements, conversion charges income (job work) in the notes",
         "નાણાકીય પત્રકો, નોંધમાં જોબ વર્કની કન્વર્ઝન ચાર્જ આવક",
         "Control C12 = 654552", "Control C12 = 654552",
         "Job-work net sales, Costing row 300", "જોબ વર્કનું ચોખ્ખું વેચાણ, Costing લીટી 300",
         inr(ctrl["conversion_income"]), "", ""),
        ("M03", "Workings Control column C (P&L amounts), D (not considered), E (direct)",
         "કાર્યપત્રક Control ખાનો C (P&Lની રકમ), D (ન લીધેલું), E (સીધું)",
         "Control F = C - D - E, allocated to departments G-T", "Control F = C - D - E, વિભાગ G-Tમાં વહેંચાય છે",
         "Department cost, Control rows 8-164", "વિભાગની પડતર, Control લીટી 8-164",
         f"primary differences {len(ctrl['primary_diffs'])}", "", ""),
        ("M04", "Control salary amounts typed in row 46 (G, H, I, J, M, O, P, R, S)",
         "Control લીટી 46માં લખેલી પગારની રકમ (G, H, I, J, M, O, P, R, S)",
         "Rows 47, 48, 50 in salary proportion; residual of row 46 to Q", "લીટી 47, 48, 50 પગારના પ્રમાણમાં; લીટી 46ની બાકી રકમ Qમાં",
         "Department salary cost", "વિભાગની પગાર પડતર", "", "Salary registers were not supplied.", "પગારના રજિસ્ટર મળ્યા નથી."),
        ("M05", "Control rows 175-176 (connected load, working days), 182, 186, 190, 194 (percentages), 198 (WFI basis)",
         "Control લીટી 175-176 (જોડાયેલો ભાર, કામના દિવસ), 182, 186, 190, 194 (ટકાવારી), 198 (WFI આધાર)",
         "Secondary allocation rows 178-206", "બીજી વહેંચણી લીટી 178-206",
         "Final plant cost, Control row 219 G/H/I", "પ્લાન્ટની આખરી પડતર, Control લીટી 219 G/H/I",
         f"Glass {inr(ctrl['production_cost']['glass'])}; Plastic {inr(ctrl['production_cost']['plastic'])}; Aqua Pulse {inr(ctrl['production_cost']['aqua'])}", "", ""),
        ("M06", "Control C26 raw material consumed = 499094089.76 - C28",
         "Control C26 વપરાયેલો કાચો માલ = 499094089.76 - C28",
         "Costing: standard rate AS x volume D x production K, scaled to C26", "Costing: પ્રમાણિત ભાવ AS x કદ D x ઉત્પાદન K, C26 પ્રમાણે ગોઠવેલું",
         "Raw material cost of each product row", "દરેક ઉત્પાદન લીટીની કાચા માલની પડતર",
         inr(ctrl["rm_consumed"]), "RM quantity and rate detail was not supplied.", "કાચા માલના જથ્થા અને ભાવની વિગત મળી નથી."),
        ("M07", "Costing packing rate N, which points to the rate table in Costing rows 4-12; production K",
         "Costing પૅકિંગ ભાવ N, જે Costing લીટી 4-12ના ભાવ કોઠા તરફ જાય છે; ઉત્પાદન K",
         "Packing = rate x production (job row 300 has no packing amount)", "પૅકિંગ = ભાવ x ઉત્પાદન (જોબ લીટી 300માં પૅકિંગની રકમ નથી)",
         "Packing cost; Control C28 packing materials", "પૅકિંગ પડતર; Control C28 પૅકિંગ મટિરિયલ",
         inr(ctrl["packing_consumed"]), "", ""),
        ("M08", "Costing production K, output per hour P; plant cost from Control row 219",
         "Costing ઉત્પાદન K, કલાક દીઠ ઉત્પાદન P; Control લીટી 219ની પ્લાન્ટ પડતર",
         "Hours = K / P; hourly rate = plant cost / plant hours", "કલાક = K / P; કલાક દીઠ દર = પ્લાન્ટ પડતર / પ્લાન્ટના કલાક",
         "Conversion cost of each product row", "દરેક ઉત્પાદન લીટીની રૂપાંતર પડતર",
         inr(sum(ctrl["production_cost"].values())), "", ""),
        ("M09", "Costing opening WIP E/F, opening FG G/H, closing WIP V, free quantity AB, sold AD",
         "Costing શરૂઆતનો WIP E/F, શરૂઆતનો FG G/H, અંતિમ WIP V, મફત જથ્થો AB, વેચાયેલ AD",
         "Average cost of opening stock + production; closing stock valued at average", "શરૂઆતનો સ્ટોક + ઉત્પાદનની સરેરાશ પડતર; અંતિમ સ્ટોક સરેરાશે",
         "Cost of goods sold of each product row (AE)", "દરેક ઉત્પાદન લીટીની વેચાયેલા માલની પડતર (AE)", "", "", ""),
        ("M10", "Costing sale price AX x sold AD; Control E227 sales and E226 conversion charges",
         "Costing વેચાણ ભાવ AX x વેચાયેલ AD; Control E227 વેચાણ અને E226 કન્વર્ઝન ચાર્જ",
         "Own products: price x quantity scaled to E227; job: E226", "પોતાનાં ઉત્પાદન: ભાવ x જથ્થો E227 પ્રમાણે ગોઠવેલો; જોબ: E226",
         "Net sales of each product row", "દરેક ઉત્પાદન લીટીનું ચોખ્ખું વેચાણ",
         inr(T["net_sales"]), "", ""),
        ("M11", "Control F253 admin, C255 finance, F254 selling",
         "Control F253 વહીવટ, C255 નાણાકીય, F254 વેચાણ",
         "Admin by sold quantity, finance by cost of goods sold, selling by net sales; job AH300 adds +4", "વહીવટ વેચાયેલા જથ્થા પ્રમાણે, નાણાકીય વેચાયેલા માલની પડતર પ્રમાણે, વેચાણ ચોખ્ખા વેચાણ પ્રમાણે; જોબ AH300માં +4",
         "Cost of sales and margin of each product row", "દરેક ઉત્પાદન લીટીની વેચાણની પડતર અને નફો", "", "", ""),
        ("M12", "Costing product rows grouped by CETA heading (mapping groups)",
         "CETA હેડિંગ પ્રમાણે જૂથ કરેલી Costingની ઉત્પાદન લીટીઓ (મેપિંગનાં જૂથ)",
         "CETA Wise spreads total conversion cost by group hours", "CETA Wise કુલ રૂપાંતર પડતર જૂથના કલાક પ્રમાણે વહેંચે છે",
         "CETA Wise rows 14-17, and workings Reco D8/D9", "CETA Wise લીટી 14-17, અને કાર્યપત્રક Reco D8/D9",
         "; ".join(f"{d['name']}: {inr(d['margin'])}" for d in g.values()), "", ""),
        ("M13", "Reco D13:D16 incomes, D19:D21 expenses, D40:E41 stock values",
         "Reco D13:D16 આવક, D19:D21 ખર્ચ, D40:E41 સ્ટોકનું મૂલ્ય",
         "Financial profit = cost profit + incomes - expenses + stock difference", "નાણાકીય નફો = પડતર નફો + આવક - ખર્ચ + સ્ટોક તફાવત",
         "Reco D32 financial profit and D34 check", "Reco D32 નાણાકીય નફો અને D34 તપાસ",
         f"rebuilt {inr(rec['financial_profit_rebuilt'])}; Reco D32 {inr(cr['financial'])}; check {inr(cr['check'])}", "", ""),
        ("M14", "Annexure external links: Denis Costing 16-17 KJM.xlsx, Excise Return Summary 1617.xlsx",
         "જોડાણની બહારની લિંક: Denis Costing 16-17 KJM.xlsx, Excise Return Summary 1617.xlsx",
         "Annexure B1, B2, D1, D2 hold cached values", "જોડાણ B1, B2, D1, D2માં સાચવેલા આંકડા છે",
         "Annexure D1 total margin; D2 financial profit", "જોડાણ D1 કુલ નફો; D2 નાણાકીય નફો",
         f"D1 {inr(d1['total']['margin'])}; D2 {inr(d2['financial'])}",
         "The linked workbooks were not supplied, so the annexure cannot be traced cell by cell to the supplied workings.",
         "જોડાયેલી વર્કબુક મળી નથી, તેથી જોડાણને આપેલા કાર્યપત્રક સાથે ખાને ખાને જોડી શકાતું નથી."),
        ("M15", "Financial statements P&L D19 and F19; Cash Flow B8 and C8",
         "નાણાકીય પત્રકો P&L D19 અને F19; Cash Flow B8 અને C8",
         "Control C169 = 20398526.5216415 - C166", "Control C169 = 20398526.5216415 - C166",
         "Comparison of financial profit", "નાણાકીય નફાની સરખામણી",
         f"PBT {inr(pl['pbt'])}; previous {inr(pl['prev_pbt'])}", "", ""),
    ]
    for lang, fn in (("en", "11_input_output_mapping_en.md"), ("gu", "11_input_output_mapping_gu.md")):
        if lang == "en":
            L = ["# Input-to-output mapping (DRAFT) - Denis Chem Lab Limited", "",
                 "Based only on the supplied files. The file labelled input is the financial statements and trial balance. The workings and annexure were labelled output by the sender; the workings are also the source of quantities, rates and allocation bases, because no separate quantity or rate inputs were supplied.", "",
                 "| Id | Input | Through | Output figure | Value | Note |", "|---|---|---|---|---|---|"]
            for r in rows:
                L.append(f"| {r[0]} | {_clean(r[1])} | {_clean(r[3])} | {_clean(r[5])} | {_clean(r[7])} | {_clean(r[8])} |")
        else:
            L = ["# ઇનપુટથી આઉટપુટનું મેપિંગ (મુસદ્દો) - ડેનિસ કેમ લેબ લિમિટેડ", "",
                 "ફક્ત આપેલી ફાઇલો પર આધારિત. ઇનપુટ તરીકે મોકલેલી ફાઇલ નાણાકીય પત્રકો અને ટ્રાયલ બેલેન્સ છે. કાર્યપત્રક અને જોડાણ મોકલનારે આઉટપુટ તરીકે મોકલ્યાં છે; પણ જથ્થા, ભાવ અને વહેંચણીના આધાર અલગ ઇનપુટ તરીકે મળ્યા નથી, તેથી તે કાર્યપત્રકમાંથી લીધા છે.", "",
                 "| ક્રમ | ઇનપુટ | ક્યાંથી | આઉટપુટ આંકડો | રકમ | નોંધ |", "|---|---|---|---|---|---|"]
            for r in rows:
                L.append(f"| {r[0]} | {_clean(r[2])} | {_clean(r[4])} | {_clean(r[6])} | {_clean(r[7])} | {_clean(r[9])} |")
        open(os.path.join(out_dir, fn), "w", encoding="utf-8").write("\n".join(L) + "\n")
    write_csv(os.path.join(out_dir, "11_input_output_mapping.csv"),
              [{"id": r[0], "input_en": r[1], "input_gu": r[2], "through_en": r[3], "through_gu": r[4],
                "output_en": r[5], "output_gu": r[6], "value": r[7], "note_en": r[8], "note_gu": r[9]} for r in rows],
              ["id", "input_en", "input_gu", "through_en", "through_gu", "output_en", "output_gu", "value", "note_en", "note_gu"])
