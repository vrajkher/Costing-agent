#!/usr/bin/env python3
"""Rule engine for ARVIND LIMITED, 2017-18 (DRAFT FOR CMA REVIEW)."""
from collections import Counter

TOL_RS = 1.0


def _r(rid, group, en, gu, source, status, expected=None, actual=None, diff=None, note_en="", note_gu=""):
    return {"id": rid, "group": group, "check_en": en, "check_gu": gu, "source": source, "status": status,
            "expected": expected, "actual": actual, "difference": diff, "note_en": note_en, "note_gu": note_gu}


def _n(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _eq(rid, group, en, gu, source, expected, actual, tol=TOL_RS, note_en="", note_gu="", fail_status="FAIL"):
    e, a = _n(expected), _n(actual)
    if e is None or a is None:
        return _r(rid, group, en, gu, source, "REVIEW", expected, actual, None, note_en or "Value missing.", note_gu or "આંકડો મળ્યો નથી.")
    d = a - e
    st = "PASS" if abs(d) <= tol else fail_status
    return _r(rid, group, en, gu, source, st, round(e, 4), round(a, 4), round(d, 4), note_en, note_gu)


def _chk(rid, group, checks, name, gu, fail_status="REVIEW"):
    c = next((x for x in checks if x["check"] == name), None)
    if c is None:
        return _r(rid, group, name, gu, "", "REVIEW", None, None, None, "Check not produced.", "તપાસ થઈ નથી.")
    return _eq(rid, group, name, gu, f"{c['source_a']} vs {c['source_b']}", c["value_a"], c["value_b"],
               note_en=c.get("note", ""), fail_status=fail_status)


def run_rules(ctx):
    out = []
    hs = ctx["hashes"]
    bad = [h["file"] for h in hs if not h["ok"]]
    out.append(_r("A-SRC-01", "Source files", "All source files match SHA256SUMS", "બધી સ્ત્રોત ફાઇલ SHA256SUMS સાથે મળે છે",
                  "data/company_source/SHA256SUMS", "PASS" if hs and not bad else "FAIL", len(hs), len(hs) - len(bad)))
    out.append(_r("A-SRC-02", "Source files", "All 9 mapped source files are present", "mappingમાંની 9 સ્ત્રોત ફાઇલ હાજર છે",
                  "mapping.json files", "PASS" if not ctx["missing_files"] else "FAIL", 9, 9 - len(ctx["missing_files"]), None,
                  ", ".join(ctx["missing_files"])))
    errs = ctx["errors"]
    ec = Counter((e["file"][:2], e["sheet"], e["error"]) for e in errs)
    txt = "; ".join(f"{f} {s} {e}: {n}" for (f, s, e), n in ec.items())
    out.append(_r("A-SRC-03", "Source files", "Excel error cells (#REF!, #N/A, #DIV/0!, #NAME?, #VALUE!) in the workbooks",
                  "વર્કબુકમાં Excelની ભૂલવાળાં ખાનાં (#REF!, #N/A, #DIV/0!, #NAME?, #VALUE!)",
                  "all workbooks", "PASS" if not errs else "REVIEW", 0, len(errs), None, txt, txt))
    links = ctx["links"]
    out.append(_r("A-SRC-04", "Source files", "External workbook links in the workings (linked files not supplied)",
                  "કાર્યપત્રકમાં બહારની વર્કબુકની લિંક (લિંક થયેલી ફાઇલ મળી નથી)",
                  "07 workings external links", "REVIEW" if links else "PASS", 0, len(links), None,
                  "; ".join(links) + f"; formula cells using an external link: {len(ctx['external_used'])}",
                  "; ".join(links)))
    ol = {k: v for k, v in ctx["other_links"].items() if v}
    out.append(_r("A-SRC-05", "Source files", "External workbook links left in the input workbooks (cached values used)",
                  "ઇનપુટ વર્કબુકમાં રહેલી બહારની લિંક (સાચવેલા આંકડા વપરાયા)",
                  "input workbooks", "INFO", None, sum(len(v) for v in ol.values()), None,
                  "; ".join(f"{k}: {len(v)}" for k, v in ol.items()), ""))
    fails = ctx["engine_failures"]
    out.append(_r("A-SRC-06", "Source files", "Every formula could be evaluated by the formula engine",
                  "દરેક સૂત્ર ફરી ગણી શકાયું", "formula engine", "PASS" if not fails else "REVIEW", 0, len(fails), None,
                  "; ".join(f"{f[0]}!{f[1]}" for f in fails[:10])))

    # formula recomputation
    n = ctx["n_formula"]
    mism = ctx["mism"]
    material = [r for r in mism if r["kind"] == "number" and not (r["difference"] is not None and abs(r["difference"]) < 0.01)]
    errtxt = [r for r in mism if r["kind"] != "number"]
    out.append(_r("A-CAL-01", "Recomputation", "Every formula in the workings recomputed from constant cells equals the saved value (tolerance Rs 1)",
                  "કાર્યપત્રકનું દરેક સૂત્ર સ્થિર ખાનાંથી ફરી ગણતાં સાચવેલા આંકડા જેટલું આવે છે (મર્યાદા ₹1)",
                  "02_formula_recomputation.csv", "FAIL" if material else ("REVIEW" if errtxt else "PASS"), n, n - len(material) - len(errtxt), None,
                  "; ".join(x for x in [f"{len(mism) - len(material) - len(errtxt)} cells differ only by floating-point dust below Rs 0.01" if len(mism) - len(material) - len(errtxt) else "",
                  ("error-text cells where the recomputed error differs from the saved error: " + ", ".join(f"{r['sheet']}!{r['cell']} recomputed {r['recomputed']} saved {r['saved']}" for r in errtxt)) if errtxt else ""] if x),
                  ""))
    for sheet, rid in (("Summary 1718", "A-CAL-02"), ("CETA wise Summary-1718", "A-CAL-03"), ("B2-MIS", "A-CAL-04"),
                       ("D1", "A-CAL-05"), ("D2", "A-CAL-06"), ("Costing PNL", "A-CAL-07")):
        rows = [r for r in ctx["formula_rows"] if r["sheet"] == sheet]
        bad2 = [r for r in rows if not r["match"] and r["kind"] == "number" and not (r["difference"] is not None and abs(r["difference"]) < 0.01)]
        e2 = [r for r in rows if not r["match"] and r["kind"] != "number"]
        out.append(_r(rid, "Recomputation", f"Formulas on sheet {sheet} recomputed and equal the saved values",
                      f"{sheet} પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે",
                      f"07 workings, {sheet}", "FAIL" if bad2 else ("REVIEW" if e2 else ("PASS" if rows else "REVIEW")), len(rows), len(rows) - len(bad2) - len(e2), None,
                      ", ".join(f"{r['cell']} recomputed {r['recomputed']} saved {r['saved']}" for r in e2)))
    div_bad = []
    for d in ctx["divisions"]:
        for k in ("cost_of_sales", "margin"):
            a, b = d.get(k), d.get(k + "_recomputed")
            if a is not None and b is not None and abs(float(b) - float(a)) > TOL_RS:
                div_bad.append(d["sheet"])
    out.append(_r("A-CAL-08", "Recomputation", "Division MIS totals (cost of sales and margin) recomputed",
                  "વિભાગનાં MIS પત્રકનાં કુલ (વેચાણની પડતર અને માર્જિન) ફરી ગણ્યાં",
                  "03_division_mis_totals.csv", "PASS" if not div_bad else "FAIL", len(ctx["divisions"]), len(ctx["divisions"]) - len(set(div_bad)),
                  None, ", ".join(sorted(set(div_bad)))))
    sd_bad = [d["sheet"] for d in ctx["divisions"] if not d.get("summary_match")]
    out.append(_r("A-CAL-09", "Recomputation", "Division margin in Summary 1718 (rows 118-124) equals the division MIS margin",
                  "Summary 1718 (હરોળ 118-124)નો વિભાગ માર્જિન વિભાગના MIS માર્જિન જેટલો છે",
                  "Summary 1718 C118:C124", "PASS" if not sd_bad else "REVIEW", len(ctx["divisions"]), len(ctx["divisions"]) - len(sd_bad),
                  None, ", ".join(sd_bad)))

    # D1
    cmp_rows = ctx["cmp_rows"]
    bad3 = [c for c in cmp_rows if not c["match"]]
    out.append(_r("A-D1-01", "Part D1", "Rebuilt Part D1 sales, cost of sales and margin equal the annexure",
                  "ફરી બનાવેલ Part D1નું વેચાણ, વેચાણની પડતર અને માર્જિન જોડાણ જેટલાં છે",
                  "04b_comparison_with_annexure_d1.csv", "PASS" if not bad3 else "FAIL", len(cmp_rows), len(cmp_rows) - len(bad3)))
    t = ctx["d1_tot"]
    out.append(_eq("A-D1-02", "Part D1", "Sum of rebuilt product margins equals Part D1 total margin",
                   "ફરી ગણેલા ઉત્પાદન માર્જિનનો સરવાળો Part D1ના કુલ માર્જિન જેટલો છે", "Part D1 F104", t["margin"], t["margin_rebuilt"]))
    out.append(_eq("A-D1-03", "Part D1", "Part D1 total sales equals Part A4 total net operational revenue",
                   "Part D1નું કુલ વેચાણ Part A4ની કુલ ચોખ્ખી કામગીરી આવક જેટલું છે", "Part D1 D104 vs D105", t["sales"], t["a4_sales_total"]))
    out.append(_eq("A-D1-04", "Part D1", "Part D1 total margin equals Part D2 audited cost profit",
                   "Part D1નો કુલ માર્જિન Part D2ના ઓડિટ થયેલા પડતર નફા જેટલો છે", "Part D1 F105 vs D2 D9", t["margin"], t["d2_audited"]))
    b2bad = [c for c in ctx["b2_checks"] if not c["match"]]
    out.append(_r("A-D1-05", "Part D1", "Part D1 margin equals the B2-MIS product cost statement margin (column J check)",
                  "Part D1નો માર્જિન B2-MIS ઉત્પાદન પડતર પત્રકના માર્જિન જેટલો છે (ખાનું J)",
                  "04c_comparison_d1_with_b2_mis.csv", "PASS" if not b2bad else "REVIEW", len(ctx["b2_checks"]), len(ctx["b2_checks"]) - len(b2bad), None,
                  "; ".join(f"D1 row {c['row']} CETA {c['ceta']}: {c['b2_mis_minus_d1_margin']:.2f}" for c in b2bad),
                  "; ".join(f"D1 હરોળ {c['row']} CETA {c['ceta']}: {c['b2_mis_minus_d1_margin']:.2f}" for c in b2bad)))
    zeroed = [p for p in ctx["products"] if isinstance(p["cost_formula"], str) and p["cost_formula"].replace(" ", "").endswith("*0")]
    out.append(_r("A-D1-06", "Part D1", "Part D1 cost of sales formulas multiplied by zero",
                  "Part D1માં વેચાણની પડતરનાં સૂત્રો શૂન્ય વડે ગુણેલાં છે",
                  "Part D1 column E", "REVIEW" if zeroed else "PASS", 0, len(zeroed), None,
                  "; ".join(f"E{p['row']} CETA {p['ceta']}" for p in zeroed) + "; rows 100 and 101 show the same cost under CETA 53092990 and 53092910" if zeroed else "",
                  ""))
    sr = [p["sr"] for p in ctx["products"] if isinstance(p["sr"], int)]
    dup = [k for k, v in Counter(sr).items() if v > 1]
    out.append(_r("A-D1-07", "Part D1", "Serial numbers in Part D1 are unique",
                  "Part D1ના ક્રમાંક અલગ અલગ છે", "Part D1 column A", "INFO" if dup else "PASS", None, len(dup), None,
                  f"serial numbers repeated: {sorted(dup)}" if dup else ""))

    # D2
    rc = ctx["reco"]
    out.append(_eq("A-D2-01", "Part D2", "Financial profit rebuilt from D2 lines equals Part D2 financial profit",
                   "D2ની લીટીઓ પરથી ફરી ગણેલો નાણાકીય નફો Part D2ના નાણાકીય નફા જેટલો છે", "Part D2 D48", rc["financial_profit_d2"], rc["financial_profit_rebuilt"]))
    out.append(_eq("A-D2-02", "Part D2", "Part D2 control check is zero",
                   "Part D2ની તપાસ શૂન્ય છે", "Part D2 D51", 0, rc["d2_control_check"], tol=0.005, fail_status="REVIEW",
                   note_en="Difference of a few paise is kept for CMA review."))
    out.append(_eq("A-D2-03", "Part D2", "Costing PNL profit before tax equals Part D2 financial profit",
                   "Costing PNLનો કર પહેલાંનો નફો Part D2ના નાણાકીય નફા જેટલો છે", "Costing PNL D7 vs D2 D48", rc["financial_profit_d2"], rc["costing_pnl_pbt"], fail_status="REVIEW"))
    out.append(_eq("A-D2-04", "Part D2", "Cost audit report PDF audited cost profit equals Part D2",
                   "કોસ્ટ ઓડિટ રિપોર્ટ PDFનો ઓડિટ થયેલો પડતર નફો Part D2 જેટલો છે", "08 PDF page 303 vs D2 D9", rc["audited_margin"], rc["pdf_audited"]))
    out.append(_eq("A-D2-05", "Part D2", "Cost audit report PDF unaudited cost profit equals Part D2",
                   "કોસ્ટ ઓડિટ રિપોર્ટ PDFનો ઓડિટ ન થયેલો પડતર નફો Part D2 જેટલો છે", "08 PDF page 303 vs D2 D10", rc["unaudited_margin"], rc["pdf_unaudited"]))
    out.append(_eq("A-D2-06", "Part D2", "Cost audit report PDF financial profit equals Part D2",
                   "કોસ્ટ ઓડિટ રિપોર્ટ PDFનો નાણાકીય નફો Part D2 જેટલો છે", "08 PDF page 303 vs D2 D48", rc["financial_profit_d2"], rc["pdf_financial"]))
    out.append(_eq("A-D2-07", "Part D2", "SAP TB 'Profit & Loss for the Year' (119000-CURRENT) equals Part D2 financial profit",
                   "SAP TBનો 'Profit & Loss for the Year' (119000-CURRENT) Part D2ના નાણાકીય નફા જેટલો છે",
                   "01 SAP TB vs D2 D48", rc["financial_profit_d2"], rc["sap_tb_current_year_pl"], fail_status="REVIEW",
                   note_en="The SAP TB balance is not described further in the given files. The difference is kept for CMA review."))
    out.append(_eq("A-D2-08", "Part D2", "SAP TB balances to zero", "SAP TBનો સરવાળો શૂન્ય છે", "01 SAP TB column D", 0, rc["sap_tb_sum_all"], tol=1.0))

    # inputs
    ck = ctx["checks"]
    out.append(_chk("A-IN-01", "Inputs", ck, "Excise duty payable", "ચૂકવવાપાત્ર એક્સાઇઝ ડ્યુટી"))
    out.append(_chk("A-IN-02", "Inputs", ck, "Excise duty paid", "ચૂકવેલી એક્સાઇઝ ડ્યુટી"))
    out.append(_chk("A-IN-03", "Inputs", ck, "Excise duty recovered", "વસૂલ કરેલી એક્સાઇઝ ડ્યુટી"))
    out.append(_chk("A-IN-04", "Inputs", ck, "Service tax payable", "ચૂકવવાપાત્ર સર્વિસ ટેક્સ"))
    out.append(_chk("A-IN-05", "Inputs", ck, "VAT/CST payable", "ચૂકવવાપાત્ર VAT/CST"))
    out.append(_chk("A-IN-06", "Inputs", ck, "IGST paid", "ચૂકવેલો IGST"))
    out.append(_chk("A-IN-07", "Inputs", ck, "CGST paid", "ચૂકવેલો CGST"))
    out.append(_chk("A-IN-08", "Inputs", ck, "SGST paid", "ચૂકવેલો SGST"))
    out.append(_chk("A-IN-09", "Inputs", ck, "Assessable value before GST", "GST પહેલાંનું કરપાત્ર મૂલ્ય"))
    out.append(_chk("A-IN-10", "Inputs", ck, "Excise duty in D3 value addition", "D3 મૂલ્ય વૃદ્ધિમાં એક્સાઇઝ ડ્યુટી"))
    out.append(_chk("A-IN-11", "Inputs", ck, "Finance cost for the year (lakhs)", "વર્ષનો નાણાકીય ખર્ચ (લાખમાં)", fail_status="FAIL"))
    out.append(_chk("A-IN-12", "Inputs", ck, "Finance cost, sum of 12 months (lakhs)", "12 મહિનાના નાણાકીય ખર્ચનો સરવાળો (લાખમાં)", fail_status="FAIL"))
    out.append(_chk("A-IN-13", "Inputs", ck, "Finance cost distributed in D3", "D3માં વહેંચાયેલો નાણાકીય ખર્ચ"))
    for i, nm, gu in ((14, "Equity share capital", "ઇક્વિટી શેર મૂડી"), (15, "Other equity", "અન્ય ઇક્વિટી"),
                      (16, "Long term borrowings", "લાંબા ગાળાની ઉછીની રકમ"), (17, "Current assets", "ચાલુ મિલકતો"),
                      (18, "Current liabilities", "ચાલુ જવાબદારીઓ"), (19, "Net worth / total equity", "નેટ વર્થ / કુલ ઇક્વિટી")):
        c = next((x for x in ck if x["check"] == nm), None)
        if c is None:
            continue
        d = c["difference_b_minus_a"]
        st = "PASS" if d is not None and abs(d) <= 100000 else "REVIEW"
        out.append(_r(f"A-IN-{i}", "Inputs", f"{nm}: standalone balance sheet (Rs crore x 10^7) equals Part D4 within rounding of Rs 1 lakh",
                      f"{gu}: સ્ટેન્ડઅલોન બેલેન્સ શીટ Part D4 સાથે ₹1 લાખના રાઉન્ડિંગ સુધી મળે છે",
                      f"{c['source_a']} vs {c['source_b']}", st, c["value_a"], c["value_b"], d, "Part D4 figures are rounded.", ""))
    out.append(_chk("A-IN-20", "Inputs", ck, "Balance sheet balances", "બેલેન્સ શીટનો મેળ", fail_status="FAIL"))
    for c in ck:
        if c["check"].startswith("CETA quantity total") or c["check"].startswith("Produced quantity"):
            rid = "A-QTY-%02d" % (1 + sum(1 for r in out if r["id"].startswith("A-QTY-")))
            out.append(_eq(rid, "Inputs", c["check"], "CETA જથ્થાની તપાસ: " + c["check"], f"{c['source_a']} vs {c['source_b']}",
                           c["value_a"], c["value_b"], tol=1.0, fail_status="REVIEW"))

    # years and identity
    out.append(_r("A-YR-01", "Year labels", "CETA wise Summary-1718 and Summary 1718 headers say 'Arvind Ltd. 2016-17'",
                  "CETA wise Summary-1718 અને Summary 1718 પર 'Arvind Ltd. 2016-17' લખેલું છે",
                  "CETA wise Summary-1718 A1, Summary 1718 A1",
                  "REVIEW" if "2016-17" in str(ctx["ceta_header"]) or "2016-17" in str(ctx["summary_header"]) else "PASS",
                  "2017-18", f"{ctx['ceta_header']} / {ctx['summary_header']}", None,
                  "Sheet names say 1718. The header year conflicts and is kept for CMA review."))
    out.append(_r("A-YR-02", "Year labels", "Finance cost input column E4 is headed \"Upto May'16\"",
                  "Finance cost ઇનપુટના E4 ખાના પર \"Upto May'16\" લખેલું છે",
                  "02 finance cost E4", "REVIEW" if "16" in str(ctx["finance_header_e4"]) else "PASS", "Upto May-17", ctx["finance_header_e4"], None,
                  "Other cumulative columns say 17 or 18. Kept for CMA review."))
    out.append(_r("A-YR-03", "Year labels", "Hidden sheet B2 production row is labelled 2016-17",
                  "છુપાયેલા B2 પત્રકની ઉત્પાદન હરોળ પર 2016-17 લખેલું છે",
                  "B2 B15", "REVIEW" if str(ctx["b2_year_label"]).strip() == "2016-17" else "PASS", "2017-18", ctx["b2_year_label"], None,
                  "B2 is hidden; B2-MIS row 15 says 2017-18."))
    pol, cra = ctx["policy"], ctx["cra"]
    out.append(_r("A-ID-01", "Identity", "Membership number agrees between policy A2 and CRA-3",
                  "નીતિ A2 અને CRA-3નો સભ્યપદ નંબર સરખો છે", "A2 C37, CRA-3",
                  "PASS" if cra["membership"] and cra["membership"] in str(pol["membership"]) else "REVIEW",
                  pol["membership"], cra["membership"]))
    out.append(_r("A-ID-02", "Identity", "CRA-3, policy and cost audit report are for 2017-18",
                  "CRA-3, નીતિ અને કોસ્ટ ઓડિટ રિપોર્ટ 2017-18નાં છે", "CRA-3, A1 B2",
                  "PASS" if "2017-18" in cra["years"] and "2017-18" in str(pol["year"]) else "REVIEW", "2017-18", f"{cra['years']} / {pol['year']}"))
    out.append(_r("A-ID-03", "Identity", "Signing dates: CRA-3 dated, policy board approval",
                  "સહીની તારીખો: CRA-3 અને નીતિની બોર્ડ મંજૂરી", "CRA-3, A1 C57", "INFO", pol["board"], cra["dated"]))
    out.append(_r("A-ID-04", "Identity", "Cost audit report PDF page count", "કોસ્ટ ઓડિટ રિપોર્ટ PDFનાં પાનાં", "08 PDF", "INFO", 314, ctx["pdf_pages"]))
    return out
