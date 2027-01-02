#!/usr/bin/env python3
"""Textile division process costing for ARVIND LIMITED, 2017-18 (DRAFT FOR CMA REVIEW).

Flow rebuilt from the supplied workings:
  division MIS sheets (Ankur, Denim, Shirting, TP, Intex, BW, Cotspin)
    -> Summary 1718 (division-wise CETA columns)
    -> CETA wise Summary-1718 (same CETA added across divisions)
    -> B2-MIS product cost statements and Part D1 profitability
    -> Part D2 profit reconciliation with Costing PNL.
Every formula in the workings workbook is evaluated again from the constant cells
(formula engine in _arvind_formula_engine.py) and compared with the saved value.
Inputs (FS / SAP TB, finance cost, indirect tax reconciliation, CETA quantities) are
compared with the annexure. Nothing is signed, filed or sent.
"""
import csv, hashlib, json, os, re, subprocess, zipfile
from collections import Counter

import openpyxl
from openpyxl.utils import get_column_letter as L, column_index_from_string as CI

import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("_arvind_formula_engine", os.path.join(os.path.dirname(os.path.abspath(__file__)), "_arvind_formula_engine.py"))
FE = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(FE)

TOL = 1.0


def num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def isnum(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def docx_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    xml = xml.replace("</w:p>", "\n")
    return re.sub(r"<[^>]+>", "", xml).replace("&amp;", "&")


def pdf_text(path, first=None, last=None):
    cmd = ["pdftotext", "-layout"]
    if first:
        cmd += ["-f", str(first), "-l", str(last)]
    return subprocess.run(cmd + [path, "-"], capture_output=True, text=True).stdout


def pdf_pages(path):
    out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
    m = re.search(r"Pages:\s+(\d+)", out)
    return int(m.group(1)) if m else None


def indian_to_float(s):
    return float(s.replace(",", ""))


def hash_check(data_dir):
    res = []
    p = os.path.join(data_dir, "SHA256SUMS")
    if not os.path.exists(p):
        return res
    for line in open(p, encoding="utf-8"):
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        name = name.strip()
        fp = os.path.join(data_dir, name)
        res.append({"file": name, "sha256": h, "ok": os.path.exists(fp) and sha256(fp) == h})
    return res


def run_company(company_id, profile, mapping, data_dir, out_dir, rules_module, rule_engine, knowledge_used, root):
    m = mapping
    cdir = profile["_dir"]
    data_dir = data_dir or os.path.join(cdir, profile["data_dir"])
    out_dir = out_dir or os.path.join(root, "outputs", company_id)
    os.makedirs(out_dir, exist_ok=True)
    files = m["files"]
    missing = [n for n in files.values() if not os.path.exists(os.path.join(data_dir, n))]
    P = lambda k: os.path.join(data_dir, files[k])

    hashes = hash_check(data_dir)
    src_rows = []
    for k, n in files.items():
        fp = os.path.join(data_dir, n)
        src_rows.append({"key": k, "file": n, "role": m["file_roles"].get(k, ""),
                         "sha256": sha256(fp) if os.path.exists(fp) else "",
                         "sha256_ok": next((h["ok"] for h in hashes if h["file"] == n), "")})
    write_csv(os.path.join(out_dir, "01_source_files.csv"), src_rows, ["key", "file", "role", "sha256", "sha256_ok"])

    # ---------------- workings: evaluate every formula again
    E = FE.Engine(P("workings"))
    wv, wf = E.wv, E.wf
    formula_rows = []
    errors = []
    ext_links = []
    try:
        ext_links = [l.file_link.Target for l in wf._external_links]
    except Exception:
        pass
    ext_used = []
    for s in wf.sheetnames:
        for row in wf[s].iter_rows():
            for c in row:
                f = c.value
                cv = wv[s][c.coordinate].value
                if isinstance(cv, str) and cv.startswith("#"):
                    errors.append({"file": files["workings"], "sheet": s, "cell": c.coordinate, "error": cv,
                                   "formula": f if isinstance(f, str) else ""})
                if not (isinstance(f, str) and f.startswith("=")):
                    continue
                if re.search(r"\[\d+\]", f):
                    ext_used.append({"sheet": s, "cell": c.coordinate, "formula": f, "saved": cv})
                    continue
                v = E.cell(s, c.column, c.row)
                if isnum(v) and isnum(cv):
                    d = v - cv
                    kind = "number"
                elif isnum(v) and cv is None:
                    d = v; kind = "number"
                elif v is None and isnum(cv):
                    d = -cv; kind = "number"
                else:
                    sv = "" if v is None else str(v).strip()
                    sc = "" if cv is None else str(cv).strip()
                    d = 0.0 if sv == sc else None
                    kind = "text_or_error"
                formula_rows.append({"sheet": s, "cell": c.coordinate, "formula": f[:160],
                                     "recomputed": v if not isinstance(v, tuple) else str(v), "saved": cv,
                                     "difference": d, "kind": kind,
                                     "match": (d is not None and abs(d) <= TOL)})
    for key in ("policy", "fs_tb", "finance_cost", "tax_reco", "ceta_qty"):
        wbv = openpyxl.load_workbook(P(key), data_only=True)
        wbf = openpyxl.load_workbook(P(key), data_only=False)
        for s in wbv.sheetnames:
            for row in wbv[s].iter_rows():
                for c in row:
                    if isinstance(c.value, str) and c.value.startswith("#"):
                        errors.append({"file": files[key], "sheet": s, "cell": c.coordinate, "error": c.value,
                                       "formula": str(wbf[s][c.coordinate].value)})
    other_links = {}
    for key in ("fs_tb", "finance_cost", "tax_reco", "ceta_qty", "policy"):
        try:
            wbf = openpyxl.load_workbook(P(key), data_only=False)
            other_links[key] = [l.file_link.Target for l in wbf._external_links]
        except Exception:
            other_links[key] = []

    n_formula = len(formula_rows)
    mism = [r for r in formula_rows if not r["match"]]
    numeric_mism = [r for r in mism if r["kind"] == "number" and r["difference"] is not None]
    tiny = [r for r in numeric_mism if abs(r["difference"]) < 0.01]
    write_csv(os.path.join(out_dir, "02_formula_recomputation.csv"), formula_rows,
              ["sheet", "cell", "formula", "recomputed", "saved", "difference", "kind", "match"])
    by_sheet = {}
    for r in formula_rows:
        d = by_sheet.setdefault(r["sheet"], {"sheet": r["sheet"], "formulas": 0, "matched": 0, "not_matched": 0})
        d["formulas"] += 1
        d["matched" if r["match"] else "not_matched"] += 1
    write_csv(os.path.join(out_dir, "02b_formula_recomputation_by_sheet.csv"), list(by_sheet.values()),
              ["sheet", "formulas", "matched", "not_matched"])

    def ev(sheet, coord):
        c = wf[sheet][coord]
        return E.cell(sheet, c.column, c.row)

    def saved(sheet, coord):
        return wv[sheet][coord].value

    # ---------------- division MIS -> Summary 1718 -> CETA summary
    S = m["sheets"]
    divisions = S["divisions"]
    div_rows = []
    for s in divisions:
        ws = wv[s]
        name = ws["B1"].value
        row = {"sheet": s, "division": str(name).strip() if name else s}
        for label, r in (("total_material_consumed", 29), ("cost_of_production", 57), ("cost_of_sales", 85),
                         ("net_sales_domestic", 87), ("net_sales_export", 88), ("margin", 91)):
            # total column: find the column headed like a total on row 2/3 is not reliable; use column X (Total) for process columns
            row[label] = None
        div_rows.append(row)
    # Division totals: column X holds the division total of the process columns (Spinning, Weaving, Processing, Trading)
    # Column C of each division MIS sheet is the division total used by Summary 1718 rows 118-124.
    summ = wv[S["summary"]]
    summary_div = {}
    for r in range(110, summ.max_row + 1):
        if isinstance(summ.cell(r, 2).value, str) and summ.cell(r, 3).value is not None and                 isinstance(wf[S["summary"]].cell(r, 3).value, str) and "-(MIS)" in wf[S["summary"]].cell(r, 3).value:
            f = wf[S["summary"]].cell(r, 3).value
            src = f.split("!")[0].lstrip("='").rstrip("'")
            summary_div[src] = {"label": summ.cell(r, 2).value, "cell": f"C{r}", "value": summ.cell(r, 3).value, "formula": f}
    for row in div_rows:
        ws = wv[row["sheet"]]
        row["total_column"] = "C"
        for label, r in (("total_material_consumed", 29), ("cost_of_production", 57), ("cost_of_sales", 85),
                         ("net_sales_domestic", 87), ("net_sales_export", 88), ("margin", 91)):
            row[label] = ws.cell(r, 3).value
            row[label + "_recomputed"] = ev(row["sheet"], f"C{r}")
        sd = summary_div.get(row["sheet"])
        row["summary_cell"] = f"Summary 1718!{sd['cell']}" if sd else ""
        row["summary_margin"] = sd["value"] if sd else None
        row["summary_formula"] = sd["formula"] if sd else ""
        row["summary_match"] = (sd is not None and abs(num(sd["value"]) - num(ws[sd["formula"].split("!")[1]].value)) <= TOL)
    write_csv(os.path.join(out_dir, "03_division_mis_totals.csv"), div_rows,
              ["sheet", "division", "total_column", "total_material_consumed", "cost_of_production", "cost_of_sales",
               "net_sales_domestic", "net_sales_export", "margin",
               "summary_cell", "summary_margin", "summary_formula", "summary_match"])

    # ---------------- Part D1 product profitability
    d1 = wv[S["d1"]]
    d1f = wf[S["d1"]]
    products = []
    for r in range(m["d1"]["first_row"], m["d1"]["last_row"] + 1):
        name = d1.cell(r, 2).value
        if name is None and d1.cell(r, 3).value is None:
            continue
        sales_s, cost_s, margin_s = d1[f"D{r}"].value, d1[f"E{r}"].value, d1[f"F{r}"].value
        sales_r, cost_r, margin_r = ev(S["d1"], f"D{r}"), ev(S["d1"], f"E{r}"), ev(S["d1"], f"F{r}")
        chk = d1[f"J{r}"].value
        products.append({
            "row": r, "sr": d1.cell(r, 1).value, "product": str(name or "").strip(), "ceta": d1.cell(r, 3).value,
            "sales_saved": sales_s, "cost_of_sales_saved": cost_s, "margin_saved": margin_s,
            "sales_rebuilt": sales_r, "cost_of_sales_rebuilt": cost_r, "margin_rebuilt": margin_r,
            "margin_formula": d1f[f"F{r}"].value, "cost_formula": d1f[f"E{r}"].value,
            "check_vs_b2_mis": chk,
            "previous_year_sales": d1[f"G{r}"].value, "previous_year_margin": d1[f"I{r}"].value,
        })
    cmp_rows = []
    for p in products:
        for fld in ("sales", "cost_of_sales", "margin"):
            sv, rv = p[fld + "_saved"], p[fld + "_rebuilt"]
            if sv is None and rv is None:
                continue
            d = num(rv) - num(sv)
            cmp_rows.append({"row": p["row"], "product": p["product"], "ceta": p["ceta"], "item": fld,
                             "annexure_d1": sv, "rebuilt": rv, "difference": d, "match": abs(d) <= TOL})
    write_csv(os.path.join(out_dir, "04_product_profitability_rebuilt.csv"), products,
              ["row", "sr", "product", "ceta", "sales_rebuilt", "cost_of_sales_rebuilt", "margin_rebuilt",
               "sales_saved", "cost_of_sales_saved", "margin_saved", "check_vs_b2_mis", "cost_formula",
               "previous_year_sales", "previous_year_margin"])
    write_csv(os.path.join(out_dir, "04b_comparison_with_annexure_d1.csv"), cmp_rows,
              ["row", "product", "ceta", "item", "annexure_d1", "rebuilt", "difference", "match"])
    d1_tot = {"sales": d1["D104"].value, "cost_of_sales": d1["E104"].value, "margin": d1["F104"].value,
              "sales_rebuilt": sum(num(p["sales_rebuilt"]) for p in products),
              "cost_of_sales_rebuilt": sum(num(p["cost_of_sales_rebuilt"]) for p in products),
              "margin_rebuilt": sum(num(p["margin_rebuilt"]) for p in products),
              "a4_sales_total": d1["D105"].value, "d2_audited": d1["F105"].value}

    # B2-MIS product cost statements: compare margin with D1 through column J
    b2_checks = []
    for p in products:
        f = p["check_vs_b2_mis"]
        if f is None:
            continue
        b2_checks.append({"row": p["row"], "product": p["product"], "ceta": p["ceta"], "b2_mis_minus_d1_margin": f,
                          "formula": d1f[f"J{p['row']}"].value, "match": abs(num(f)) <= TOL})
    write_csv(os.path.join(out_dir, "04c_comparison_d1_with_b2_mis.csv"), b2_checks,
              ["row", "product", "ceta", "b2_mis_minus_d1_margin", "formula", "match"])

    # ---------------- Part D2 reconciliation
    d2 = wv[S["d2"]]
    d2_items = []
    for r in range(8, 49):
        lab = " ".join(str(d2.cell(r, c).value).strip() for c in (2, 3) if d2.cell(r, c).value is not None)
        v = d2[f"D{r}"].value
        if lab or v is not None:
            d2_items.append({"row": r, "label": lab, "amount": v, "recomputed": ev(S["d2"], f"D{r}"),
                             "formula": str(wf[S["d2"]][f"D{r}"].value or "")})
    audited = d2["D9"].value
    unaudited = d2["D10"].value
    incomes = sum(num(d2[f"D{r}"].value) for r in range(13, 27))
    expenses = sum(num(d2[f"D{r}"].value) for r in range(29, 37))
    stock = d2["D39"].value
    fin = d2["D48"].value
    rebuilt_fin = num(audited) + num(unaudited) + incomes + expenses + num(stock)
    cpnl = wv[S["costing_pnl"]]
    pnl_pbt = cpnl["D7"].value
    reco = {
        "audited_margin": audited, "unaudited_margin": unaudited,
        "cost_profit": num(audited) + num(unaudited),
        "incomes_not_in_cost": incomes, "expenses_not_in_cost": expenses, "stock_valuation_difference": stock,
        "financial_profit_rebuilt": rebuilt_fin, "financial_profit_d2": fin,
        "financial_profit_control": d2["D49"].value, "d2_control_check": d2["D51"].value,
        "costing_pnl_pbt_lakhs": pnl_pbt, "costing_pnl_pbt": -num(pnl_pbt) * 1e5,
    }
    # SAP TB current year profit
    tb = openpyxl.load_workbook(P("fs_tb"), data_only=True)
    sap = tb["SAP TB"]
    sap_cur = 0.0; sap_n = 0; sap_bal = 0.0
    for r in range(5, sap.max_row + 1):
        amt = sap.cell(r, 4).value
        if isnum(amt):
            sap_bal += amt
            if str(sap.cell(r, 2).value) == "119000-CURRENT":
                sap_cur += amt; sap_n += 1
    reco["sap_tb_current_year_pl"] = -sap_cur
    reco["sap_tb_current_year_pl_rows"] = sap_n
    reco["sap_tb_sum_all"] = sap_bal
    reco["sap_tb_difference"] = reco["sap_tb_current_year_pl"] - num(fin)

    # PDF profit reconciliation
    pdf_txt = pdf_text(P("car_pdf"), 303, 305)
    pdf = {}
    for key, label in (("audited", "Profit (loss) for audited product or services"),
                       ("unaudited", "Profit (loss) for unaudited product or services"),
                       ("financial", "Profit (loss) as per financial accounts")):
        i = pdf_txt.find(label)
        if i >= 0:
            seg = pdf_txt[i:i + 400].split("\n")
            nums = []
            for line in seg[:3]:
                nums += re.findall(r"-?\d[\d,]{2,}", line.split(label)[-1] if label in line else line)
                if nums:
                    break
            pdf[key] = indian_to_float(nums[0]) if nums else None
    reco["pdf_audited"] = pdf.get("audited")
    reco["pdf_unaudited"] = pdf.get("unaudited")
    reco["pdf_financial"] = pdf.get("financial")

    rrows = [{"line": f"D2 row {it['row']}: {it['label']}", "amount": it["amount"], "recomputed": it["recomputed"], "source": "Part D2"} for it in d2_items]
    rrows += [
        {"line": "Cost profit, audited products", "amount": audited, "source": "Part D2 D9 = Part D1 F104"},
        {"line": "Cost profit, unaudited products", "amount": unaudited, "source": "Part D2 D10"},
        {"line": "Cost profit, audited + unaudited", "amount": reco["cost_profit"], "source": "D2 D9 + D10"},
        {"line": "Incomes not considered in cost accounts", "amount": incomes, "source": "Part D2 D13:D26"},
        {"line": "Expenses not considered in cost accounts (already signed)", "amount": expenses, "source": "Part D2 D29:D36"},
        {"line": "Stock valuation difference", "amount": stock, "source": "Part D2 D39"},
        {"line": "Financial profit rebuilt", "amount": rebuilt_fin, "source": "sum of the lines above"},
        {"line": "Financial profit as per Part D2", "amount": fin, "source": "Part D2 D48"},
        {"line": "Financial profit control (Costing PNL PBT)", "amount": d2["D49"].value, "source": "Part D2 D49 = -Costing PNL D7 x 10^5"},
        {"line": "Part D2 control check", "amount": d2["D51"].value, "source": "Part D2 D51"},
        {"line": "SAP TB Profit & Loss for the Year (119000-CURRENT), sign reversed", "amount": reco["sap_tb_current_year_pl"], "source": "01 SAP TB"},
        {"line": "Cost audit report PDF, profit as per financial accounts", "amount": reco["pdf_financial"], "source": "08 PDF page 303"},
    ]
    write_csv(os.path.join(out_dir, "05_reconciliation.csv"), rrows, ["line", "amount", "recomputed", "source"])

    # ---------------- inputs vs outputs
    checks = []
    def add(item, a_src, a, b_src, b, note=""):
        d = (num(b) - num(a)) if (a is not None and b is not None) else None
        checks.append({"check": item, "source_a": a_src, "value_a": a, "source_b": b_src, "value_b": b,
                       "difference_b_minus_a": d, "match": d is not None and abs(d) <= TOL, "note": note})

    tax = openpyxl.load_workbook(P("tax_reco"), data_only=True)["Sheet1"]
    d6 = wv[S["d6"]]
    add("Excise duty payable", "03 tax reco F18", tax["F18"].value, "D6 D22", d6["D22"].value)
    add("Excise duty paid", "03 tax reco F26", tax["F26"].value, "D6 D30", d6["D30"].value)
    add("Excise duty recovered", "03 tax reco F27", tax["F27"].value, "D6 D31", d6["D31"].value,
        "Input says recovered equals paid; D6 recovered is lower.")
    add("Service tax payable", "03 tax reco G18", tax["G18"].value, "D6 E22", d6["E22"].value)
    add("VAT/CST payable", "03 tax reco I18", tax["I18"].value, "D6 G22", d6["G22"].value)
    add("IGST paid", "03 tax reco J26", tax["J26"].value, "D6 J30", d6["J30"].value)
    add("CGST paid", "03 tax reco K26", tax["K26"].value, "D6 K30", d6["K30"].value)
    add("SGST paid", "03 tax reco L26", tax["L26"].value, "D6 L30", d6["L30"].value)
    add("Assessable value before GST", "03 tax reco D13", tax["D13"].value, "A4 F118 turnover as per excise", wv[S["a4"]]["F118"].value)
    add("Excise duty in D3 value addition", "D6 D31 recovered", d6["D31"].value, "D3 C11", wv[S["d3"]]["C11"].value)

    fc = openpyxl.load_workbook(P("finance_cost"), data_only=True)["FINANCE COST"]
    fc_total = fc["AF5"].value
    add("Finance cost for the year (lakhs)", "02 finance cost AF5", fc_total, "Costing PNL D1230", cpnl["D1230"].value)
    months = [fc.cell(5, c).value for c in (3, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24)]
    add("Finance cost, sum of 12 months (lakhs)", "02 finance cost monthly columns", sum(num(x) for x in months), "02 finance cost AF5", fc_total)
    add("Finance cost distributed in D3", "02 finance cost AF5 x 10^5", num(fc_total) * 1e5, "D3 C33", wv[S["d3"]]["C33"].value)

    bs = tb["BS"]
    d4 = wv[S["d4"]]
    add("Equity share capital", "01 BS BJ43", bs["BJ43"].value * 1e7, "D4 D9", d4["D9"].value, "D4 is rounded.")
    add("Other equity", "01 BS BJ44", bs["BJ44"].value * 1e7, "D4 D10", d4["D10"].value, "D4 is rounded.")
    add("Long term borrowings", "01 BS BJ53", bs["BJ53"].value * 1e7, "D4 D11", d4["D11"].value, "D4 is rounded.")
    add("Current assets", "01 BS BJ36", bs["BJ36"].value * 1e7, "D4 D14", d4["D14"].value, "D4 is rounded.")
    add("Current liabilities", "01 BS BJ73", bs["BJ73"].value * 1e7, "D4 D15", d4["D15"].value, "D4 is rounded.")
    add("Net worth / total equity", "01 BS BJ46", bs["BJ46"].value * 1e7, "D4 D18", d4["D18"].value, "D4 is rounded.")
    add("Balance sheet balances", "01 BS BJ38 total assets", bs["BJ38"].value, "01 BS BJ75 total equity and liabilities", bs["BJ75"].value)

    cq = openpyxl.load_workbook(P("ceta_qty"), data_only=True)["Sheet1"]
    qty_rows = []
    groups = [("Denim (fabrics merged)", "A", "B", 3, 18, "B39", "B40", "B41", "Denim-(MIS)", "BF1"),
              ("Intex", "D", "E", 3, 12, "E39", "E40", "E41", "Intex-(MIS)", "V1"),
              ("Denim (yarn merged)", "G", "H", 3, 5, "H39", "H40", "H41", "Denim-(MIS)", "BE1"),
              ("Cotspin", "J", "K", 3, 5, "K39", "K40", "K41", "Cotspin-(MIS)", "AH1"),
              ("Shirting", "M", "N", 3, 38, "N39", "N40", "N41", "Shirting-(MIS)", "CE1")]
    for gname, cc, qc, r1, r2, tot, merged, prod, ms, mc in groups:
        s = sum(num(cq[f"{qc}{r}"].value) for r in range(r1, r2 + 1))
        add(f"CETA quantity total, {gname}", f"04 sum {qc}{r1}:{qc}{r2}", s, f"04 {tot}", cq[tot].value)
        mv = wv[ms][mc].value
        add(f"Produced quantity, {gname}", f"04 {prod}", cq[prod].value, f"07 {ms}!{mc}", mv)
        for r in range(r1, r2 + 1):
            if cq[f"{cc}{r}"].value is not None:
                qty_rows.append({"group": gname, "row": r, "ceta": cq[f"{cc}{r}"].value, "qty": cq[f"{qc}{r}"].value,
                                 "merged_with": cq[merged].value})
    write_csv(os.path.join(out_dir, "06_input_checks.csv"), checks,
              ["check", "source_a", "value_a", "source_b", "value_b", "difference_b_minus_a", "match", "note"])
    write_csv(os.path.join(out_dir, "06b_ceta_quantities_merged.csv"), qty_rows, ["group", "row", "ceta", "qty", "merged_with"])

    # ---------------- year labels
    years = []
    books = [("workings", wv), ("policy", openpyxl.load_workbook(P("policy"), data_only=True)),
             ("finance_cost", openpyxl.load_workbook(P("finance_cost"), data_only=True)),
             ("fs_tb", tb)]
    for key, wb in books:
        for s in wb.sheetnames:
            ws = wb[s]
            for row in ws.iter_rows(max_row=min(ws.max_row, 20)):
                for c in row:
                    if isinstance(c.value, str) and re.search(r"20\d\d\s*-\s*\d\d|May'16|MARCH,?\s*2018|2017|2018", c.value):
                        years.append({"file": files[key], "sheet": s, "cell": c.coordinate, "text": c.value.strip()[:120]})
                    elif hasattr(c.value, "year") and not isinstance(c.value, str):
                        years.append({"file": files[key], "sheet": s, "cell": c.coordinate, "text": str(c.value)[:40]})
    cra = docx_text(P("cra3"))
    for mm in sorted(set(re.findall(r"\d{4}-\d\d|\d{1,2}(?:st|nd|rd|th) day of \w+, \d{4}", cra))):
        years.append({"file": files["cra3"], "sheet": "CRA-3", "cell": "", "text": mm})
    write_csv(os.path.join(out_dir, "07c_year_labels.csv"), years, ["file", "sheet", "cell", "text"])
    write_csv(os.path.join(out_dir, "07b_error_cells.csv"), errors, ["file", "sheet", "cell", "error", "formula"])

    pol = openpyxl.load_workbook(P("policy"), data_only=True)
    policy = {"year": pol["A1"]["B2"].value, "board": pol["A1"]["C57"].value, "membership": pol["A2"]["C37"].value,
              "signing": pol["A2"]["C59"].value, "cin": pol["A1"]["C9"].value}
    cra_info = {"dated": (re.search(r"Dated:\s*this\s*(.+?)\s*at", cra) or [None, None])[1],
                "membership": (re.search(r"M/\d+", cra) or [None])[0],
                "years": sorted(set(re.findall(r"20\d\d-\d\d", cra))),
                "products": "Textiles and Engineering Products" if "Textiles and Engineering Products" in cra else None}

    ctx = {
        "hashes": hashes, "missing_files": missing, "errors": errors, "links": ext_links, "external_used": ext_used,
        "other_links": other_links, "formula_rows": formula_rows, "n_formula": n_formula, "mism": mism,
        "numeric_mism": numeric_mism, "tiny": tiny, "engine_failures": E.failures,
        "products": products, "cmp_rows": cmp_rows, "b2_checks": b2_checks, "d1_tot": d1_tot,
        "reco": reco, "checks": checks, "years": years, "policy": policy, "cra": cra_info,
        "pdf_pages": pdf_pages(P("car_pdf")), "divisions": div_rows, "files": files,
        "d6": {"excise_paid": d6["D30"].value, "excise_recovered": d6["D31"].value, "excise_diff": d6["D32"].value},
        "tax_input": {"excise_paid": tax["F26"].value, "excise_recovered": tax["F27"].value},
        "ceta_header": wv[S["ceta_summary"]]["A1"].value, "summary_header": wv[S["summary"]]["A1"].value,
        "finance_header_e4": fc["E4"].value,
        "b2_year_label": wv[S["b2"]]["B15"].value,
    }
    rules = rules_module.run_rules(ctx)
    counts = Counter(r["status"] for r in rules)
    write_csv(os.path.join(out_dir, "07_rule_results.csv"), rules,
              ["id", "group", "status", "check_en", "check_gu", "expected", "actual", "difference", "note_en", "note_gu", "source"])

    ku = knowledge_used(profile) if callable(knowledge_used) else knowledge_used
    result = {
        "company": profile["company_name"], "company_id": company_id,
        "status": "DRAFT FOR CMA REVIEW - not signed, not filed, not sent",
        "financial_year": profile["financial_year"], "method": profile["method"], "industry": profile["industry"],
        "rule_counts": dict(counts), "knowledge_used": ku,
        "totals": {"margin": reco["cost_profit"], "audited_margin": audited, "unaudited_margin": unaudited},
        "reconciliation": reco,
        "formula_recomputation": {"formulas": n_formula, "not_matched": len(mism),
                                  "numeric_not_matched": len(numeric_mism), "numeric_not_matched_below_1_paisa": len(tiny),
                                  "by_sheet": by_sheet},
        "d1_comparison": {"values_compared": len(cmp_rows), "mismatches": sum(1 for c in cmp_rows if not c["match"])},
        "b2_mis_comparison": {"values_compared": len(b2_checks), "mismatches": sum(1 for c in b2_checks if not c["match"]),
                              "mismatch_rows": [c for c in b2_checks if not c["match"]]},
        "input_checks": checks, "error_cells": len(errors), "external_links": ext_links, "other_external_links": other_links,
        "policy": policy, "cra3": cra_info, "pdf_pages": ctx["pdf_pages"], "missing_files": missing,
        "rules": rules,
    }
    with open(os.path.join(out_dir, "08_costing_result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False, default=str)
    result["_out_dir"] = out_dir
    result["product_values_compared"] = len(cmp_rows)
    result["product_mismatches"] = sum(1 for c in cmp_rows if not c["match"])
    return result
