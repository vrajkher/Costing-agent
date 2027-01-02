#!/usr/bin/env python3
"""Rule engine for HESTER BIOSCIENCES LIMITED (DRAFT FOR CMA REVIEW)."""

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


def run_rules(ctx):
    out = []
    hs = ctx["hashes"]
    bad = [h["file"] for h in hs if not h["ok"]]
    out.append(_r("H-SRC-01", "Source files", "All source files match SHA256SUMS", "બધી સ્ત્રોત ફાઇલ SHA256SUMS સાથે મળે છે",
                  "data/company_source/SHA256SUMS", "PASS" if hs and not bad else "FAIL", len(hs), len(hs) - len(bad)))
    out.append(_r("H-SRC-02", "Source files", "All 9 mapped source files are present", "mappingમાંની 9 સ્ત્રોત ફાઇલ હાજર છે",
                  "mapping.json files", "PASS" if not ctx["missing_files"] else "FAIL", 9, 9 - len(ctx["missing_files"]), None,
                  ", ".join(ctx["missing_files"])))
    errs = ctx["errors"]
    from collections import Counter
    ec = Counter((e["sheet"], e["error"]) for e in errs)
    out.append(_r("H-SRC-03", "Source files", "Excel error cells (#REF!, #DIV/0! ...) in the workbooks", "વર્કબુકમાં Excelની ભૂલવાળાં ખાનાં (#REF!, #DIV/0! ...)",
                  "all xlsx", "PASS" if not errs else "REVIEW", 0, len(errs), None,
                  "; ".join(f"{s} {e}: {n}" for (s, e), n in ec.items()),
                  "; ".join(f"{s} {e}: {n}" for (s, e), n in ec.items())))
    links = ctx["links"]
    out.append(_r("H-SRC-04", "Source files", "External workbook links (linked file not supplied)", "બહારની વર્કબુક લિંક (લિંક થયેલી ફાઇલ મળી નથી)",
                  "09 workings external links", "REVIEW" if links else "PASS", None, len(links), None,
                  "; ".join(links) + (f"; {len(ctx['external_used'])} formula cells on PART-B2- Live point to it" if links else ""),
                  "; ".join(links)))
    out.append(_r("H-SRC-05", "Source files", "Every followed formula could be evaluated", "અનુસરેલું દરેક સૂત્ર ગણી શકાયું",
                  "formula follower", "PASS" if not ctx["follower_problems"] else "REVIEW", 0, len(ctx["follower_problems"]), None,
                  "; ".join(f"{p['sheet']}!{p['cell']}" for p in ctx["follower_problems"][:10])))

    pdfs = ctx["pdfs"]
    comp = pdfs["company_pdf"]
    divs = [pdfs["poultry_pdf"], pdfs["lah_pdf"], pdfs["backyard_pdf"]]
    for fld, en, gu in (("revenue_from_operation", "Revenue from operation", "કામગીરીની આવક"),
                        ("other_income", "Other income", "અન્ય આવક"),
                        ("total_revenue", "Total revenue", "કુલ આવક"),
                        ("total_expenses", "Total expenses", "કુલ ખર્ચ"),
                        ("profit_before_tax", "Profit before tax", "કર પહેલાંનો નફો")):
        s = sum(float(d[fld] or 0) for d in divs)
        out.append(_eq("H-DIV-" + fld[:6].upper(), "Divisions", f"{en}: Poultry + LAH + Backyard equals the whole-company statement",
                       f"{gu}: Poultry + LAH + Backyard = આખી કંપનીનું પત્રક", "division PDFs 01, 02, 05, 06", comp[fld], s))
    out.append(_r("H-DIV-NAME", "Divisions", "The PDF with no division name is the whole company (its totals equal the three divisions)",
                  "જે PDFમાં વિભાગનું નામ નથી તે આખી કંપનીનું છે (તેના કુલ ત્રણ વિભાગના સરવાળા જેટલા છે)",
                  "05_input_company_financials_all_divisions.pdf",
                  "PASS" if comp["division"] is None and abs(sum(float(d["total_revenue"] or 0) for d in divs) - float(comp["total_revenue"] or 0)) <= TOL_RS else "REVIEW",
                  None, comp["division"] or "no division named"))

    ctrl = ctx["control"]
    for div, col, key in (("Poultry", "poultry", "poultry_pdf"), ("LAH", "lah", "lah_pdf"), ("Backyard", "backyard", "backyard_pdf")):
        out.append(_eq("H-CTL-PBT-" + div[:3].upper(), "Control sheet", f"Control Sheet profit before tax, {div} column, equals the {div} divisional P&L",
                       f"Control Sheetમાં {div} કૉલમનો કર પહેલાંનો નફો {div} વિભાગના P&L જેટલો છે",
                       f"Control Sheet row 398 / {pdfs[key]['file']}", pdfs[key]["profit_before_tax"], ctrl["pbt"][col],
                       fail_status="REVIEW"))
        out.append(_eq("H-CTL-PL-" + div[:3].upper(), "Control sheet", f"Control Sheet 'Profit as per P & L A/c', {div}, equals the {div} divisional P&L",
                       f"Control Sheetમાં {div}નો 'Profit as per P & L A/c' વિભાગના P&L જેટલો છે",
                       f"Control Sheet row 399 / {pdfs[key]['file']}", pdfs[key]["profit_before_tax"], ctrl["pbt_as_per_pl"][col],
                       fail_status="REVIEW"))
    out.append(_eq("H-CTL-PBT-TOT", "Control sheet", "Control Sheet profit before tax total equals Poultry + LAH + Backyard columns",
                   "Control Sheetનો કુલ કર પહેલાંનો નફો ત્રણ વિભાગના સરવાળા જેટલો છે", "Control Sheet H398",
                   sum(float(ctrl["pbt"][c] or 0) for c in ("poultry", "lah", "backyard")), ctrl["pbt"]["total"]))
    out.append(_r("H-CTL-SPLIT", "Control sheet", "Control Sheet: balance M = total H - not considered I - trading J - trading K - direct L",
                  "Control Sheet: બાકી M = કુલ H - ન ગણેલ I - વેપાર J - વેપાર K - સીધું L", "Control Sheet",
                  "PASS" if not ctrl["split_bad"] else "REVIEW", 0, len(ctrl["split_bad"]), None,
                  "; ".join(f"row {x['row']} {x['difference']:.2f}" for x in ctrl["split_bad"][:10])))
    out.append(_r("H-CTL-ALLOC", "Control sheet", "Control Sheet: 'Control to be Zero' column AV is zero on every row",
                  "Control Sheet: 'Control to be Zero' કૉલમ AV દરેક લીટી પર શૂન્ય છે", "Control Sheet column AV",
                  "PASS" if not ctrl["alloc_bad"] else "REVIEW", 0, len(ctrl["alloc_bad"]), None,
                  "; ".join(f"row {x['row']} {x['label'][:40]} {x['check_zero']:.2f}" for x in ctrl["alloc_bad"][:12]),
                  "; ".join(f"લીટી {x['row']} {x['check_zero']:.2f}" for x in ctrl["alloc_bad"][:12])))
    for t in ctrl["division_tb_checks"]:
        out.append(_r("H-TB-" + t["division"][:3].upper(), "Control sheet", f"{t['sheet']} trial balance lines match New Master File (control zero)",
                      f"{t['sheet']} ટ્રાયલ બેલેન્સની લીટીઓ New Master File સાથે મળે છે", t["sheet"] + " column Q",
                      "PASS" if t["nonzero_control"] == 0 else "REVIEW", 0, t["nonzero_control"]))

    comp_ = ctx["comparison"]
    mm = [c for c in comp_ if not c["match"]]
    out.append(_r("H-B2-01", "Product costing", "Product cost statements (Part B2) rebuilt from Working / Cost-Sheet match the saved annexure",
                  "Working / Cost-Sheet પરથી ફરી બનાવેલાં ઉત્પાદન પડતર પત્રક (Part B2) સાચવેલા જોડાણ સાથે મળે છે",
                  "Part B2 sheets", "PASS" if not mm else "FAIL", len(comp_), len(comp_) - len(mm), None,
                  "; ".join(f"{c['sheet']} {c['line'][:40]}" for c in mm[:10])))
    ac = ctx["annex_cmp"]
    am = [c for c in ac if not c["match"]]
    out.append(_r("H-ANN-01", "Annexure", "Part D1, D2, A4 and B1 formulas recomputed from their sources match the saved values",
                  "Part D1, D2, A4 અને B1નાં સૂત્રો તેમના સ્ત્રોત પરથી ફરી ગણતાં સાચવેલા આંકડા સાથે મળે છે",
                  "Part D1, D2, A4, B1", "PASS" if not am else "REVIEW", len(ac), len(ac) - len(am), None,
                  "; ".join(f"{c['sheet']}!{c['cell']} {c['formula'][:50]}" for c in am[:10])))
    for p in ctx["products"]:
        out.append(_eq("H-PRD-" + p["key"][:4].upper(), "Product costing", f"{p['en']}: margin = net sales - cost of sales",
                       f"{p['gu']}: નફો = ચોખ્ખું વેચાણ - વેચાણ પડતર", p["sheet"],
                       float(p["sales"] or 0) - float(p["cost_of_sales"] or 0), p["margin"]))
    out.append(_eq("H-D1-01", "Annexure", "Part D1 total margin equals the audited product margins", "Part D1નો કુલ નફો ઓડિટ થયેલાં ઉત્પાદનોના નફા જેટલો છે",
                   "Part D1 E15", ctx["audited_margin"], ctx["d1"]["total_margin"]))
    out.append(_eq("H-D2-01", "Annexure", "Part D2 audited margin equals Part D1 total margin", "Part D2નો ઓડિટ થયેલો નફો Part D1ના કુલ નફા જેટલો છે",
                   "Part D2 D9", ctx["d1"]["total_margin"], ctx["d2"]["audited"]))
    out.append(_eq("H-D2-02", "Annexure", "Part D2 un-audited margin equals Feed Additives margin", "Part D2નો બિન-ઓડિટ નફો Feed Additivesના નફા જેટલો છે",
                   "Part D2 D10", next(p["margin"] for p in ctx["products"] if p["key"] == "feed"), ctx["d2"]["unaudited"]))
    cr = ctx["cost_reco"]
    out.append(_eq("H-REC-01", "Reconciliation", "Cost-Sheet product margin total equals audited + un-audited margins",
                   "Cost-Sheetનો ઉત્પાદન નફાનો કુલ સરવાળો ઓડિટ + બિન-ઓડિટ નફા જેટલો છે", "Cost-Sheet M45", ctx["cost_profit"], cr["product_margin_total"]))
    out.append(_eq("H-REC-02", "Reconciliation", "Cost-Sheet financial profit rebuilt from costing profit and adjustments equals saved N76",
                   "પડતરના નફા અને ગોઠવણો પરથી ફરી ગણેલો Cost-Sheetનો નાણાકીય નફો સાચવેલા N76 જેટલો છે", "Cost-Sheet N76",
                   cr["financial_profit"], cr["rebuilt_financial"]))
    out.append(_eq("H-REC-03", "Reconciliation", "Part D2 financial profit equals Cost-Sheet financial profit", "Part D2નો નાણાકીય નફો Cost-Sheetના નાણાકીય નફા જેટલો છે",
                   "Part D2 D37 / Cost-Sheet N76", cr["financial_profit"], ctx["d2"]["financial"], tol=0.01, fail_status="REVIEW"))
    out.append(_eq("H-REC-04", "Reconciliation", "Cost-Sheet financial profit equals Control Sheet profit before tax as per P&L",
                   "Cost-Sheetનો નાણાકીય નફો Control Sheetના P&L પ્રમાણેના કર પહેલાંના નફા જેટલો છે", "Cost-Sheet N77",
                   ctrl["pbt_as_per_pl"]["total"], cr["financial_profit"], tol=0.01, fail_status="REVIEW"))
    ar = ctx["annual_report"]
    out.append(_eq("H-REC-05", "Reconciliation", "Annual report standalone profit before tax equals Control Sheet profit as per P&L",
                   "વાર્ષિક અહેવાલનો સ્ટેન્ડઅલોન કર પહેલાંનો નફો Control Sheetના P&L પ્રમાણેના નફા જેટલો છે", "03 annual report",
                   ctrl["pbt_as_per_pl"]["total"], ar["profit_before_tax"], tol=0.01, fail_status="REVIEW"))
    out.append(_eq("H-REC-06", "Reconciliation", "Whole-company divisional statement profit before tax equals annual report profit before tax",
                   "આખી કંપનીના વિભાગીય પત્રકનો કર પહેલાંનો નફો વાર્ષિક અહેવાલના કર પહેલાંના નફા જેટલો છે", "05 company PDF / 03 annual report",
                   ar["profit_before_tax"], comp["profit_before_tax"], tol=0.01, fail_status="REVIEW"))

    inc = ctx["income"]
    out.append(_eq("H-INC-01", "Income", "Income reconciliation: total income as per Control Sheet equals whole-company statement total revenue",
                   "આવક મેળવણી: Control Sheet પ્રમાણે કુલ આવક આખી કંપનીના પત્રકની કુલ આવક જેટલી છે", "04 income reconciliation E3",
                   comp["total_revenue"], inc["control_income"], tol=0.01))
    out.append(_eq("H-INC-02", "Income", "Income reconciliation: total income as per Annual Report equals annual report total revenue",
                   "આવક મેળવણી: વાર્ષિક અહેવાલ પ્રમાણે કુલ આવક વાર્ષિક અહેવાલની કુલ આવક જેટલી છે", "04 income reconciliation E5",
                   ar["total_revenue"], inc["annual_report_income_recomputed"], tol=0.01))
    out.append(_eq("H-INC-03", "Income", "Income reconciliation: difference Control Sheet - Annual Report is explained by excise, export incentive and exchange loss",
                   "આવક મેળવણી: Control Sheet - વાર્ષિક અહેવાલનો તફાવત એક્સાઇઝ, નિકાસ પ્રોત્સાહન અને વિનિમય ખોટથી સમજાય છે",
                   "04 income reconciliation E7 / E14", -float(inc["difference_recomputed"] or 0), inc["explained_total_recomputed"], tol=1.0, fail_status="REVIEW"))
    a4 = ctx["a4"]
    out.append(_eq("H-A4-01", "Income", "Part A4 total revenue as per financial accounts equals annual report total revenue",
                   "Part A4ની નાણાકીય હિસાબ પ્રમાણે કુલ આવક વાર્ષિક અહેવાલની કુલ આવક જેટલી છે", "Part A4 G21",
                   ar["total_revenue"], a4.get("G21"), tol=1.0, fail_status="REVIEW"))

    # review items
    pd_ = ctx["policy_dates"]
    cra = ctx["cra"]
    out.append(_r("H-YR-01", "Year and dates", "Report dates: CRA-3, Part A1 board approval, Part A2 signing and Part D6 are dated 28 July 2017, before the year 2017-18 ended on 31 March 2018",
                  "અહેવાલની તારીખ: CRA-3, Part A1 બોર્ડ મંજૂરી, Part A2 સહી અને Part D6 પર 28 જુલાઈ 2017 છે, જે 31 માર્ચ 2018એ પૂરા થયેલા 2017-18 વર્ષ પહેલાંની છે",
                  "08 CRA-3; 07 policy A1 C57, A2 C57; Part D6 B49", "REVIEW", None, None, None,
                  f"CRA-3 dated: {cra['dated']}; A1: {pd_['board_approval']}; A2 signing: {pd_['signing']}. Annual report signed {', '.join(ar['signed_date_mentions'][:2])}.",
                  f"CRA-3 તારીખ: {cra['dated']}; A1: {pd_['board_approval']}"))
    out.append(_r("H-YR-02", "Year and dates", "Year labels: outputs say 2017-18; PART-B2- Live also shows 2015-16 and 2014-15 on its linked antigen section; the external link points to a 2016-17 folder",
                  "વર્ષનાં લખાણ: output 2017-18 કહે છે; PART-B2- Liveના લિંક થયેલા એન્ટિજેન ભાગમાં 2015-16 અને 2014-15 પણ છે; બહારની લિંક 2016-17 ફોલ્ડર તરફ છે",
                  "07c_year_labels.csv", "REVIEW", None, None, None,
                  "; ".join(sorted(set(f"{y['sheet']} {y['label']}" for y in ctx["years"] if y["label"] and "2017-18" not in y["label"] and "01-04-17" not in y["label"])))[:600]))
    out.append(_r("H-RV-01", "Review", "CRA-3 membership M/4733 (Kiran J. Mehta) differs from Part A2 and D6 membership M/23977 (Maitri K. Mehta)",
                  "CRA-3માં સભ્યપદ M/4733 (Kiran J. Mehta) છે, જ્યારે Part A2 અને D6માં M/23977 (Maitri K. Mehta) છે",
                  "08 CRA-3; 07 policy A2 C37/C41; Part D6", "REVIEW", None, None, None,
                  f"CRA-3 {cra['membership']}; A2 {pd_['membership_no']} {pd_['member_signing']}"))
    out.append(_r("H-RV-02", "Review", "Feed Additives CETA: Part A4 says 2309 9090, Part B2-Feed Add. says 3002 3000; Part A4 marks it not covered under cost audit",
                  "Feed Additivesનું CETA: Part A4માં 2309 9090, Part B2-Feed Add.માં 3002 3000; Part A4 તેને cost auditની બહાર બતાવે છે",
                  "Part A4 B13/F13; Part B2-Feed Add. A9", "REVIEW"))
    out.append(_r("H-RV-03", "Review", "Hardcoded amounts inside formulas: inactivated captive consumption -1,701,774.82; live captive consumption +2,762,554; antigen other adjustments manual 1,091,217.08; inactivated other adjustments 2,458,726.27",
                  "સૂત્રમાં સીધા લખેલા આંકડા: નિષ્ક્રિય રસીનો પોતાનો વપરાશ -1,701,774.82; જીવંત રસીનો પોતાનો વપરાશ +2,762,554; એન્ટિજેનની અન્ય ગોઠવણ 1,091,217.08; નિષ્ક્રિય રસીની અન્ય ગોઠવણ 2,458,726.27",
                  "Part B2-Inactivated Vaccine E39, E40; PART-B2- Live E39; Working C261", "REVIEW", None, None, None,
                  "These amounts are used as written. The reason is not stated in the files."))
    out.append(_r("H-RV-04", "Review", "Antigen admin, selling and finance overheads use percentages copied manually from Inactivated Vaccines (notes on Part B2-Antigen)",
                  "એન્ટિજેનના વહીવટી, વેચાણ અને નાણાકીય ઉપરી ખર્ચ નિષ્ક્રિય રસીમાંથી હાથે નકલ કરેલી ટકાવારી વાપરે છે",
                  "Part B2-Antigen L45, L47, L49", "INFO"))
    out.append(_r("H-RV-05", "Review", "Part B2-Antigen line 1 is labelled 'Materials Consumed ... (Eggs)' but its detail lists Growth Media",
                  "Part B2-Antigenની લીટી 1 પર 'Materials Consumed ... (Eggs)' લખ્યું છે, પણ વિગતમાં Growth Media છે",
                  "Part B2-Antigen B21, B67", "INFO"))
    out.append(_r("H-RV-06", "Review", "Trading activity is outside product costing and comes into the reconciliation as trading profit (Poultry and LAH)",
                  "વેપાર પ્રવૃત્તિ ઉત્પાદન પડતરની બહાર છે અને મેળવણીમાં વેપારના નફા તરીકે આવે છે", "Control Sheet J398, K398; Part D2 D28", "INFO"))
    out.append(_r("H-RV-07", "Review", "Part C is nil: CRA-3 says the company is a manufacturing unit only", "Part C ખાલી છે: CRA-3 કહે છે કે કંપની ફક્ત ઉત્પાદન એકમ છે",
                  "Part C; CRA-3", "INFO"))
    out.append(_r("H-RV-08", "Review", "Missing inputs: trial balance exports separately, excise/GST returns, production records, and the linked 2016-17 workbook were not supplied",
                  "ખૂટતા ઇનપુટ: અલગ ટ્રાયલ બેલેન્સ, એક્સાઇઝ/GST રિટર્ન, ઉત્પાદન રેકોર્ડ અને લિંક થયેલી 2016-17 વર્કબુક મળ્યાં નથી",
                  "supplied files", "INFO"))
    out.append(_r("H-RV-09", "Review", "Draft only: not signed, filed or sent", "ફક્ત મુસદ્દો: સહી, ફાઇલ કે મોકલ્યું નથી", "system", "INFO"))
    return out
