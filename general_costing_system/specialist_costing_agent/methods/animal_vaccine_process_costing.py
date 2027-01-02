#!/usr/bin/env python3
"""Animal vaccine and biologicals process costing for HESTER BIOSCIENCES LIMITED.

DRAFT FOR CMA REVIEW. Not signed, filed or sent.

The method rebuilds the product cost statements (annexure Part B2) from the
workings in the same workbook (Working, Cost-Sheet, Control Sheet), by following
the formulas written in the Part B2, D1, D2, A4 and B1 cells and taking the
saved values of the working sheets. It then compares the rebuilt figures with
the figures saved in the output annexure. Nothing is invented: a formula that
cannot be followed is reported, not replaced.
"""
import csv, hashlib, json, os, re, subprocess, zipfile
from collections import Counter

import openpyxl
from openpyxl.utils import range_boundaries, get_column_letter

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


def inr(x, dec=2):
    if x is None or not isnum(x):
        return "-"
    neg = x < 0
    s = f"{abs(x):,.{dec}f}"
    ip, _, dp = s.partition(".")
    ip = ip.replace(",", "")
    if len(ip) > 3:
        head, tail = ip[:-3], ip[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        ip = ",".join(parts + [tail])
    return ("-" if neg else "") + ip + (("." + dp) if dp else "")


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


# ------------------------------------------------------------------ PDF text
NUM = re.compile(r"-?\d[\d,]*\.\d+|-?\d[\d,]*")


def pdf_text(path):
    return subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout


def pdf_pages(path):
    out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
    m = re.search(r"Pages:\s+(\d+)", out)
    return int(m.group(1)) if m else None


def _numbers_with_wrap(lines, i):
    line = lines[i]
    out = []
    for m in NUM.finditer(line):
        s = m.group(0)
        if i + 1 < len(lines):
            nxt = lines[i + 1]
            seg = nxt[m.start(): m.end() + 2]
            if seg.strip() and re.fullmatch(r"\s*\d\s*", seg) and not re.search(r"[A-Za-z]", nxt):
                s += seg.strip()
        out.append(float(s.replace(",", "")))
    return out


def _find(lines, label, start=0):
    for i in range(start, len(lines)):
        if label in lines[i]:
            return _numbers_with_wrap(lines, i)
    return []


def read_division_pdf(path):
    txt = pdf_text(path)
    lines = txt.split("\n")
    div = re.search(r"Business Division:\s*([A-Z]+)", txt)
    per = re.search(r"Period\s+([0-9.\-]+)", txt)
    def first(label):
        n = _find(lines, label)
        return n[0] if n else None
    def prev(label):
        n = _find(lines, label)
        return n[1] if len(n) > 1 else None
    return {
        "file": os.path.basename(path), "pages": pdf_pages(path),
        "division": div.group(1) if div else None, "period": per.group(1) if per else None,
        "revenue_from_operation": first("I Revenue from Operation"),
        "other_income": first("II Other Income"),
        "total_revenue": first("III Total Revenue"),
        "total_expenses": first("Total Expenses"),
        "profit_before_tax": first("IX Profit before tax"),
        "profit_after_tax": first("BALANCE CARRIED TO BALANCE SHEET"),
        "prev_total_revenue": prev("III Total Revenue"),
        "prev_profit_before_tax": prev("IX Profit before tax"),
        "company_name_found": "Hester Biosciences Limited" in txt,
    }


def doc_text(path):
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["soffice", "--headless", "--convert-to", "txt:Text", "--outdir", d, path],
                       capture_output=True, text=True, timeout=180)
        for n in os.listdir(d):
            if n.endswith(".txt"):
                raw = open(os.path.join(d, n), "rb").read()
                for enc in ("utf-8", "latin-1"):
                    try:
                        return raw.decode(enc)
                    except UnicodeDecodeError:
                        pass
    return ""


# ------------------------------------------------------------------ formula follower
CELL = re.compile(r"(?:(?:'([^']+)'|(\[\d+\])?([A-Za-z_][\w\.-]*))!)?\$?([A-Z]{1,3})\$?(\d+)(?::\$?([A-Z]{1,3})\$?(\d+))?")


class Follower:
    def __init__(self, wb_values, wb_formulas, leaf_sheets):
        self.v = wb_values
        self.f = wb_formulas
        self.leaf = set(leaf_sheets)
        self.names = set(wb_values.sheetnames)
        self.memo = {}
        self.problems = []
        self.external_used = []
        self.hardcoded = []

    def value(self, sheet, coord, stack=()):
        key = (sheet, coord)
        if key in self.memo:
            return self.memo[key]
        cached = self.v[sheet][coord].value
        fml = self.f[sheet][coord].value
        if key in stack or sheet in self.leaf or not (isinstance(fml, str) and fml.startswith("=")):
            res = num(cached) if isnum(cached) else cached
            self.memo[key] = res
            return res
        if "[1]" in fml:
            self.external_used.append({"sheet": sheet, "cell": coord, "formula": fml})
            res = num(cached) if isnum(cached) else cached
            self.memo[key] = res
            return res
        expr = fml[1:]

        def rep(m):
            if m.group(2):
                return repr(num(cached))
            sh = m.group(1) or m.group(3) or sheet
            if sh not in self.names:
                return m.group(0)
            if m.group(6):
                c1, r1, c2, r2 = range_boundaries(f"{m.group(4)}{m.group(5)}:{m.group(6)}{m.group(7)}")
                s = 0.0
                for rr in range(r1, r2 + 1):
                    for cc in range(c1, c2 + 1):
                        x = self.value(sh, f"{get_column_letter(cc)}{rr}", stack + (key,))
                        if isnum(x):
                            s += x
                return repr(s)
            x = self.value(sh, f"{m.group(4)}{m.group(5)}", stack + (key,))
            return repr(num(x))

        e = CELL.sub(rep, expr)
        e = e.replace("SUM(", "_sum(").replace("ROUND(", "round(").replace("ABS(", "abs(")
        e = e.replace("<>", "!=")
        e = re.sub(r"(?<![<>!=])=(?!=)", "==", e)

        def _sum(*a):
            t = 0.0
            for x in a:
                if isinstance(x, (list, tuple)):
                    t += sum(x)
                else:
                    t += num(x)
            return t
        try:
            res = eval(e, {"_sum": _sum, "round": round, "abs": abs, "IF": lambda a, b, c: b if a else c,
                           "IFERROR": lambda a, b: a})
        except Exception as ex:
            self.problems.append({"sheet": sheet, "cell": coord, "formula": fml, "error": str(ex)})
            res = None
        self.memo[key] = res
        return res


# ------------------------------------------------------------------ readers
def hash_check(data_dir):
    p = os.path.join(data_dir, "SHA256SUMS")
    res = []
    if not os.path.exists(p):
        return res
    for line in open(p, encoding="utf-8"):
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        name = name.strip()
        fp = os.path.join(data_dir, name)
        res.append({"file": name, "expected": h, "actual": sha256(fp) if os.path.exists(fp) else None})
    for r in res:
        r["ok"] = r["expected"] == r["actual"]
    return res


def error_cells(wb, fname):
    out = []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and re.fullmatch(r"#[A-Z0-9/\?!]+", c.value.strip()):
                    out.append({"file": fname, "sheet": ws.title, "cell": c.coordinate, "error": c.value})
    return out


def external_links(path):
    out = []
    with zipfile.ZipFile(path) as z:
        for n in z.namelist():
            if n.startswith("xl/externalLinks/_rels/"):
                t = z.read(n).decode("utf-8", "ignore")
                out += re.findall(r'Target="([^"]+)"', t)
    return out


def year_labels(books, files):
    out = []
    pat = re.compile(r"20\d\d\s*[-\u2013]\s*\d\d|\d\d[-./]\d\d[-./]20\d\d|\d\d[-.]\d\d[-.]\d\d|FY ?\d\d-\d\d")
    for key, wb in books.items():
        for ws in wb.worksheets:
            for row in ws.iter_rows():
                for c in row:
                    if isinstance(c.value, str) and pat.search(c.value) and len(c.value) < 200:
                        for y in pat.findall(c.value):
                            out.append({"file": files[key], "sheet": ws.title, "cell": c.coordinate, "label": y,
                                        "text": c.value.strip()[:120]})
    return out


def label_of(ws, row):
    for col in ("B", "C", "D", "H", "A"):
        v = ws[f"{col}{row}"].value
        if isinstance(v, str) and v.strip():
            return v.strip()
    return ""


# ------------------------------------------------------------------ company run
def run_company(company_id, profile, mapping, data_dir, out_dir, rules_module, rule_engine, knowledge_used, root):
    m = mapping
    cdir = profile["_dir"]
    data_dir = data_dir or os.path.join(cdir, profile["data_dir"])
    out_dir = out_dir or os.path.join(root, "outputs", company_id)
    os.makedirs(out_dir, exist_ok=True)
    files = m["files"]
    missing = [n for n in files.values() if not os.path.exists(os.path.join(data_dir, n))]

    wv = openpyxl.load_workbook(os.path.join(data_dir, files["workings"]), data_only=True)
    wf = openpyxl.load_workbook(os.path.join(data_dir, files["workings"]), data_only=False)
    fol = Follower(wv, wf, m["leaf_sheets"])
    S = m["sheets"]

    # ---------------- PDFs
    pdfs = {}
    for key in ("lah_pdf", "backyard_pdf", "company_pdf", "poultry_pdf"):
        pdfs[key] = read_division_pdf(os.path.join(data_dir, files[key]))
    ar_path = os.path.join(data_dir, files["annual_report"])
    ar_txt = pdf_text(ar_path)
    ar_lines = ar_txt.split("\n")
    ar = {"pages": pdf_pages(ar_path)}
    i_pl = next((i for i, l in enumerate(ar_lines) if "Statement of Profit and Loss" in l), 0)
    def ar_first(label, start):
        for i in range(start, len(ar_lines)):
            if label in ar_lines[i]:
                n = _numbers_with_wrap(ar_lines, i)
                return (n[0] if n else None), (n[1] if len(n) > 1 else None), i
        return None, None, None
    ar["revenue_from_operations"], ar["prev_revenue_from_operations"], _ = ar_first("Revenue from Operations", i_pl)
    ar["other_income"], _, _ = ar_first("Other Income", i_pl)
    ar["total_revenue"], ar["prev_total_revenue"], _ = ar_first("TOTAL REVENUE", i_pl)
    ar["profit_before_tax"], ar["prev_profit_before_tax"], _ = ar_first("PROFIT BEFORE TAX", i_pl)
    ar["excise_duty_line"], _, _ = ar_first("Excise Duty", i_pl)
    i_n27 = next((i for i, l in enumerate(ar_lines) if l.strip().startswith("27 Revenue from Operations")), 0)
    ar["other_operating_revenue"], _, _ = ar_first("Other Operating Revenue", i_n27)
    i_seg = next((i for i, l in enumerate(ar_lines) if "54 Segment Information" in l), 0)
    seg = []
    for i in range(i_seg, min(i_seg + 30, len(ar_lines))):
        if "Total Segment Revenue" in ar_lines[i]:
            seg = _numbers_with_wrap(ar_lines, i)
    ar["segment_total_revenue"] = seg[2] if len(seg) > 2 else None
    ar["signed_date_mentions"] = sorted(set(re.findall(r"Date\s*:\s*\d{1,2} \w+ 20\d\d", ar_txt)))[:6]

    cra_txt = doc_text(os.path.join(data_dir, files["cra3_doc"]))
    dm = re.search(r"Dated:\s*this\s*(.+?)\s*at", cra_txt)
    mm = re.search(r"M/\d+", cra_txt)
    cra = {"text_read": bool(cra_txt.strip()),
           "year_mentions": sorted(set(re.findall(r"20\d\d-\d\d", cra_txt))),
           "dated": dm.group(1) if dm else None,
           "product": "PHARMACEUTICAL" if "PHARMACEUTICAL" in cra_txt else None,
           "membership": mm.group(0) if mm else None,
           "part_c_note": "manufacturing unit only" in cra_txt}

    pol = openpyxl.load_workbook(os.path.join(data_dir, files["policy"]), data_only=True)
    policy = {}
    for ws in pol.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and re.search(r"20\d\d-\d\d", c.value):
                    policy.setdefault(ws.title.strip(), []).append(f"{c.coordinate}: {c.value.strip()}")
    a1 = pol[pol.sheetnames[0]]
    a2 = pol[pol.sheetnames[1]]
    policy_dates = {"board_approval": a1["C57"].value, "year": a1["B2"].value, "signing": a2["C57"].value,
                    "member_signing": a2["C41"].value, "membership_no": a2["C37"].value, "product_ceta": a2["C45"].value}

    inc = openpyxl.load_workbook(os.path.join(data_dir, files["income_reco"]), data_only=True)
    incf = openpyxl.load_workbook(os.path.join(data_dir, files["income_reco"]), data_only=False)
    iws = inc[inc.sheetnames[0]]
    income = {k: iws[c].value for k, c in m["income_reco_cells"].items()}
    income["title"] = iws["D2"].value
    income["cells"] = []
    for row in iws.iter_rows():
        for c in row:
            if c.value is not None:
                fv = incf[inc.sheetnames[0]][c.coordinate].value
                income["cells"].append({"cell": c.coordinate, "value": c.value, "formula": fv if isinstance(fv, str) and fv.startswith("=") else ""})
    # income reconciliation formulas are simple; evaluate with cached values
    def inc_eval(coord):
        f = incf[inc.sheetnames[0]][coord].value
        if not (isinstance(f, str) and f.startswith("=")):
            return iws[coord].value
        e = f[1:]
        e = CELL.sub(lambda mm_: repr(num(iws[mm_.group(4) + mm_.group(5)].value)) if not (mm_.group(1) or mm_.group(3)) else "0", e)
        try:
            return eval(e, {})
        except Exception:
            return None
    for k, c in m["income_reco_cells"].items():
        income[k + "_recomputed"] = inc_eval(c)

    # ---------------- control sheet
    cs = wv[S["control"]]
    cc = m["control"]["columns"]
    control_rows = []
    for r in range(m["control"]["rows"]["first"], m["control"]["rows"]["last"] + 1):
        d = {"row": r, "gl": cs[f"B{r}"].value, "label": (str(cs[f"D{r}"].value or "")).strip()}
        for k, col in cc.items():
            d[k] = cs[f"{col}{r}"].value
        control_rows.append(d)
    def crow(r):
        return {k: cs[f"{col}{r}"].value for k, col in cc.items()}
    control = {"rows": control_rows}
    for k, r in m["control"]["rows"].items():
        if isinstance(r, int) and k not in ("first", "last"):
            control[k] = crow(r)
    split_bad, alloc_bad = [], []
    csf = wf[S["control"]]
    control["check_rows_split"] = 0
    control["check_rows_alloc"] = 0
    for d in control_rows:
        fm = csf[f"M{d['row']}"].value
        fa = csf[f"AV{d['row']}"].value
        d["m_formula"] = fm if isinstance(fm, str) else ""
        split_row = isinstance(fm, str) and fm.replace(" ", "").startswith(f"=H{d['row']}-I{d['row']}")
        alloc_row = isinstance(fa, str) and fa.replace(" ", "").startswith(f"=M{d['row']}-SUM(N{d['row']}")
        if not split_row and not alloc_row:
            continue
        if split_row:
            control["check_rows_split"] += 1
        else:
            d["balance"] = None
        if alloc_row:
            control["check_rows_alloc"] += 1
        else:
            d["check_zero"] = None
        if split_row and (isnum(d["balance"]) or isnum(d["total"])):
            lhs = num(d["balance"])
            rhs = num(d["total"]) - num(d["not_considered"]) - num(d["trading_poultry"]) - num(d["trading_lah"]) - num(d["direct"])
            if abs(lhs - rhs) > 0.01:
                split_bad.append({"row": d["row"], "label": d["label"], "balance": lhs, "computed": rhs, "difference": lhs - rhs})
        av = d["check_zero"]
        if alloc_row and isnum(av) and abs(av) > 0.01:
            alloc_bad.append({"row": d["row"], "label": d["label"], "check_zero": av})
    control["split_bad"] = split_bad
    control["alloc_bad"] = alloc_bad

    tb_check = []
    for div in ("poultry", "lah", "backyard"):
        ws = wv[m["control"]["division_sheets"][div]]
        bad = 0; n = 0
        for r in range(2, ws.max_row + 1):
            q = ws[f"Q{r}"].value
            if isnum(q):
                n += 1
                if abs(q) > 0.01:
                    bad += 1
        tb_check.append({"division": div, "sheet": ws.title, "rows_checked": n, "nonzero_control": bad})
    control["division_tb_checks"] = tb_check

    # ---------------- product cost statements rebuilt
    products = []
    comparison = []
    for p in m["products"]:
        ws = wv[p["sheet"]]
        wsf = wf[p["sheet"]]
        lines = []
        qr = p["qty_row"]
        qty = {}
        for col, name in (("C", "production"), ("D", "purchased"), ("E", "stock_adjustment"), ("F", "captive"), ("G", "other_adjustments"), ("H", "quantity_sold")):
            qty[name] = {"rebuilt": fol.value(p["sheet"], f"{col}{qr}"), "annexure": ws[f"{col}{qr}"].value,
                         "formula": wsf[f"{col}{qr}"].value}
        for r in range(p["first_line"], p["rows"]["margin"] + 1):
            sr = ws[f"A{r}"].value
            lab = ws[f"B{r}"].value
            if sr is None or not isinstance(lab, str):
                continue
            reb = fol.value(p["sheet"], f"E{r}")
            ann = ws[f"E{r}"].value
            fml = wsf[f"E{r}"].value
            lines.append({"sr": sr, "label": lab.strip(), "rebuilt": reb, "annexure": ann,
                          "formula": fml if isinstance(fml, str) else "", "rate_annexure": ws[f"F{r}"].value})
        for ln in lines:
            a = ln["annexure"]
            blank = a is None and (ln["rebuilt"] is None or ln["rebuilt"] == "")
            diff = None if not isnum(ln["rebuilt"]) else num(ln["rebuilt"]) - num(a)
            ok = blank or (diff is not None and abs(diff) <= TOL)
            if blank:
                diff = 0.0
            comparison.append({"product": p["en"], "sheet": p["sheet"], "sr": ln["sr"], "line": ln["label"],
                               "rebuilt": ln["rebuilt"], "annexure": a, "difference": diff, "match": ok, "formula": ln["formula"]})
        for name, q in qty.items():
            blank = q["annexure"] is None and (q["rebuilt"] is None or q["rebuilt"] == "")
            diff = None if not isnum(q["rebuilt"]) else num(q["rebuilt"]) - num(q["annexure"])
            if blank:
                diff = 0.0
            comparison.append({"product": p["en"], "sheet": p["sheet"], "sr": "qty", "line": "Quantity: " + name,
                               "rebuilt": q["rebuilt"], "annexure": q["annexure"], "difference": diff,
                               "match": blank or (diff is not None and abs(diff) <= 0.001), "formula": q["formula"] if isinstance(q["formula"], str) else ""})
        rr = p["rows"]
        def lv(key):
            return fol.value(p["sheet"], f"E{rr[key]}")
        products.append({"key": p["key"], "en": p["en"], "gu": p["gu"], "sheet": p["sheet"], "audited": p["audited"],
                         "lines": lines, "quantities": qty,
                         "total_1_13": lv("total_1_13"), "cost_of_production": lv("cost_of_production"),
                         "cost_of_product_sold": lv("cost_of_product_sold"), "cost_of_sales": lv("cost_of_sales"),
                         "sales": lv("sales"), "margin": lv("margin"),
                         "annexure_margin": ws[f"E{rr['margin']}"].value, "annexure_sales": ws[f"E{rr['sales']}"].value,
                         "annexure_cost_of_sales": ws[f"E{rr['cost_of_sales']}"].value})

    annex_cmp = []
    for sheet, r1, r2, cols in ((S["d1"], 8, 20, "CDEFGHI"), (S["d2"], 8, 38, "DEF"), (S["a4"], 8, 75, "DEFGHIJ"), (S["b1"], 14, 57, "DEFGHIJLM")):
        ws = wv[sheet]; wsf = wf[sheet]
        for r in range(r1, r2 + 1):
            for col in cols:
                coord = f"{col}{r}"
                fml = wsf[coord].value
                saved = ws[coord].value
                if not (isinstance(fml, str) and fml.startswith("=")) or not isnum(saved):
                    continue
                reb = fol.value(sheet, coord)
                diff = None if not isnum(reb) else reb - saved
                annex_cmp.append({"sheet": sheet, "cell": coord, "formula": fml, "rebuilt": reb, "saved": saved,
                                  "difference": diff, "match": diff is not None and abs(diff) <= TOL})
    d1 = wv[S["d1"]]; d2 = wv[S["d2"]]
    d1v = {"rows": [], "total_sales": d1["C15"].value, "total_cost": d1["D15"].value, "total_margin": d1["E15"].value}
    for k, r in m["d1"]["rows"].items():
        d1v["rows"].append({"key": k, "product": d1[f"B{r}"].value, "sales": d1[f"C{r}"].value, "cost_of_sales": d1[f"D{r}"].value,
                            "margin": d1[f"E{r}"].value, "prev_sales": d1[f"F{r}"].value, "prev_margin": d1[f"H{r}"].value})
    d2v = {"audited": d2[m["d2"]["audited"]].value, "unaudited": d2[m["d2"]["unaudited"]].value,
           "financial": d2[m["d2"]["financial"]].value, "control_check": d2[m["d2"]["control_check"]].value, "items": []}
    for r in range(m["d2"]["first"], m["d2"]["last"] + 1):
        v = d2[f"D{r}"].value
        lab = " ".join(str(d2[f"{c}{r}"].value).strip() for c in ("B", "C") if isinstance(d2[f"{c}{r}"].value, str))
        if isnum(v) or lab:
            fv = wf[S["d2"]][f"D{r}"].value
            d2v["items"].append({"row": r, "label": lab, "current": v, "previous": d2[f"E{r}"].value,
                                 "formula": fv if isinstance(fv, str) else ""})
    d2_reb = {"audited": fol.value(S["d2"], m["d2"]["audited"]), "unaudited": fol.value(S["d2"], m["d2"]["unaudited"]),
              "financial": fol.value(S["d2"], m["d2"]["financial"])}

    k_ = wv[S["cost_sheet"]]; kf = wf[S["cost_sheet"]]
    rc = m["cost_sheet_reco"]
    cost_reco = {key: k_[ref].value for key, ref in rc.items() if isinstance(ref, str)}
    cost_reco["items"] = []
    for r in range(rc["items_first"], rc["items_last"] + 1):
        lab = k_[f"H{r}"].value
        v = k_[f"M{r}"].value
        if lab is None and v is None:
            continue
        cost_reco["items"].append({"row": r, "label": str(lab or "").strip(), "amount": v,
                                   "formula": kf[f"M{r}"].value if isinstance(kf[f"M{r}"].value, str) else ""})
    cost_reco["rebuilt_financial"] = fol.value(S["cost_sheet"], rc["financial_profit"])
    cost_reco["lines"] = []
    for r in range(6, 46):
        lab = k_[f"H{r}"].value
        if isinstance(lab, str) and lab.strip():
            cost_reco["lines"].append({"row": r, "label": lab.strip(), "M": k_[f"M{r}"].value, "N": k_[f"N{r}"].value})

    a4 = wv[S["a4"]]
    a4v = {f"{c.coordinate}": c.value for row in a4.iter_rows() for c in row if c.value is not None and c.column <= 10}

    audited_margin = sum(num(p["margin"]) for p in products if p["audited"])
    unaudited_margin = sum(num(p["margin"]) for p in products if not p["audited"])
    cost_profit = audited_margin + unaudited_margin

    hashes = hash_check(data_dir)
    books = {"workings": wv, "policy": pol, "income_reco": inc}
    errors = error_cells(wv, files["workings"]) + error_cells(pol, files["policy"]) + error_cells(inc, files["income_reco"])
    links = external_links(os.path.join(data_dir, files["workings"]))
    # count formula cells that point to an external workbook, whether or not the follower visits them
    ext_cells = []
    for ws in wf.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and c.value.startswith("=") and re.search(r"\[\d+\]", c.value):
                    ext_cells.append({"sheet": ws.title, "cell": c.coordinate, "formula": c.value})
    years = year_labels(books, files)
    for key in ("lah_pdf", "backyard_pdf", "company_pdf", "poultry_pdf"):
        years.append({"file": files[key], "sheet": "", "cell": "", "label": pdfs[key]["period"] or "", "text": "Period " + str(pdfs[key]["period"])})
    years.append({"file": files["cra3_doc"], "sheet": "", "cell": "", "label": ", ".join(cra["year_mentions"]), "text": "CRA-3 year; dated " + str(cra["dated"])})

    ctx = {"mapping": m, "profile": profile, "pdfs": pdfs, "annual_report": ar, "cra": cra, "policy": policy, "policy_dates": policy_dates,
           "income": income, "control": control, "products": products, "comparison": comparison, "annex_cmp": annex_cmp,
           "d1": d1v, "d2": d2v, "d2_rebuilt": d2_reb, "cost_reco": cost_reco, "a4": a4v, "hashes": hashes, "errors": errors,
           "links": links, "years": years, "missing_files": missing, "follower_problems": fol.problems,
           "external_used": ext_cells, "audited_margin": audited_margin, "unaudited_margin": unaudited_margin,
           "cost_profit": cost_profit, "sheets": wv.sheetnames}
    rules = rule_engine.run_company_rules(rules_module, ctx)
    counts = Counter(r["status"] for r in rules)
    scope = Counter(r.get("scope", "company") for r in rules)

    src_rows = []
    for key, name in files.items():
        h = next((x for x in hashes if x["file"] == name), None)
        src_rows.append({"key": key, "file": name, "role": m["file_roles"].get(key, ""),
                         "sha256": sha256(os.path.join(data_dir, name)) if os.path.exists(os.path.join(data_dir, name)) else None,
                         "sha256_ok": h["ok"] if h else None})
    write_csv(os.path.join(out_dir, "01_source_files.csv"), src_rows, ["key", "file", "role", "sha256", "sha256_ok"])

    div_rows = []
    for key, d in pdfs.items():
        div_rows.append({"file": d["file"], "division": d["division"] or "(not named - whole company)", "period": d["period"],
                         **{x: d[x] for x in ("revenue_from_operation", "other_income", "total_revenue", "total_expenses", "profit_before_tax", "profit_after_tax")}})
    crow_out = [d for d in control_rows if any(isnum(d[x]) and d[x] != 0 for x in cc)]
    write_csv(os.path.join(out_dir, "02_control_sheet_division_allocation.csv"), crow_out, ["row", "gl", "label"] + list(cc.keys()))
    write_csv(os.path.join(out_dir, "02b_control_checks.csv"),
              [{"check": "Balance M = H - I - J - K - L", **x} for x in split_bad] +
              [{"check": "Control to be zero AV", "row": x["row"], "label": x["label"], "difference": x["check_zero"]} for x in alloc_bad],
              ["check", "row", "label", "balance", "computed", "difference"])
    write_csv(os.path.join(out_dir, "03_division_financials_from_pdfs.csv"), div_rows,
              ["file", "division", "period", "revenue_from_operation", "other_income", "total_revenue", "total_expenses", "profit_before_tax", "profit_after_tax"])

    plines = []
    for p in products:
        for ln in p["lines"]:
            plines.append({"product": p["en"], "sheet": p["sheet"], "sr": ln["sr"], "line": ln["label"], "rebuilt": ln["rebuilt"],
                           "annexure": ln["annexure"], "formula": ln["formula"]})
    write_csv(os.path.join(out_dir, "04_product_cost_statements_rebuilt.csv"), plines,
              ["product", "sheet", "sr", "line", "rebuilt", "annexure", "formula"])
    write_csv(os.path.join(out_dir, "04b_comparison_with_annexure_b2.csv"), comparison,
              ["product", "sheet", "sr", "line", "rebuilt", "annexure", "difference", "match", "formula"])
    write_csv(os.path.join(out_dir, "04c_comparison_annexure_d1_d2_a4_b1.csv"), annex_cmp,
              ["sheet", "cell", "formula", "rebuilt", "saved", "difference", "match"])
    summ = [{"product": p["en"], "audited": p["audited"], "quantity_sold": p["quantities"]["quantity_sold"]["annexure"],
             "cost_of_sales": p["cost_of_sales"], "net_sales": p["sales"], "margin": p["margin"],
             "margin_pct_of_sales": (num(p["margin"]) / num(p["sales"]) * 100) if num(p["sales"]) else None} for p in products]
    write_csv(os.path.join(out_dir, "05_product_margins.csv"), summ,
              ["product", "audited", "quantity_sold", "cost_of_sales", "net_sales", "margin", "margin_pct_of_sales"])

    rrows = [{"line": "Margin of audited products (Antigen, Inactivated, Live)", "amount": audited_margin, "source": "Part D2 D9 / Part D1 E15"},
             {"line": "Margin of un-audited product (Feed Additives)", "amount": unaudited_margin, "source": "Part D2 D10"}]
    for it in d2v["items"]:
        if it["row"] in (9, 10, 37) or not isnum(it["current"]):
            continue
        rrows.append({"line": f"D2 row {it['row']}: {it['label']}", "amount": it["current"], "source": "Part D2"})
    rrows += [{"line": "Profit as per financial accounts (Part D2)", "amount": d2v["financial"], "source": "Part D2 D37"},
              {"line": "Profit as per financial records (Cost-Sheet)", "amount": cost_reco["financial_profit"], "source": "Cost-Sheet N76"},
              {"line": "Profit before tax as per Control Sheet (added manually from P&L)", "amount": control["pbt_as_per_pl"]["total"], "source": "Control Sheet H399"},
              {"line": "Profit before tax, annual report standalone", "amount": ar["profit_before_tax"], "source": files["annual_report"]},
              {"line": "Profit before tax, company divisional statements total", "amount": pdfs["company_pdf"]["profit_before_tax"], "source": files["company_pdf"]}]
    write_csv(os.path.join(out_dir, "06_reconciliation.csv"), rrows, ["line", "amount", "source"])
    write_csv(os.path.join(out_dir, "06b_cost_sheet_reconciliation_items.csv"), cost_reco["items"], ["row", "label", "amount", "formula"])

    write_csv(os.path.join(out_dir, "07_rule_results.csv"), rules,
              ["id", "scope", "group", "status", "check_en", "check_gu", "expected", "actual", "difference", "note_en", "note_gu", "source"])
    write_csv(os.path.join(out_dir, "07b_error_cells.csv"), errors, ["file", "sheet", "cell", "error"])
    write_csv(os.path.join(out_dir, "07c_year_labels.csv"), years, ["file", "sheet", "cell", "label", "text"])

    ku = knowledge_used(profile) if callable(knowledge_used) else knowledge_used
    ku_counts = {k: (len(v) if isinstance(v, (list, tuple, dict)) else v) for k, v in ku.items()} if isinstance(ku, dict) else ku
    result = {
        "company": profile["company_name"], "company_id": company_id, "status": "DRAFT FOR CMA REVIEW - not signed, not filed, not sent",
        "financial_year": profile["financial_year"], "method": profile["method"],
        "rule_counts": dict(counts), "rule_scope": dict(scope), "knowledge_used": ku_counts,
        "totals": {"margin": cost_profit, "audited_margin": audited_margin, "unaudited_margin": unaudited_margin},
        "product_margins": {p["en"]: p["margin"] for p in products},
        "reconciliation": {"financial_profit_rebuilt": cost_reco["rebuilt_financial"], "financial_profit_cost_sheet": cost_reco["financial_profit"],
                           "financial_profit_d2": d2v["financial"], "control_pbt": control["pbt"]["total"],
                           "control_pbt_as_per_pl": control["pbt_as_per_pl"]["total"], "annual_report_pbt": ar["profit_before_tax"],
                           "company_pdf_pbt": pdfs["company_pdf"]["profit_before_tax"],
                           "cost_sheet_control_check": cost_reco["control_check"], "d2_control_check": d2v["control_check"]},
        "control_differences": len(split_bad) + len(alloc_bad),
        "product_values_compared": len(comparison), "product_mismatches": sum(1 for c in comparison if not c["match"]),
        "annexure_values_compared": len(annex_cmp), "annexure_mismatches": sum(1 for c in annex_cmp if not c["match"]),
        "division_financials": pdfs, "annual_report": ar, "cra3": cra, "policy_dates": policy_dates, "income_reconciliation": {k: v for k, v in income.items() if k != "cells"},
        "d1": d1v, "d2": d2v, "cost_sheet_reconciliation": cost_reco,
        "external_links": links, "external_formula_cells": fol.external_used, "formula_problems": fol.problems,
        "error_cells": len(errors), "missing_files": missing, "rules": rules,
    }
    with open(os.path.join(out_dir, "08_costing_result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False, default=str)
    result["_out_dir"] = out_dir
    result["_ctx"] = ctx
    return result
