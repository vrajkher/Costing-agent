#!/usr/bin/env python3
"""Costing method: construction / infrastructure project costing by activity group.

Used for M V OMNI PROJECTS (INDIA) LIMITED. The Control sheet allocates each profit and loss
line to activity groups (Civil Work; highways, roads, rails, bridges; pipelines - gas and water;
tele-communication; canals), and to administrative, selling and finance overheads. The Costing
sheet builds the cost of operations of each activity group, adds overheads, and gives the margin.
The annexure (Part C2, D1, D2) reports the same figures.

The shared specialist costing agent calls run_company when a method defines it.
Every file name, sheet and cell comes from companies/<company>/mapping.json.
Only the supplied data is used. Nothing is signed, filed or sent. (DRAFT FOR CMA REVIEW)
"""
import csv, hashlib, json, os, re, subprocess, tempfile, glob
from collections import Counter

import openpyxl
from openpyxl.utils import column_index_from_string as CI

TOL = 1.0


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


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


def fmt(x):
    return round(x, 4) if isinstance(x, float) else x


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def close(a, b, tol=TOL):
    if a is None or b is None:
        return False
    return abs(a - b) <= tol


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


def cv(ws, col, row):
    return ws[f"{col}{row}"].value


def nv(ws, col, row):
    return num(cv(ws, col, row))


# ------------------------------------------------------------------ control sheet
def read_control(wb, m):
    ws = wb[m["sheets"]["control"]]
    cols = m["control_columns"]
    rows = {}
    for r in range(1, ws.max_row + 1):
        lab = cv(ws, "B", r)
        d = {"row": r, "label": str(lab).strip() if lab is not None else ""}
        for name, c in cols.items():
            d[name] = cv(ws, c, r)
        rows[r] = d
    return {"ws": ws, "rows": rows}


def control_checks(ctrl, m):
    """Row check column N = C - SUM(D:M), and subtotals rebuilt from detail rows."""
    R = m["control_rows"]
    cols = m["control_columns"]
    alloc = ["not_costing", "civil", "roads", "gas", "water", "tele", "canals", "admin", "selling", "finance"]
    row_checks = []
    for r, d in ctrl["rows"].items():
        if d["total"] is None and all(d[a] is None for a in alloc):
            continue
        if not isinstance(d["total"], (int, float)):
            continue
        # rows below the profit line (177 onwards) are summary rows, not allocations of column C
        if r > R["pbt"]:
            continue
        s = sum(num(d[a]) for a in alloc)
        diff = d["total"] - s
        if abs(diff) > TOL:
            row_checks.append({"row": r, "label": d["label"], "total_C": d["total"], "sum_D_to_M": s, "difference": diff,
                               "check_N": d["check"]})
    groups = {
        "revenue": (R["revenue_lines"], R["revenue_total"]),
        "other_income": (R["other_income_lines"], R["other_income_total"]),
        "project_expenses": (R["project_exp_lines"], R["project_exp_total"]),
        "employees": (R["employee_lines"], R["employee_total"]),
        "finance": (R["finance_lines"], R["finance_total"]),
        "depreciation": (R["dep_lines"], R["dep_total"]),
    }
    subtotal_diffs = []
    for g, (lines, tot) in groups.items():
        for name in ["total"] + alloc:
            mine = sum(num(ctrl["rows"][r][name]) for r in lines)
            comp = num(ctrl["rows"][tot][name])
            if abs(mine - comp) > TOL:
                subtotal_diffs.append({"group": g, "column": name, "total_row": tot, "rebuilt": mine, "company": comp, "diff": mine - comp})
    # materials consumed = opening + purchases - closing
    for name in ["total"] + alloc:
        op = num(ctrl["rows"][R["material_opening"]][name])
        pur = sum(num(ctrl["rows"][r][name]) for r in R["purchase_lines"])
        cl = num(ctrl["rows"][R["material_closing"]][name])
        mine = op + pur + cl
        comp = num(ctrl["rows"][R["material_consumed"]][name])
        if abs(mine - comp) > TOL:
            subtotal_diffs.append({"group": "materials_consumed", "column": name, "total_row": R["material_consumed"], "rebuilt": mine, "company": comp, "diff": mine - comp})
    for name in ["total"] + alloc:
        mine = num(ctrl["rows"][R["wip_opening"]][name]) + num(ctrl["rows"][R["wip_closing"]][name])
        comp = num(ctrl["rows"][R["wip_change"]][name])
        if abs(mine - comp) > TOL:
            subtotal_diffs.append({"group": "wip_change", "column": name, "total_row": R["wip_change"], "rebuilt": mine, "company": comp, "diff": mine - comp})
    # total expenses and profit before tax
    parts = [R["direct_total"], R["wip_change"], R["employee_total"], R["finance_total"], R["dep_total"], R["other_total"]]
    for name in ["total"] + alloc:
        mine = sum(num(ctrl["rows"][r][name]) for r in parts)
        comp = num(ctrl["rows"][R["total_expenses"]][name])
        if abs(mine - comp) > TOL:
            subtotal_diffs.append({"group": "total_expenses", "column": name, "total_row": R["total_expenses"], "rebuilt": mine, "company": comp, "diff": mine - comp})
        mine = (num(ctrl["rows"][R["revenue_total"]][name]) + num(ctrl["rows"][R["other_income_total"]][name])
                - num(ctrl["rows"][R["total_expenses"]][name]))
        comp = num(ctrl["rows"][R["pbt"]][name])
        if abs(mine - comp) > TOL:
            subtotal_diffs.append({"group": "profit_before_tax", "column": name, "total_row": R["pbt"], "rebuilt": mine, "company": comp, "diff": mine - comp})
    return {"row_checks": row_checks, "subtotal_diffs": subtotal_diffs}


# ------------------------------------------------------------------ costing sheet
def svc_sum(ctrl, cols, row):
    return sum(num(ctrl["rows"][row][ {"E": "civil", "F": "roads", "G": "gas", "H": "water", "I": "tele", "J": "canals"}[c] ]) for c in cols)


def rebuild_costing(ctrl, m, layout):
    """Rebuild the Costing sheet from the Control sheet, following the layout of the workings."""
    R = m["control_rows"]
    S = R["summary"]
    L = m["costing_layout"][layout]
    out = {}
    for s in m["services"]:
        cols = s["cols"]
        d = {"service": s["name"], "key": s["key"]}
        d["wip_opening"] = svc_sum(ctrl, cols, R["wip_opening"])
        d["wip_closing"] = svc_sum(ctrl, cols, R["wip_closing"])
        d["wip_net"] = d["wip_opening"] + d["wip_closing"]
        d["material_opening"] = svc_sum(ctrl, cols, R["material_opening"])
        d["material_closing"] = svc_sum(ctrl, cols, R["material_closing"])
        d["material_subtotal"] = svc_sum(ctrl, cols, R["material_subtotal"])
        d["purchases"] = d["material_subtotal"] - d["material_opening"]
        d["materials"] = svc_sum(ctrl, cols, S["materials"])
        d["utilities"] = svc_sum(ctrl, cols, S["utilities"])
        d["employees"] = svc_sum(ctrl, cols, S["employees"])
        d["direct_expenses"] = svc_sum(ctrl, cols, S["direct"])
        d["repairs"] = svc_sum(ctrl, cols, S["repairs"])
        d["depreciation"] = svc_sum(ctrl, cols, S["depreciation"])
        d["other_overheads"] = svc_sum(ctrl, cols, S["other_oh"])
        d["cost_of_operations"] = (d["wip_net"] + d["materials"] + d["utilities"] + d["employees"] + d["direct_expenses"]
                                   + d["repairs"] + d["depreciation"] + d["other_overheads"])
        d["sales"] = svc_sum(ctrl, cols, R["revenue_total"])
        out[s["key"]] = d
    tot_cost = sum(d["cost_of_operations"] for d in out.values())
    tot_sales = sum(d["sales"] for d in out.values())
    K = "admin"
    if layout == "output":
        # admin direct: Control summary block rows 197-205 (subtotal row 205), by service
        admin_direct_total = None
        admin_alloc_pool = None
    return out


def read_costing_sheet(wb, m, layout):
    ws = wb[m["sheets"]["costing"]]
    L = m["costing_layout"][layout]
    rows = {}
    for s in m["services"]:
        r = s["costing_row"]
        mr = s["margin_row"]
        d = {"service": s["name"], "costing_row": r, "margin_row": mr,
             "wip_opening": nv(ws, "C", r), "wip_closing": nv(ws, "D", r), "wip_net": nv(ws, "E", r),
             "material_opening": nv(ws, "F", r), "purchases": nv(ws, "G", r), "material_closing": nv(ws, "H", r),
             "materials": nv(ws, "I", r), "utilities": nv(ws, "J", r), "employees": nv(ws, "K", r),
             "direct_expenses": nv(ws, "L", r), "repairs": nv(ws, "M", r), "depreciation": nv(ws, "N", r),
             "other_overheads": nv(ws, "O", r), "cost_of_operations": nv(ws, "P", r)}
        for k, c in L.items():
            if isinstance(c, str) and len(c) == 1:
                d[k] = nv(ws, c, mr)
        rows[s["key"]] = d
    totals = {}
    for k, c in L.items():
        if isinstance(c, str) and len(c) == 1:
            totals[k] = nv(ws, c, L["total_row"])
            totals[k + "_pl"] = nv(ws, c, L["pl_row"])
    totals["cost_of_operations"] = nv(ws, "P", 12)
    reco = {"reco_item": num(ws[L["reco_item"]].value), "reco_total": num(ws[L["reco_total"]].value),
            "finance_pl": num(ws[L["finance_pl"]].value), "check": num(ws[L["check"]].value)}
    heads = {c: cv(ws, c, 16) for c in "CDEFGHIJKL"}
    return {"rows": rows, "totals": totals, "reco": reco, "headings": heads, "ws": ws}


def overheads_output(ctrl, costing, m):
    """Output workings layout: admin direct (Control 205), admin allocated (K177 = K176 + K205) by cost of operations,
    selling direct (VAT), selling allocated by sales, finance direct (other borrowing cost, Control 208),
    finance allocated (M177 = M176 + K208) by cost of operations. Gas and water pipelines get no allocated admin or finance."""
    ws = ctrl["ws"]
    rows = costing["rows"]
    pool_admin_alloc = -num(cv(ws, "K", 177))
    pool_fin_alloc = -num(cv(ws, "M", 177))
    sell_alloc_pool = -num(ctrl["rows"][176]["selling"])
    base_cost = sum(rows[s["key"]]["cost_of_operations"] for s in m["services"] if s["key"] != "pipelines")
    base_sales = sum(rows[s["key"]]["sales"] for s in m["services"])
    res = {}
    for s in m["services"]:
        k = s["key"]
        cols = s["cols"]
        d = {}
        d["admin_direct"] = sum(num(cv(ws, c, 205)) for c in cols)
        d["selling_direct"] = sum(num(cv(ws, c, 213)) for c in cols)
        d["finance_direct"] = sum(num(cv(ws, c, 208)) for c in cols)
        if k == "pipelines":
            d["admin_alloc"] = 0.0
            d["finance_alloc"] = 0.0
        else:
            d["admin_alloc"] = pool_admin_alloc / base_cost * rows[k]["cost_of_operations"] if base_cost else 0.0
            d["finance_alloc"] = pool_fin_alloc / base_cost * rows[k]["cost_of_operations"] if base_cost else 0.0
        d["selling_alloc"] = sell_alloc_pool / base_sales * rows[k]["sales"] if base_sales else 0.0
        res[k] = d
    pools = {"admin_alloc_pool": pool_admin_alloc, "finance_alloc_pool": pool_fin_alloc, "selling_alloc_pool": sell_alloc_pool,
             "base_cost_excluding_pipelines": base_cost, "base_sales": base_sales,
             "admin_direct_total": num(cv(ws, "K", 205)), "finance_direct_total": num(cv(ws, "K", 208)),
             "K176": num(cv(ws, "K", 176)), "K177": num(cv(ws, "K", 177)), "M176": num(cv(ws, "M", 176)), "M177": num(cv(ws, "M", 177))}
    return res, pools


def overheads_input(ctrl, costing, m):
    """Input workings layout: admin (K176) and finance (M176) allocated by cost of operations to all services,
    selling allocated (L176) by sales, selling direct (VAT)."""
    rows = costing["rows"]
    admin_pool = -num(ctrl["rows"][176]["admin"])
    fin_pool = -num(ctrl["rows"][176]["finance"])
    sell_pool = -num(ctrl["rows"][176]["selling"])
    base_cost = sum(rows[s["key"]]["cost_of_operations"] for s in m["services"])
    base_sales = sum(rows[s["key"]]["sales"] for s in m["services"])
    res = {}
    for s in m["services"]:
        k = s["key"]
        cols = s["cols"]
        ws = ctrl["ws"]
        d = {}
        d["admin"] = admin_pool / base_cost * rows[k]["cost_of_operations"] if base_cost else 0.0
        d["finance"] = fin_pool / base_cost * rows[k]["cost_of_operations"] if base_cost else 0.0
        d["selling_alloc"] = sell_pool / base_sales * rows[k]["sales"] if base_sales else 0.0
        d["selling_direct"] = sum(num(cv(ws, c, 200)) for c in cols)
        res[k] = d
    return res, {"admin_pool": admin_pool, "finance_pool": fin_pool, "selling_alloc_pool": sell_pool, "base_cost": base_cost, "base_sales": base_sales}


# ------------------------------------------------------------------ other sources
def read_wip(b, m):
    ws = b.v["wip"][m["sheets"]["wip"]]
    W = m["wip_cells"]
    projects = []
    for r in range(W["first_row"], W["last_row"] + 1):
        name = cv(ws, "B", r)
        if name is None:
            continue
        projects.append({"row": r, "sr": cv(ws, "A", r), "project": str(name).strip(),
                         "opening": nv(ws, W["opening_col"], r), "closing": nv(ws, W["closing_col"], r)})
    return {"projects": projects, "opening_total": nv(ws, W["opening_col"], W["total_row"]),
            "closing_total": nv(ws, W["closing_col"], W["total_row"]),
            "opening_sum": sum(p["opening"] for p in projects), "closing_sum": sum(p["closing"] for p in projects),
            "cpwd_closing": nv(ws, "D", W["cpwd_row"]), "cpwd_bill": nv(ws, W["cpwd_bill_col"], W["cpwd_row"]),
            "cpwd_diff": nv(ws, W["cpwd_diff_col"], W["cpwd_row"]),
            "mahipalpur_share": nv(ws, W["mahipalpur_share_col"], W["mahipalpur_row"]),
            "heading": [cv(ws, c, 3) for c in "ABCD"]}


def read_fs(b, m):
    wb = b.v["fs"]
    pl = wb[m["sheets"]["fs_pl"]]
    bs = wb[m["sheets"]["fs_bs"]]
    nt = wb[m["sheets"]["fs_notes"]]
    F = m["fs_cells"]
    d = {k: num(pl[c].value) for k, c in F.items() if k not in ("share_capital", "reserves", "notes_material_closing", "notes_wip_closing", "notes_material_opening", "notes_wip_opening")}
    d["share_capital"] = num(bs[F["share_capital"]].value)
    d["reserves"] = num(bs[F["reserves"]].value)
    for k in ("notes_material_closing", "notes_wip_closing", "notes_material_opening", "notes_wip_opening"):
        d[k] = num(nt[F[k]].value)
    d["pl_heading"] = str(pl["A2"].value)
    return d


def read_annexure(b, m):
    A = b.v["annexure"]
    a4 = A["Part A 4"]
    c1 = A["Part C1"]
    out = {"a4": {}, "c2": {}, "d1": {}, "heading": str(a4["A3"].value)}
    for s in m["services"]:
        r = s["a4_row"]
        out["a4"][s["key"]] = {"current_G": num(cv(a4, "G", r)), "previous_H": num(cv(a4, "H", r)), "name": cv(a4, "C", r)}
    out["a4_totals"] = {"revenue_G": num(cv(a4, "G", 16)), "revenue_H": num(cv(a4, "H", 16)),
                        "other_income_G": num(cv(a4, "G", 18)), "other_income_H": num(cv(a4, "H", 18)),
                        "total_revenue_G": num(cv(a4, "G", 20)), "service_tax_G": num(cv(a4, "G", 26)), "service_tax_H": num(cv(a4, "H", 26)),
                        "service_tax_note": str(cv(a4, "C", 26)), "note_28": str(cv(a4, "A", 28))}
    for s in m["services"]:
        ws = A[s["c2_sheet"]]
        out["c2"][s["key"]] = {
            "materials": nv(ws, "F", 18), "utilities": nv(ws, "F", 19), "employees": nv(ws, "F", 20), "direct_expenses": nv(ws, "F", 21),
            "repairs": nv(ws, "F", 23), "depreciation": nv(ws, "F", 27), "other_overheads": nv(ws, "F", 28), "wip": nv(ws, "F", 31),
            "cost_of_services_sold": nv(ws, "F", 38), "admin": nv(ws, "F", 39), "selling": nv(ws, "F", 40),
            "finance": nv(ws, "F", 42), "cost_of_sales": nv(ws, "F", 43), "sales": nv(ws, "F", 44), "margin": nv(ws, "F", 45),
            "margin_check": nv(ws, "F", 46),
            "prev_cost_of_sales": nv(ws, "G", 43), "prev_sales": nv(ws, "G", 44), "prev_margin": nv(ws, "G", 45),
            "heading": str(cv(ws, "A", 3)), "projects_current": nv(ws, "D", 12), "projects_previous": nv(ws, "D", 13),
        }
        col = s["c1_col_current"]
        out.setdefault("c1", {})[s["key"]] = {"current": num(cv(c1, col, 23)),
                                             "previous": num(cv(c1, chr(ord(col) + 5), 23))}
    d1 = A["Part D1"]
    for s in m["services"]:
        r = s["d1_row"]
        out["d1"][s["key"]] = {"sales": nv(d1, "C", r), "cost_of_sales": nv(d1, "D", r), "margin": nv(d1, "E", r),
                               "prev_sales": nv(d1, "F", r), "prev_cost_of_sales": nv(d1, "G", r), "prev_margin": nv(d1, "H", r)}
    out["d1_total"] = {"sales": nv(d1, "C", 19), "cost_of_sales": nv(d1, "D", 19), "margin": nv(d1, "E", 19)}
    d2 = A["Part D2"]
    out["d2"] = {"cost_profit": nv(d2, "D", 9), "unaudited": nv(d2, "D", 10),
                 "dividend": nv(d2, "D", 13), "profit_on_sale": nv(d2, "D", 14), "sundry_written_off": nv(d2, "D", 15), "claim": nv(d2, "D", 16),
                 "donation": nv(d2, "D", 19), "loss_on_sale": nv(d2, "D", 20), "penalty": nv(d2, "D", 21), "forward": nv(d2, "D", 22),
                 "stock_valuation": nv(d2, "D", 24), "financial_profit": nv(d2, "D", 32), "check_value": nv(d2, "D", 34), "check": nv(d2, "D", 35),
                 "heading": str(cv(d2, "A", 3))}
    d3 = A["Part D3"]
    out["d3"] = {"net_sales": nv(d3, "C", 12), "stock_adj": nv(d3, "C", 14), "materials": nv(d3, "C", 16), "utilities": nv(d3, "C", 19),
                 "value_added": nv(d3, "C", 22), "other_income": nv(d3, "C", 23), "earnings": nv(d3, "C", 25),
                 "employees": nv(d3, "C", 28), "retained": nv(d3, "C", 30), "tax": nv(d3, "C", 31), "finance": nv(d3, "C", 33), "distribution": nv(d3, "C", 34)}
    d4 = A["Part D4"]
    out["d4"] = {"paid_up": nv(d4, "C", 9) or nv(d4, "D", 9), "reserves": nv(d4, "D", 10), "net_worth": nv(d4, "D", 18),
                 "pbt": nv(d4, "D", 23), "current_assets": nv(d4, "D", 14), "current_liabilities": nv(d4, "D", 15)}
    d6 = A["Part D6"]
    out["d6"] = {}
    for r in range(1, d6.max_row + 1):
        lab = cv(d6, "B", r)
        if isinstance(lab, str) and lab.strip() in ("Service Tax", "VAT, CST etc."):
            out["d6"][lab.strip() + f" r{r}"] = {c: cv(d6, c, r) for c in "CDEF"}
    links = []
    try:
        for l in getattr(b.f["annexure"], "_external_links", []):
            if l.file_link is not None:
                links.append(l.file_link.Target)
    except Exception:
        pass
    out["external_links"] = links
    return out


def read_policy(b):
    P = b.v["policy"]
    a1, a3 = P["Part A1"], P["Part A3"]
    texts = []
    for r in range(1, a3.max_row + 1):
        v = cv(a3, "C", r)
        if isinstance(v, str) and len(v) > 30:
            texts.append({"cell": f"C{r}", "text": v.strip()})
    return {"a1_year": str(cv(a1, "B", 2)), "start": str(cv(a1, "C", 29)), "end": str(cv(a1, "C", 33)),
            "prev_start": str(cv(a1, "C", 37)), "prev_end": str(cv(a1, "C", 41)), "cin": str(cv(a1, "C", 9)),
            "a3_texts": texts}


def doc_text(path):
    try:
        d = tempfile.mkdtemp(prefix="cra3_")
        subprocess.run(["soffice", "--headless", "--convert-to", "txt:Text", "--outdir", d, path],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180, check=False)
        files = glob.glob(os.path.join(d, "*.txt"))
        if files:
            return open(files[0], encoding="utf-8", errors="ignore").read()
    except Exception:
        pass
    return ""


def pdf_pages(path):
    try:
        out = subprocess.run(["pdfinfo", path], capture_output=True, text=True, timeout=60).stdout
        mm = re.search(r"Pages:\s+(\d+)", out)
        txt = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, timeout=60).stdout
        return {"pages": int(mm.group(1)) if mm else None, "text_chars": len(txt.strip()), "text": txt}
    except Exception:
        return {"pages": None, "text_chars": 0, "text": ""}


def year_labels(b, m, cra, pdfs):
    out = []
    for key, sh, c, role in m["year_label_cells"]:
        try:
            v = b.v[key][sh][c].value
        except Exception:
            v = None
        out.append({"where": f"{role}: {sh}!{c}", "file": m["files"][key], "label": "" if v is None else str(v).replace("\n", " ")})
    mm = re.search(r"for the year\s+(\d{4}-\d{2})", cra)
    out.append({"where": "Form CRA-3 report text", "file": m["files"]["cra3"], "label": ("year " + mm.group(1)) if mm else "year label not read"})
    md = re.search(r"Dated:\s*this\s*([^\n]*?)\s*at", cra)
    out.append({"where": "Form CRA-3 date", "file": m["files"]["cra3"], "label": md.group(1).strip() if md else "date not read"})
    t = pdfs["prev_a4"]["text"]
    mm = re.search(r"For the Year\s*:\s*([^\n]+)", t)
    out.append({"where": "Previous year annexure PDF, page 1 (text layer)", "file": m["files"]["prev_a4"], "label": mm.group(1).strip() if mm else "not read"})
    tt = re.search(r"(M V OMNI CAR[^\n]*)", t)
    out.append({"where": "Previous year annexure PDF, title", "file": m["files"]["prev_a4"], "label": tt.group(1).strip() if tt else "not read"})
    out.append({"where": "Audited financial statements scan, page 10 heading (read visually)", "file": m["files"]["fs_scan"],
                "label": "STATEMENT OF PROFIT & LOSS FOR THE YEAR ENDED 31ST MARCH, 2017"})
    out.append({"where": "WIP scan, page 1 heading (read visually)", "file": m["files"]["wip_scan"], "label": "WIP AS ON 31.03.2017"})
    out.append({"where": "WIP workbook, sheet name", "file": m["files"]["wip"], "label": b.v["wip"].sheetnames[0]})
    return out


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
    for book in ("fs", "wip", "workings_input", "workings_output", "annexure", "policy"):
        for ws in b.v[book].worksheets:
            for row in ws.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and re.fullmatch(r"#[A-Z0-9/\?]+!?", c.value.strip()):
                        out.append({"file": book, "sheet": ws.title, "cell": c.coordinate, "error": c.value})
    return out


def compare_workings(b, m):
    A, B = b.v["workings_input"], b.v["workings_output"]
    AF, BF = b.f["workings_input"], b.f["workings_output"]
    diffs = []
    per_sheet = {}
    for s in A.sheetnames:
        wa, wb_ = A[s], B[s]
        fa, fb = AF[s], BF[s]
        n = 0
        for r in range(1, max(wa.max_row, wb_.max_row) + 1):
            for c in range(1, max(wa.max_column, wb_.max_column) + 1):
                x, y = wa.cell(r, c).value, wb_.cell(r, c).value
                if x == y or (isinstance(x, float) and isinstance(y, float) and abs(x - y) < 1e-9):
                    continue
                n += 1
                diffs.append({"sheet": s, "cell": wa.cell(r, c).coordinate, "input_workings": x, "output_workings": y,
                              "input_formula": fa.cell(r, c).value if isinstance(fa.cell(r, c).value, str) and str(fa.cell(r, c).value).startswith("=") else "",
                              "output_formula": fb.cell(r, c).value if isinstance(fb.cell(r, c).value, str) and str(fb.cell(r, c).value).startswith("=") else "",
                              "row_label": cv(wa, "B", r) if cv(wa, "B", r) is not None else cv(wb_, "B", r)})
        per_sheet[s] = n
    return {"diffs": diffs, "per_sheet": per_sheet, "total": len(diffs)}


# ------------------------------------------------------------------ company run
def run_company(company_id, profile, mapping, data_dir, out_dir, rules_module, rule_engine, knowledge_used, root):
    m = mapping
    b = Books(data_dir, m)
    if b.missing:
        raise SystemExit("Missing source files: " + ", ".join(b.missing))
    ctrl_out = read_control(b.v["workings_output"], m)
    ctrl_in = read_control(b.v["workings_input"], m)
    chk_out = control_checks(ctrl_out, m)
    chk_in = control_checks(ctrl_in, m)
    cost_out = read_costing_sheet(b.v["workings_output"], m, "output")
    cost_in = read_costing_sheet(b.v["workings_input"], m, "input")
    reb_out = rebuild_costing(ctrl_out, m, "output")
    reb_in = rebuild_costing(ctrl_in, m, "input")
    oh_out, pools_out = overheads_output(ctrl_out, cost_out, m)
    oh_in, pools_in = overheads_input(ctrl_in, cost_in, m)

    comparison = []

    def cmp(service, field, cellref, company, rebuilt, source):
        ok = close(company, rebuilt, 1.0)
        comparison.append({"source": source, "service": service, "field": field, "cell": cellref,
                           "company": company, "rebuilt": rebuilt,
                           "diff": (rebuilt - company) if (company is not None and rebuilt is not None) else None, "match": ok})

    services_result = {}
    for s in m["services"]:
        k = s["key"]
        r = reb_out[k]
        c = cost_out["rows"][k]
        for f in ("wip_opening", "wip_closing", "wip_net", "material_opening", "purchases", "material_closing", "materials",
                  "utilities", "employees", "direct_expenses", "repairs", "depreciation", "other_overheads", "cost_of_operations"):
            cmp(s["name"], f, f"Costing row {s['costing_row']}", c[f], r[f], "07 output workings")
        o = oh_out[k]
        for f in ("admin_direct", "admin_alloc", "selling_direct", "selling_alloc", "finance_direct", "finance_alloc", "sales"):
            mine = r["sales"] if f == "sales" else o[f]
            cmp(s["name"], f, f"Costing row {s['margin_row']}", c[f], mine, "07 output workings")
        cos = r["cost_of_operations"] + sum(o[f] for f in ("admin_direct", "admin_alloc", "selling_direct", "selling_alloc", "finance_direct", "finance_alloc"))
        margin = r["sales"] - cos
        cmp(s["name"], "cost_of_sales", f"Costing row {s['margin_row']}", c["cost_of_sales"], cos, "07 output workings")
        cmp(s["name"], "margin", f"Costing row {s['margin_row']}", c["margin"], margin, "07 output workings")
        services_result[k] = {**r, **o, "cost_of_sales": cos, "margin": margin,
                              "company_cost_of_sales": c["cost_of_sales"], "company_margin": c["margin"]}

    comparison_input = []
    services_input = {}
    for s in m["services"]:
        k = s["key"]
        r = reb_in[k]
        c = cost_in["rows"][k]
        o = oh_in[k]
        cos = r["cost_of_operations"] + o["admin"] + o["selling_direct"] + o["selling_alloc"] + o["finance"]
        margin = r["sales"] - cos
        for f, mine in (("cost_of_operations", r["cost_of_operations"]), ("admin", o["admin"]), ("selling_direct", o["selling_direct"]),
                        ("selling_alloc", o["selling_alloc"]), ("finance", o["finance"]), ("sales", r["sales"]),
                        ("cost_of_sales", cos), ("margin", margin), ("employees", r["employees"]), ("repairs", r["repairs"]),
                        ("depreciation", r["depreciation"])):
            ok = close(c[f], mine, 1.0)
            comparison_input.append({"source": "06 input workings", "service": s["name"], "field": f,
                                     "cell": f"Costing row {s['margin_row'] if f not in ('cost_of_operations','employees','repairs','depreciation') else s['costing_row']}",
                                     "company": c[f], "rebuilt": mine, "diff": mine - c[f], "match": ok})
        services_input[k] = {**r, **o, "cost_of_sales": cos, "margin": margin, "company_margin": c["margin"]}

    totals = {}
    for f in ("cost_of_operations", "admin_direct", "admin_alloc", "selling_direct", "selling_alloc", "finance_direct", "finance_alloc",
              "cost_of_sales", "sales", "margin", "materials", "utilities", "employees", "direct_expenses", "repairs", "depreciation",
              "other_overheads", "wip_net", "wip_opening", "wip_closing", "material_opening", "purchases", "material_closing"):
        totals[f] = sum(services_result[s["key"]][f] for s in m["services"])
    totals_input = {"cost_of_operations": sum(services_input[s["key"]]["cost_of_operations"] for s in m["services"]),
                    "margin": sum(services_input[s["key"]]["margin"] for s in m["services"]),
                    "cost_of_sales": sum(services_input[s["key"]]["cost_of_sales"] for s in m["services"])}

    ws = ctrl_out["ws"]
    not_costing = []
    for r in range(216, 230):
        lab = cv(ws, "B", r)
        v = cv(ws, "D", r)
        if lab is not None and isinstance(v, (int, float)):
            not_costing.append({"row": r, "label": str(lab).strip(), "amount": float(v)})
    reco_items_total = num(cv(ws, "D", 231))
    fs = read_fs(b, m)
    financial_profit_books = fs["pbt"]
    reco_total = totals["margin"] + reco_items_total
    reconciliation = {
        "cost_profit": totals["margin"],
        "reco_items": not_costing,
        "reco_items_total": reco_items_total,
        "reco_items_sum": sum(x["amount"] for x in not_costing),
        "financial_profit_rebuilt": reco_total,
        "financial_profit_financial_statements": financial_profit_books,
        "check": reco_total - financial_profit_books,
        "company_check_output_workings": cost_out["reco"]["check"],
        "company_reco_total_output_workings": cost_out["reco"]["reco_total"],
        "company_finance_pl_output_workings": cost_out["reco"]["finance_pl"],
        "input_workings_cost_profit": totals_input["margin"],
        "input_workings_check": cost_in["reco"]["check"],
        "control_pbt_C176": num(ctrl_out["rows"][176]["total"]),
        "control_pl_sum_C178": num(cv(ws, "C", 178)),
    }

    wip = read_wip(b, m)
    annex = read_annexure(b, m)
    policy = read_policy(b)
    cra = doc_text(os.path.join(data_dir, m["files"]["cra3"]))
    pdfs = {k: pdf_pages(os.path.join(data_dir, m["files"][k])) for k in ("fs_scan", "wip_scan", "prev_a4")}
    years = year_labels(b, m, cra, pdfs)
    wdiff = compare_workings(b, m)

    annex_cmp = []
    for s in m["services"]:
        k = s["key"]
        d = services_result[k]
        a = annex["c2"][k]
        pairs = [("materials", d["materials"]), ("utilities", d["utilities"]), ("employees", d["employees"]),
                 ("direct_expenses", d["direct_expenses"]), ("repairs", d["repairs"]), ("depreciation", d["depreciation"]),
                 ("other_overheads", d["other_overheads"]), ("wip", d["wip_net"]), ("cost_of_services_sold", d["cost_of_operations"]),
                 ("admin", d["admin_direct"] + d["admin_alloc"]), ("selling", d["selling_direct"] + d["selling_alloc"]),
                 ("finance", d["finance_direct"] + d["finance_alloc"]), ("cost_of_sales", d["cost_of_sales"]),
                 ("sales", d["sales"]), ("margin", d["margin"])]
        for f, mine in pairs:
            annex_cmp.append({"service": s["name"], "field": f, "sheet": s["c2_sheet"], "annexure": a[f], "rebuilt": mine,
                              "diff": mine - a[f], "match": close(a[f], mine)})
        d1 = annex["d1"][k]
        for f, mine in (("sales", d["sales"]), ("cost_of_sales", d["cost_of_sales"]), ("margin", d["margin"])):
            annex_cmp.append({"service": s["name"], "field": "D1 " + f, "sheet": "Part D1", "annexure": d1[f], "rebuilt": mine,
                              "diff": mine - d1[f], "match": close(d1[f], mine)})

    ctx = {"books": b, "mapping": m, "profile": profile, "ctrl_out": ctrl_out, "ctrl_in": ctrl_in, "chk_out": chk_out, "chk_in": chk_in,
           "cost_out": cost_out, "cost_in": cost_in, "services": services_result, "services_input": services_input,
           "totals": totals, "totals_input": totals_input, "pools_out": pools_out, "pools_in": pools_in,
           "comparison": comparison, "comparison_input": comparison_input, "reconciliation": reconciliation,
           "wip": wip, "fs": fs, "annexure": annex, "annex_cmp": annex_cmp, "policy": policy, "cra3": cra, "pdfs": pdfs,
           "year_labels": years, "workings_diff": wdiff, "error_cells": error_cells(b), "hash_check": hash_check(data_dir),
           "scans": m["transcribed_scans"]}
    rules = rule_engine.run_company_rules(rules_module, ctx)
    counts = dict(Counter(r["status"] for r in rules))
    for k in ("PASS", "FAIL", "REVIEW", "INFO"):
        counts.setdefault(k, 0)
    scope = dict(Counter(r["scope"] for r in rules))
    missing = profile.get("missing_inputs", [])

    src_rows = []
    for k, name in m["files"].items():
        src_rows.append({"key": k, "file": name, "role": m["file_roles"].get(k, ""), "sha256": b.hashes.get(name),
                         "sha256_check": ctx["hash_check"].get(name)})
    write_csv(os.path.join(out_dir, "01_source_files.csv"), src_rows, ["key", "file", "role", "sha256", "sha256_check"])

    rows = []
    for r, d in sorted(ctrl_out["rows"].items()):
        if d["label"] == "" and all(d[n] is None for n in m["control_columns"]):
            continue
        rows.append({"row": r, "label": d["label"], **{c: fmt(d[n]) if isinstance(d[n], (int, float)) else d[n] for n, c in m["control_columns"].items()}})
    write_csv(os.path.join(out_dir, "02_control_allocation_output_workings.csv"), rows, ["row", "label"] + list("CDEFGHIJKLMN"))
    write_csv(os.path.join(out_dir, "02b_control_checks.csv"),
              [dict(x, kind="output row check") for x in chk_out["row_checks"]] + [dict(x, kind="output subtotal") for x in chk_out["subtotal_diffs"]]
              + [dict(x, kind="input row check") for x in chk_in["row_checks"]] + [dict(x, kind="input subtotal") for x in chk_in["subtotal_diffs"]]
              or [{"kind": "none"}],
              ["kind", "row", "label", "group", "column", "total_row", "total_C", "sum_D_to_M", "check_N", "rebuilt", "company", "difference", "diff"])

    prow = []
    fields = ["wip_opening", "wip_closing", "wip_net", "material_opening", "purchases", "material_closing", "materials", "utilities",
              "employees", "direct_expenses", "repairs", "depreciation", "other_overheads", "cost_of_operations",
              "admin_direct", "admin_alloc", "selling_direct", "selling_alloc", "finance_direct", "finance_alloc",
              "cost_of_sales", "sales", "margin"]
    for s in m["services"]:
        d = services_result[s["key"]]
        prow.append({"service": s["name"], **{f: fmt(d[f]) for f in fields}, "company_margin": fmt(d["company_margin"])})
    prow.append({"service": "TOTAL", **{f: fmt(totals[f]) for f in fields}})
    write_csv(os.path.join(out_dir, "03_activity_group_costing_rebuilt.csv"), prow, ["service"] + fields + ["company_margin"])

    irows = []
    for s in m["services"]:
        d = services_input[s["key"]]
        irows.append({"service": s["name"], **{f: fmt(d[f]) for f in ("cost_of_operations", "admin", "selling_direct", "selling_alloc", "finance", "cost_of_sales", "sales", "margin", "company_margin")}})
    irows.append({"service": "TOTAL", **{f: fmt(totals_input[f]) for f in totals_input}})
    write_csv(os.path.join(out_dir, "03b_activity_group_costing_input_workings_layout.csv"), irows,
              ["service", "cost_of_operations", "admin", "selling_direct", "selling_alloc", "finance", "cost_of_sales", "sales", "margin", "company_margin"])

    write_csv(os.path.join(out_dir, "04_comparison_with_output_workings.csv"), [{k: fmt(v) for k, v in c.items()} for c in comparison],
              ["source", "service", "field", "cell", "company", "rebuilt", "diff", "match"])
    write_csv(os.path.join(out_dir, "04b_comparison_with_input_workings.csv"), [{k: fmt(v) for k, v in c.items()} for c in comparison_input],
              ["source", "service", "field", "cell", "company", "rebuilt", "diff", "match"])
    write_csv(os.path.join(out_dir, "04c_comparison_with_annexure.csv"), [{k: fmt(v) for k, v in c.items()} for c in annex_cmp],
              ["service", "field", "sheet", "annexure", "rebuilt", "diff", "match"])
    write_csv(os.path.join(out_dir, "05_workings_input_vs_output_differences.csv"), wdiff["diffs"],
              ["sheet", "cell", "row_label", "input_workings", "output_workings", "input_formula", "output_formula"])
    write_csv(os.path.join(out_dir, "05b_wip_projectwise.csv"), wip["projects"], ["row", "sr", "project", "opening", "closing"])

    rec_rows = [{"item": "Cost profit (sum of activity group margins, output workings layout)", "amount": reconciliation["cost_profit"]}]
    rec_rows += [{"item": f"Not relating to costing: {x['label']} (Control D{x['row']})", "amount": x["amount"]} for x in not_costing]
    rec_rows += [{"item": "Reconciliation items total (Control D231)", "amount": reco_items_total},
                 {"item": "Financial profit rebuilt (cost profit + reconciliation items)", "amount": reco_total},
                 {"item": "Profit before tax as per financial statements (Profit and loss C21)", "amount": financial_profit_books},
                 {"item": "Check (rebuilt - financial statements)", "amount": reconciliation["check"]},
                 {"item": "Company check in output workings (Costing L31)", "amount": reconciliation["company_check_output_workings"]},
                 {"item": "Annexure D2 financial profit (D32)", "amount": annex["d2"]["financial_profit"]},
                 {"item": "Annexure D2 check (D35)", "amount": annex["d2"]["check"]},
                 {"item": "Input workings cost profit (Costing J24)", "amount": cost_in["totals"]["margin"]},
                 {"item": "Input workings check (Costing J31)", "amount": cost_in["reco"]["check"]}]
    write_csv(os.path.join(out_dir, "06_reconciliation.csv"), [{k: fmt(v) for k, v in r.items()} for r in rec_rows], ["item", "amount"])
    write_csv(os.path.join(out_dir, "07_rule_results.csv"), rules,
              ["id", "group", "scope", "status", "check_en", "check_gu", "expected", "actual", "difference", "source", "note_en", "note_gu"])
    write_csv(os.path.join(out_dir, "07b_error_cells.csv"), ctx["error_cells"] or [{"file": "", "sheet": "", "cell": "", "error": "none"}],
              ["file", "sheet", "cell", "error"])
    write_csv(os.path.join(out_dir, "07c_year_labels.csv"), years, ["where", "file", "label"])

    result = {
        "status": "DRAFT FOR CMA REVIEW - not signed, not filed, not sent",
        "company": profile["company_name"],
        "financial_year": profile["financial_year"],
        "period": profile["period_en"],
        "industry": profile["industry"],
        "method": profile["method"],
        "knowledge_used": knowledge_used,
        "rule_counts": counts,
        "rule_scope": scope,
        "source_sha256": b.hashes,
        "hash_check": ctx["hash_check"],
        "control_differences": len(chk_out["row_checks"]) + len(chk_out["subtotal_diffs"]),
        "control_row_checks_output": chk_out["row_checks"],
        "control_subtotal_diffs_output": chk_out["subtotal_diffs"],
        "control_row_checks_input": chk_in["row_checks"],
        "product_values_compared": len(comparison),
        "product_mismatches": len([c for c in comparison if not c["match"]]),
        "input_workings_values_compared": len(comparison_input),
        "input_workings_mismatches": len([c for c in comparison_input if not c["match"]]),
        "annexure_values_compared": len(annex_cmp),
        "annexure_mismatches": [c for c in annex_cmp if not c["match"]],
        "totals": totals,
        "totals_input_workings_layout": totals_input,
        "services": services_result,
        "services_input_layout": services_input,
        "reconciliation": reconciliation,
        "annexure": annex,
        "financial_statements": fs,
        "wip": {k: v for k, v in wip.items() if k != "projects"},
        "workings_differences": {"total": wdiff["total"], "per_sheet": wdiff["per_sheet"]},
        "year_labels": years,
        "pdf_pages": {k: {"pages": v["pages"], "text_chars": v["text_chars"]} for k, v in pdfs.items()},
        "missing_inputs": [{"en": x[0], "gu": x[1], "why_en": x[2], "why_gu": x[3]} for x in missing],
    }
    with open(os.path.join(out_dir, "08_costing_result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False, default=str)
    _write_reports(out_dir, profile, m, ctx, rules, counts, missing)
    _write_mapping_short(out_dir, m)
    result["_out_dir"] = out_dir
    return result


def _clean(s):
    return str(s).replace("|", "/").replace("\n", " ")


def _write_reports(out_dir, profile, m, ctx, rules, counts, missing):
    T = ctx["totals"]
    rec = ctx["reconciliation"]
    S = ctx["services"]
    ann = ctx["annexure"]
    bad = [r for r in rules if r["status"] in ("FAIL", "REVIEW")]
    wd = ctx["workings_diff"]

    def stable(lang):
        if lang == "gu":
            lines = ["| પ્રવૃત્તિ જૂથ | કામગીરીની પડતર ₹ | વેચાણની પડતર ₹ | ચોખ્ખું વેચાણ ₹ | નફો ₹ |", "|---|---:|---:|---:|---:|"]
        else:
            lines = ["| Activity group | Cost of operations ₹ | Cost of sales ₹ | Net sales ₹ | Margin ₹ |", "|---|---:|---:|---:|---:|"]
        for s in m["services"]:
            d = S[s["key"]]
            nm = s["name_gu"] if lang == "gu" else s["name"]
            lines.append(f"| {nm} | {inr(d['cost_of_operations'])} | {inr(d['cost_of_sales'])} | {inr(d['sales'])} | {inr(d['margin'])} |")
        lines.append(f"| {'કુલ' if lang == 'gu' else 'Total'} | {inr(T['cost_of_operations'])} | {inr(T['cost_of_sales'])} | {inr(T['sales'])} | {inr(T['margin'])} |")
        return "\n".join(lines)

    def ytab(lang):
        lines = ["| જગ્યા | ફાઇલ | લખાણ |" if lang == "gu" else "| Where | File | Label |", "|---|---|---|"]
        for y in ctx["year_labels"]:
            lines.append(f"| {_clean(y['where'])} | {y['file']} | {_clean(y['label'])} |")
        return "\n".join(lines)

    cnt = ", ".join(f"{k} {counts.get(k, 0)}" for k in ("PASS", "FAIL", "REVIEW", "INFO"))
    mm_out = len([c for c in ctx["comparison"] if not c["match"]])
    mm_in = len([c for c in ctx["comparison_input"] if not c["match"]])
    mm_an = len([c for c in ctx["annex_cmp"] if not c["match"]])
    en = f"""# M V OMNI PROJECTS (INDIA) LIMITED, Ahmedabad — costing draft

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Year: **not settled**. The financial statements, the WIP files, the previous-year annexure page and both workings say 2016-17. The cost audit annexure, the policy and the CRA-3 report say 2017-18, and the annexure repeats the same figures in its 2017-18 and 2016-17 columns. No year was chosen. See REVIEW M-YR-01.

Industry: construction / infrastructure (roads and other infrastructure projects, and construction activities), as named in the CRA-3 report. Method: construction_project_activity_costing.

## Which workings the draft follows

Two workings workbooks were supplied: 06_input_costing_workings.xlsx (labelled input) and 07_output_costing_workings.xlsx (labelled output). They differ in {wd['total']} cells. The annexure links to an external file named Cost Audit Working 2016-17.xlsx, and its Part C2 figures equal the output workings (for example Civil Work direct employees cost 2,50,85,538.93). So the draft is rebuilt on the **output workings layout**. The input workings layout is rebuilt separately and kept for comparison. The CMA decides which workings are final.

## Activity group costing (output workings layout)

{stable("en")}

## Reconciliation

| Item | Amount ₹ |
|---|---:|
| Cost profit | {inr(rec['cost_profit'])} |
| Items not relating to costing (Control D231) | {inr(rec['reco_items_total'])} |
| Financial profit rebuilt | {inr(rec['financial_profit_rebuilt'])} |
| Profit before tax as per financial statements | {inr(rec['financial_profit_financial_statements'])} |
| Check | {inr(rec['check'])} |
| Company check in output workings, Costing L31 | {inr(rec['company_check_output_workings'])} |
| Annexure D2 financial profit | {inr(ann['d2']['financial_profit'])} |
| Annexure D2 check, D35 | {inr(ann['d2']['check'])} |
| Input workings cost profit, Costing J24 | {inr(ctx['cost_in']['totals']['margin'])} |
| Input workings check, Costing J31 | {inr(rec['input_workings_check'])} |

## Comparison

- Output workings Costing: {len(ctx['comparison'])} values compared, {mm_out} do not match.
- Input workings Costing (its own layout): {len(ctx['comparison_input'])} values compared, {mm_in} do not match.
- Annexure Part C2 and D1: {len(ctx['annex_cmp'])} values compared, {mm_an} do not match.

## Rules

{len(rules)} rules: {cnt}.

## Year labels

{ytab("en")}

## Missing inputs

""" + "\n".join(f"- {x[0]}: {x[2]}" for x in missing) + """

The CMA reviews every FAIL and REVIEW item before any approval. The agent does not sign or file anything.
"""
    gu = f"""# M V OMNI PROJECTS (INDIA) LIMITED, અમદાવાદ — પડતરનો મુસદ્દો

**CMAની તપાસ માટેનો મુસદ્દો. સહી કરી નથી, ફાઇલ કર્યો નથી, મોકલ્યો નથી.**

વર્ષ: **નક્કી થયું નથી**. નાણાકીય પત્રકો, WIP ફાઇલો, ગયા વર્ષના જોડાણનું પાનું અને બંને કાર્યપત્રકો 2016-17 કહે છે. પડતર ઓડિટ જોડાણ, નીતિ અને CRA-3 રિપોર્ટ 2017-18 કહે છે, અને જોડાણમાં 2017-18 અને 2016-17 બંને ખાનામાં એક જ આંકડા છે. કોઈ વર્ષ પસંદ કર્યું નથી. REVIEW M-YR-01 જુઓ.

ઉદ્યોગ: બાંધકામ / ઇન્ફ્રાસ્ટ્રક્ચર (રસ્તા અને અન્ય ઇન્ફ્રાસ્ટ્રક્ચર પ્રોજેક્ટ, અને બાંધકામની પ્રવૃત્તિઓ), જેમ CRA-3 રિપોર્ટમાં લખ્યું છે. પદ્ધતિ: construction_project_activity_costing.

## મુસદ્દો કયા કાર્યપત્રકને અનુસરે છે

બે કાર્યપત્રક મળ્યાં: 06_input_costing_workings.xlsx (input તરીકે આપેલું) અને 07_output_costing_workings.xlsx (output તરીકે આપેલું). બંનેમાં {wd['total']} ખાનાં અલગ છે. જોડાણ બહારની ફાઇલ Cost Audit Working 2016-17.xlsx સાથે જોડાયેલું છે, અને તેના Part C2ના આંકડા output કાર્યપત્રક જેટલા છે (દા.ત. સિવિલ કામનો સીધો કર્મચારી ખર્ચ 2,50,85,538.93). તેથી મુસદ્દો **output કાર્યપત્રકની રચના** પર ફરી ગણ્યો છે. Input કાર્યપત્રકની રચના અલગ ફરી ગણીને સરખામણી માટે રાખી છે. કયું કાર્યપત્રક અંતિમ છે તે CMA નક્કી કરે.

## પ્રવૃત્તિ જૂથ પ્રમાણે પડતર (output કાર્યપત્રકની રચના)

{stable("gu")}

## નફાનો મેળ

| બાબત | રકમ ₹ |
|---|---:|
| પડતરનો નફો | {inr(rec['cost_profit'])} |
| પડતરમાં ન ગણેલી બાબતો (Control D231) | {inr(rec['reco_items_total'])} |
| ફરી ગણેલો નાણાકીય નફો | {inr(rec['financial_profit_rebuilt'])} |
| નાણાકીય પત્રક પ્રમાણે કર પહેલાંનો નફો | {inr(rec['financial_profit_financial_statements'])} |
| તપાસ | {inr(rec['check'])} |
| Output કાર્યપત્રકની તપાસ, Costing L31 | {inr(rec['company_check_output_workings'])} |
| જોડાણ D2નો નાણાકીય નફો | {inr(ann['d2']['financial_profit'])} |
| જોડાણ D2ની તપાસ, D35 | {inr(ann['d2']['check'])} |
| Input કાર્યપત્રકનો પડતર નફો, Costing J24 | {inr(ctx['cost_in']['totals']['margin'])} |
| Input કાર્યપત્રકની તપાસ, Costing J31 | {inr(rec['input_workings_check'])} |

## સરખામણી

- Output કાર્યપત્રકનું Costing: {len(ctx['comparison'])} આંકડા સરખાવ્યા, {mm_out} મળતા નથી.
- Input કાર્યપત્રકનું Costing (તેની પોતાની રચના): {len(ctx['comparison_input'])} આંકડા સરખાવ્યા, {mm_in} મળતા નથી.
- જોડાણ Part C2 અને D1: {len(ctx['annex_cmp'])} આંકડા સરખાવ્યા, {mm_an} મળતા નથી.

## નિયમો

{len(rules)} નિયમ: {cnt}.

## વર્ષનાં લખાણ

{ytab("gu")}

## જે ઇનપુટ મળ્યા નથી

""" + "\n".join(f"- {x[1]}: {x[3]}" for x in missing) + """

મંજૂરી પહેલાં CMA દરેક FAIL અને REVIEW બાબત તપાસે. Agent સહી કરતો નથી કે ફાઇલ કરતો નથી.
"""
    open(os.path.join(out_dir, "09_draft_report_en.md"), "w", encoding="utf-8").write(en)
    open(os.path.join(out_dir, "09_draft_report_gu.md"), "w", encoding="utf-8").write(gu)

    en_l = ["# CMA review list — M V OMNI PROJECTS (INDIA) LIMITED (DRAFT)", "",
            "Draft for CMA review. Not signed, filed or sent. Differences are kept as they are; none was reconciled.", "",
            "| Rule | Status | Check | Expected | Actual | Difference | Note | Source |", "|---|---|---|---|---|---|---|---|"]
    gu_l = ["# CMA માટે તપાસની યાદી — M V OMNI PROJECTS (INDIA) LIMITED (મુસદ્દો)", "",
            "CMAની તપાસ માટેનો મુસદ્દો. સહી, ફાઇલ કે મોકલ્યું નથી. તફાવત જેમ છે તેમ રાખ્યા છે; કોઈ તફાવત મેળવ્યો નથી.", "",
            "| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | ખરેખર | તફાવત | નોંધ | સ્ત્રોત |", "|---|---|---|---|---|---|---|---|"]
    for r in bad:
        def v(x):
            if isinstance(x, (int, float)):
                return inr(x)
            return _clean(x) if x is not None else "-"
        vals = [v(r["expected"]), v(r["actual"]), v(r["difference"]) if r["difference"] is not None else "-"]
        en_l.append(f"| {r['id']} | {r['status']} | {_clean(r['check_en'])} | {vals[0]} | {vals[1]} | {vals[2]} | {_clean(r['note_en'])} | {_clean(r['source'])} |")
        gu_l.append(f"| {r['id']} | {r['status']} | {_clean(r['check_gu'])} | {vals[0]} | {vals[1]} | {vals[2]} | {_clean(r['note_gu'])} | {_clean(r['source'])} |")
    en_l += ["", "## Missing inputs", ""] + [f"- {x[0]}: {x[2]}" for x in missing]
    gu_l += ["", "## જે ઇનપુટ મળ્યા નથી", ""] + [f"- {x[1]}: {x[3]}" for x in missing]
    open(os.path.join(out_dir, "10_cma_review_list_en.md"), "w", encoding="utf-8").write("\n".join(en_l) + "\n")
    open(os.path.join(out_dir, "10_cma_review_list_gu.md"), "w", encoding="utf-8").write("\n".join(gu_l) + "\n")


def _write_mapping_short(out_dir, m):
    rows = [{"file": name, "role": m["file_roles"].get(k, ""), "key": k} for k, name in m["files"].items()]
    write_csv(os.path.join(out_dir, "11_input_output_mapping.csv"), rows, ["file", "role", "key"])
    en = ["# M V OMNI PROJECTS (INDIA) LIMITED — input to output mapping (short)", "",
          "Draft for CMA review. The full mapping is in mv_omni_input_output_mapping_en.md.", "", "| File | Role |", "|---|---|"]
    gu = ["# M V OMNI PROJECTS (INDIA) LIMITED — inputથી outputનું મેપિંગ (ટૂંકું)", "",
          "CMAની તપાસ માટેનો મુસદ્દો. પૂરું મેપિંગ mv_omni_input_output_mapping_gu.mdમાં છે.", "", "| ફાઇલ | ભૂમિકા |", "|---|---|"]
    for r in rows:
        en.append(f"| {r['file']} | {r['role']} |")
        gu.append(f"| {r['file']} | {r['role']} |")
    open(os.path.join(out_dir, "11_input_output_mapping_en.md"), "w", encoding="utf-8").write("\n".join(en) + "\n")
    open(os.path.join(out_dir, "11_input_output_mapping_gu.md"), "w", encoding="utf-8").write("\n".join(gu) + "\n")
