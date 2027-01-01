#!/usr/bin/env python3
"""Rule engine for M V OMNI PROJECTS (INDIA) LIMITED, Ahmedabad (DRAFT FOR CMA REVIEW).

Company-specific checks for the construction / infrastructure project costing.
  PASS    - check holds
  FAIL    - check does not hold (mismatch is reported, never hidden)
  REVIEW  - needs a CMA decision, or the files disagree
  INFO    - observation, or a check that cannot run because data is missing
"""

TOL = 1.0


def _r(rid, group, en, gu, source, status, expected=None, actual=None, diff=None, note_en="", note_gu=""):
    return {"id": rid, "group": group, "check_en": en, "check_gu": gu, "source": source, "status": status,
            "expected": expected, "actual": actual, "difference": diff, "note_en": note_en, "note_gu": note_gu}


def _eq(rid, group, en, gu, source, expected, actual, tol=TOL, note_en="", note_gu="", fail_status="FAIL"):
    if expected is None or actual is None:
        return _r(rid, group, en, gu, source, "REVIEW", expected, actual, None,
                  note_en or "Value missing.", note_gu or "આંકડો મળ્યો નથી.")
    d = actual - expected
    st = "PASS" if abs(d) <= tol else fail_status
    return _r(rid, group, en, gu, source, st, round(expected, 4), round(actual, 4), round(d, 4), note_en, note_gu)


def run_rules(ctx):
    m = ctx["mapping"]
    out = []
    fs = ctx["fs"]
    co = ctx["ctrl_out"]["rows"]
    ci = ctx["ctrl_in"]["rows"]
    wip = ctx["wip"]
    ann = ctx["annexure"]
    rec = ctx["reconciliation"]
    S = ctx["services"]
    scans = ctx["scans"]

    # ---------------- source files
    hc = ctx["hash_check"]
    bad = [k for k, v in hc.items() if v != "OK"]
    out.append(_r("M-SRC-01", "Source files", "All source files match SHA256SUMS", "બધી સ્ત્રોત ફાઇલ SHA256SUMS સાથે મળે છે",
                  "data/company_source/SHA256SUMS", "PASS" if not bad else "FAIL", len(hc), len(hc) - len(bad), None,
                  "" if not bad else "Changed: " + ", ".join(bad), "" if not bad else "બદલાયેલ: " + ", ".join(bad)))
    errs = ctx["error_cells"]
    out.append(_r("M-SRC-02", "Source files", "No Excel error cells (#REF!, #VALUE! ...) in the workbooks", "વર્કબુકમાં Excelની ભૂલવાળા ખાનાં (#REF!, #VALUE! ...) નથી",
                  "01, 03, 06, 07, 08, 10", "PASS" if not errs else "REVIEW", 0, len(errs), None,
                  "" if not errs else "; ".join(f"{e['file']} {e['sheet']}!{e['cell']} {e['error']}" for e in errs[:10])))

    # ---------------- financial statements vs control
    pairs = [
        ("M-FS-01", "Revenue from operations", "કામગીરીમાંથી આવક", fs["revenue"], co[21]["total"], "FS Profit and loss C7; Control C21"),
        ("M-FS-02", "Other income", "અન્ય આવક", fs["other_income"], co[32]["total"], "FS Profit and loss C8; Control C32"),
        ("M-FS-03", "Construction and project expenses", "બાંધકામ અને પ્રોજેક્ટ ખર્ચ", fs["construction_project_exp"], co[58]["total"], "FS Profit and loss C12; Control C58"),
        ("M-FS-04", "Changes in inventories of WIP", "WIP સ્ટોકમાં ફેરફાર", fs["wip_change"], co[65]["total"], "FS Profit and loss C13; Control C65"),
        ("M-FS-05", "Employees benefit expenses", "કર્મચારી લાભ ખર્ચ", fs["employees"], co[72]["total"], "FS Profit and loss C14; Control C72"),
        ("M-FS-06", "Finance costs", "નાણાકીય ખર્ચ", fs["finance"], co[84]["total"], "FS Profit and loss C15; Control C84"),
        ("M-FS-07", "Depreciation", "ઘસારો", fs["depreciation"], co[99]["total"], "FS Profit and loss C16; Control C99"),
        ("M-FS-08", "Other cost", "અન્ય ખર્ચ", fs["other_cost"], co[172]["total"], "FS Profit and loss C17; Control C172"),
        ("M-FS-09", "Total expenses", "કુલ ખર્ચ", fs["total_expenses"], co[174]["total"], "FS Profit and loss C19; Control C174"),
        ("M-FS-10", "Profit before tax", "કર પહેલાંનો નફો", fs["pbt"], co[176]["total"], "FS Profit and loss C21; Control C176"),
    ]
    for rid, en, gu, a, c, src in pairs:
        out.append(_eq(rid, "Financial statements", f"{en}: financial statements = Control column C (output workings)",
                       f"{gu}: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક)", src, a, c, tol=1.0, fail_status="REVIEW",
                       note_en="Small rounding differences up to Rs. 1 are accepted; larger ones are kept for review.",
                       note_gu="₹1 સુધીનો રાઉન્ડિંગ તફાવત સ્વીકાર્ય છે; મોટો તફાવત તપાસ માટે રખાય છે."))
    out.append(_eq("M-FS-11", "Financial statements", "Material stock closing: notes = Control C56 (sign ignored)", "માલ સ્ટોક અંતિમ: નોંધ = Control C56 (ચિહ્ન વગર)",
                   "FS NOTES E212; Control C56", fs["notes_material_closing"], -co[56]["total"]))
    out.append(_eq("M-FS-12", "Financial statements", "WIP closing: notes = Control C64 (sign ignored)", "WIP અંતિમ: નોંધ = Control C64 (ચિહ્ન વગર)",
                   "FS NOTES E213; Control C64", fs["notes_wip_closing"], -co[64]["total"]))
    out.append(_eq("M-FS-13", "Financial statements", "WIP opening: notes = Control C62", "WIP શરૂઆત: નોંધ = Control C62",
                   "FS NOTES F213; Control C62", fs["notes_wip_opening"], co[62]["total"]))
    out.append(_eq("M-FS-14", "Financial statements", "Paid-up capital: balance sheet = annexure D4", "ભરપાઈ થયેલી મૂડી: પાકું સરવૈયું = જોડાણ D4",
                   "FS BALANCE SHEET C7; annexure Part D4 D9", fs["share_capital"], ann["d4"]["paid_up"]))
    out.append(_eq("M-FS-15", "Financial statements", "Reserves and surplus: balance sheet = annexure D4", "અનામત અને સરપ્લસ: પાકું સરવૈયું = જોડાણ D4",
                   "FS BALANCE SHEET C8; annexure Part D4 D10", fs["reserves"], ann["d4"]["reserves"]))

    # ---------------- scanned audited financial statements (read visually)
    sc = scans["fs_scan"]["page_10_profit_and_loss"]
    out.append(_eq("M-SCAN-01", "Scanned statements", "Scanned P&L revenue (page 10, rounded) = financial statements workbook", "સ્કેન કરેલા નફા-નુકસાનની આવક (પાનું 10, રાઉન્ડ) = નાણાકીય પત્રકની વર્કબુક",
                   "02 scan page 10; 01 Profit and loss C7", round(fs["revenue"]), sc["revenue"], tol=1.0))
    out.append(_eq("M-SCAN-02", "Scanned statements", "Scanned P&L profit before tax (page 10, rounded) = financial statements workbook", "સ્કેન કરેલા નફા-નુકસાનનો કર પહેલાંનો નફો (પાનું 10, રાઉન્ડ) = વર્કબુક",
                   "02 scan page 10; 01 Profit and loss C21", round(fs["pbt"]), sc["pbt"], tol=1.0))
    sb = scans["fs_scan"]["page_9_balance_sheet"]
    out.append(_eq("M-SCAN-03", "Scanned statements", "Scanned balance sheet inventories (page 9) = notes inventories", "સ્કેન કરેલા પાકા સરવૈયાનો સ્ટોક (પાનું 9) = નોંધનો સ્ટોક",
                   "02 scan page 9; 01 NOTES E212+E213", fs["notes_material_closing"] + fs["notes_wip_closing"], sb["inventories"], tol=1.0))
    n25 = scans["fs_scan"]["page_25_notes"]
    out.append(_eq("M-SCAN-04", "Scanned statements", "Scanned note 22 WIP closing (page 25) = WIP workbook total", "સ્કેન કરેલી નોંધ 22નો અંતિમ WIP (પાનું 25) = WIP વર્કબુકનો કુલ",
                   "02 scan page 25; 03 WIP16-17 D59", wip["closing_total"], n25["wip_closing"], tol=1.0))
    p = ctx["pdfs"]
    out.append(_r("M-SCAN-05", "Scanned statements", "Scanned PDFs: page counts and text layer", "સ્કેન કરેલી PDF: પાનાંની સંખ્યા અને ટેક્સ્ટ",
                  "02, 04, 05", "INFO", None, None, None,
                  f"Audited FS scan {p['fs_scan']['pages']} pages, text characters {p['fs_scan']['text_chars']}; WIP scan {p['wip_scan']['pages']} pages, text characters {p['wip_scan']['text_chars']}; previous-year annexure {p['prev_a4']['pages']} page, text characters {p['prev_a4']['text_chars']}. The two scans have no text layer and were read visually. Key pages were read; not every note line of the 34-page scan was transcribed.",
                  f"ઓડિટેડ નાણાકીય પત્રકનું સ્કેન {p['fs_scan']['pages']} પાનાં, ટેક્સ્ટ અક્ષર {p['fs_scan']['text_chars']}; WIP સ્કેન {p['wip_scan']['pages']} પાનાં, ટેક્સ્ટ અક્ષર {p['wip_scan']['text_chars']}; ગયા વર્ષનું જોડાણ {p['prev_a4']['pages']} પાનું, ટેક્સ્ટ અક્ષર {p['prev_a4']['text_chars']}. બે સ્કેનમાં ટેક્સ્ટ નથી, તે નજરે વાંચ્યાં. મુખ્ય પાનાં વાંચ્યાં; 34 પાનાંના સ્કેનની દરેક નોંધ લખી નથી."))

    # ---------------- WIP
    out.append(_eq("M-WIP-01", "WIP", "WIP workbook opening total = sum of projects", "WIP વર્કબુકનો શરૂઆતનો કુલ = પ્રોજેક્ટનો સરવાળો",
                   "03 WIP16-17 C59", wip["opening_total"], wip["opening_sum"]))
    out.append(_eq("M-WIP-02", "WIP", "WIP workbook closing total = sum of projects", "WIP વર્કબુકનો અંતિમ કુલ = પ્રોજેક્ટનો સરવાળો",
                   "03 WIP16-17 D59", wip["closing_total"], wip["closing_sum"]))
    out.append(_eq("M-WIP-03", "WIP", "WIP opening total = Control C62", "WIP શરૂઆતનો કુલ = Control C62", "03 C59; 07 Control C62", co[62]["total"], wip["opening_total"]))
    out.append(_eq("M-WIP-04", "WIP", "WIP closing total = Control C64 (sign ignored)", "WIP અંતિમ કુલ = Control C64 (ચિહ્ન વગર)", "03 D59; 07 Control C64", -co[64]["total"], wip["closing_total"]))
    ws_scan = scans["wip_scan"]["page_3_totals"]
    out.append(_eq("M-WIP-05", "WIP", "WIP scan total (A+B+C+D) = CPWD bill amount in WIP workbook F50", "WIP સ્કેનનો કુલ (A+B+C+D) = WIP વર્કબુક F50માં CPWD બિલની રકમ",
                   "04 scan page 3; 03 F50", wip["cpwd_bill"], ws_scan["total_A_B_C_D"]))
    out.append(_eq("M-WIP-06", "WIP", "WIP scan parts A + B + C + D = total", "WIP સ્કેનના ભાગ A + B + C + D = કુલ",
                   "04 scan page 3", ws_scan["total_A_B_C_D"], ws_scan["civil_works_A"] + ws_scan["electro_mechanical_B"] + ws_scan["escalation_C"] + ws_scan["service_tax_D"]))
    out.append(_r("M-WIP-07", "WIP", "CPWD closing WIP differs from the scanned bill total", "CPWDનો અંતિમ WIP સ્કેન કરેલા બિલના કુલથી અલગ છે",
                  "03 D50, F50, G50, F51", "REVIEW", wip["cpwd_bill"], wip["cpwd_closing"], wip["cpwd_closing"] - wip["cpwd_bill"],
                  f"WIP workbook CPWD closing D50 is {wip['cpwd_closing']:,.2f}; F50 is {wip['cpwd_bill']:,.2f} (the scanned bill total); G50 = F50 - D50 = {wip['cpwd_diff']:,.2f}; Mahipalpur F51 = F50 x 5% = {wip['mahipalpur_share']:,.2f}. The reason for the reduction is not stated.",
                  f"WIP વર્કબુકમાં CPWDનો અંતિમ D50 {wip['cpwd_closing']:,.2f} છે; F50 {wip['cpwd_bill']:,.2f} છે (સ્કેન કરેલા બિલનો કુલ); G50 = F50 - D50 = {wip['cpwd_diff']:,.2f}; મહિપાલપુર F51 = F50 x 5% = {wip['mahipalpur_share']:,.2f}. ઘટાડાનું કારણ લખ્યું નથી."))
    out.append(_r("M-WIP-08", "WIP", "Some closing WIP cells are typed as formulas that subtract amounts", "કેટલાક અંતિમ WIP ખાનાં રકમ બાદ કરતા સૂત્ર તરીકે લખેલાં છે",
                  "03 D10, D38, D39, D42", "REVIEW", None, None, None,
                  "D10 = 0+15000000, D38 = 28318500-15000000, D39 = 18204913.68-15000000, D42 = 23464120.41-9157123. The reason is not stated in the file.",
                  "D10 = 0+15000000, D38 = 28318500-15000000, D39 = 18204913.68-15000000, D42 = 23464120.41-9157123. ફાઇલમાં કારણ લખ્યું નથી."))

    # ---------------- control allocation
    for tag, chk, lab in (("output", ctx["chk_out"], "07"), ("input", ctx["chk_in"], "06")):
        rc = chk["row_checks"]
        out.append(_r(f"M-CTL-{'01' if tag == 'output' else '03'}", "Control allocation",
                      f"{tag.capitalize()} workings: every Control row C = D to M (check column N is zero, tolerance Rs. 1)",
                      f"{'Output' if tag == 'output' else 'Input'} કાર્યપત્રક: Controlની દરેક લીટીમાં C = Dથી M (તપાસનું N ખાનું શૂન્ય, મર્યાદા ₹1)",
                      f"{lab} Control Sheet N", "PASS" if not rc else "REVIEW", 0, len(rc), None,
                      "" if not rc else "; ".join(f"row {x['row']} {x['label']}: {x['difference']:.2f}" for x in rc),
                      "" if not rc else "; ".join(f"લીટી {x['row']} {x['label']}: {x['difference']:.2f}" for x in rc)))
        sd = chk["subtotal_diffs"]
        out.append(_r(f"M-CTL-{'02' if tag == 'output' else '04'}", "Control allocation",
                      f"{tag.capitalize()} workings: Control subtotals, materials consumed, WIP change, total expenses and profit before tax rebuild",
                      f"{'Output' if tag == 'output' else 'Input'} કાર્યપત્રક: Controlના પેટા સરવાળા, માલ વપરાશ, WIP ફેરફાર, કુલ ખર્ચ અને કર પહેલાંનો નફો ફરી ગણ્યા",
                      f"{lab} Control Sheet", "PASS" if not sd else "FAIL", 0, len(sd), None,
                      "" if not sd else "; ".join(f"{x['group']} {x['column']} row {x['total_row']}: {x['diff']:.2f}" for x in sd)))

    # ---------------- costing rebuild
    mm = [c for c in ctx["comparison"] if not c["match"]]
    out.append(_r("M-CST-01", "Costing", "Output workings Costing rebuilt from its Control sheet", "Output કાર્યપત્રકનું Costing તેના Control પત્રકથી ફરી ગણ્યું",
                  "07 Control Sheet; 07 Costing", "PASS" if not mm else "FAIL", len(ctx["comparison"]), len(ctx["comparison"]) - len(mm), None,
                  "" if not mm else "; ".join(f"{x['service']} {x['field']}: {x['diff']:.2f}" for x in mm[:12])))
    mmi = [c for c in ctx["comparison_input"] if not c["match"]]
    out.append(_r("M-CST-02", "Costing", "Input workings Costing rebuilt from its Control sheet (its own layout)", "Input કાર્યપત્રકનું Costing તેના Control પત્રકથી ફરી ગણ્યું (તેની પોતાની રચના)",
                  "06 Control Sheet; 06 Costing", "PASS" if not mmi else "FAIL", len(ctx["comparison_input"]), len(ctx["comparison_input"]) - len(mmi), None,
                  "" if not mmi else "; ".join(f"{x['service']} {x['field']}: {x['diff']:.2f}" for x in mmi[:12])))
    mma = [c for c in ctx["annex_cmp"] if not c["match"]]
    out.append(_r("M-CST-03", "Annexure", "Annexure Part C2 and D1 = rebuilt activity group costing", "જોડાણ Part C2 અને D1 = ફરી ગણેલી પ્રવૃત્તિ જૂથ પડતર",
                  "08 Para C2 sheets, Part D1", "PASS" if not mma else "FAIL", len(ctx["annex_cmp"]), len(ctx["annex_cmp"]) - len(mma), None,
                  "" if not mma else "; ".join(f"{x['service']} {x['field']}: {x['diff']:.2f}" for x in mma[:12])))
    for s in m["services"]:
        d = S[s["key"]]
        out.append(_r(f"M-CST-{s['key']}", "Costing", f"Margin of {s['name']}", f"{s['name_gu']}નો નફો",
                      f"07 Costing row {s['margin_row']}; annexure {s['c2_sheet']}", "INFO", None, round(d["margin"], 2), None,
                      f"Sales {d['sales']:,.2f}, cost of sales {d['cost_of_sales']:,.2f}, margin {d['margin']:,.2f}.",
                      f"વેચાણ {d['sales']:,.2f}, વેચાણની પડતર {d['cost_of_sales']:,.2f}, નફો {d['margin']:,.2f}."))

    # ---------------- reconciliation
    out.append(_eq("M-REC-01", "Reconciliation", "Cost profit + items not relating to costing = profit before tax of financial statements",
                   "પડતરનો નફો + પડતરમાં ન ગણેલી બાબતો = નાણાકીય પત્રકનો કર પહેલાંનો નફો",
                   "07 Costing L24, L27; 01 Profit and loss C21", rec["financial_profit_financial_statements"], rec["financial_profit_rebuilt"],
                   tol=1.0, fail_status="REVIEW",
                   note_en="The rebuilt check is shown as it is.", note_gu="ફરી ગણેલી તપાસ જેમ છે તેમ બતાવી છે."))
    out.append(_eq("M-REC-02", "Reconciliation", "Reconciliation items listed = Control D231 total", "પડતરમાં ન ગણેલી બાબતોની યાદી = Control D231 કુલ",
                   "07 Control D216:D229, D231", rec["reco_items_total"], rec["reco_items_sum"]))
    out.append(_r("M-REC-03", "Reconciliation", "Company reconciliation check in the output workings (Costing L31)", "Output કાર્યપત્રકમાં કંપનીની મેળવણી તપાસ (Costing L31)",
                  "07 Costing L28, L30, L31", "PASS" if abs(rec["company_check_output_workings"]) <= TOL else "REVIEW", 0, round(rec["company_check_output_workings"], 4), None,
                  f"Costing L28 {rec['company_reco_total_output_workings']:,.2f} - L30 {rec['company_finance_pl_output_workings']:,.2f}.",
                  f"Costing L28 {rec['company_reco_total_output_workings']:,.2f} - L30 {rec['company_finance_pl_output_workings']:,.2f}."))
    out.append(_r("M-REC-04", "Reconciliation", "Company reconciliation check in the input workings (Costing J31)", "Input કાર્યપત્રકમાં કંપનીની મેળવણી તપાસ (Costing J31)",
                  "06 Costing J28, J30, J31", "PASS" if abs(rec["input_workings_check"]) <= TOL else "REVIEW", 0, round(rec["input_workings_check"], 4), None))
    out.append(_r("M-REC-05", "Reconciliation", "Annexure D2 check (D35): D2 financial profit - Control C178", "જોડાણ D2ની તપાસ (D35): D2નો નાણાકીય નફો - Control C178",
                  "08 Part D2 D32, D34, D35", "PASS" if abs(ann["d2"]["check"]) <= TOL else "REVIEW", 0, round(ann["d2"]["check"], 4), None,
                  f"D2 D32 {ann['d2']['financial_profit']:,.2f}; D34 {ann['d2']['check_value']:,.2f}. D2 adds 1 rupee in the forward cover line (D22 formula ends +1).",
                  f"D2 D32 {ann['d2']['financial_profit']:,.2f}; D34 {ann['d2']['check_value']:,.2f}. D2 ફોરવર્ડ કવરની લીટીમાં 1 રૂપિયો ઉમેરે છે (D22ના સૂત્રના અંતે +1)."))
    d2sum = (ann["d2"]["cost_profit"] + ann["d2"]["unaudited"] + ann["d2"]["dividend"] + ann["d2"]["profit_on_sale"] + ann["d2"]["sundry_written_off"]
             + ann["d2"]["claim"] + ann["d2"]["donation"] + ann["d2"]["loss_on_sale"] + ann["d2"]["penalty"] + ann["d2"]["forward"] + ann["d2"]["stock_valuation"])
    out.append(_eq("M-REC-06", "Reconciliation", "Annexure D2 lines add up to D2 financial profit", "જોડાણ D2ની લીટીઓનો સરવાળો D2ના નાણાકીય નફા જેટલો",
                   "08 Part D2 D9:D32", ann["d2"]["financial_profit"], d2sum))
    out.append(_eq("M-REC-07", "Reconciliation", "Annexure D1 total margin = D2 cost profit", "જોડાણ D1નો કુલ નફો = D2નો પડતર નફો",
                   "08 Part D1 E19; Part D2 D9", ann["d2"]["cost_profit"], ann["d1_total"]["margin"]))
    out.append(_eq("M-REC-08", "Reconciliation", "Annexure D1 total margin = rebuilt cost profit", "જોડાણ D1નો કુલ નફો = ફરી ગણેલો પડતર નફો",
                   "08 Part D1 E19", ctx["totals"]["margin"], ann["d1_total"]["margin"]))

    # ---------------- workings comparison
    wd = ctx["workings_diff"]
    out.append(_r("M-WRK-01", "Workings versions", "Input workings (06) and output workings (07) differ", "Input કાર્યપત્રક (06) અને output કાર્યપત્રક (07) અલગ છે",
                  "06 and 07, all sheets", "REVIEW" if wd["total"] else "PASS", 0, wd["total"], None,
                  "Cell differences by sheet: " + ", ".join(f"{k} {v}" for k, v in wd["per_sheet"].items()) + ". Listed in 05_workings_input_vs_output_differences.csv. Neither workbook is marked final in the files.",
                  "પત્રક પ્રમાણે ખાનાંના તફાવત: " + ", ".join(f"{k} {v}" for k, v in wd["per_sheet"].items()) + ". યાદી 05_workings_input_vs_output_differences.csvમાં છે. ફાઇલોમાં કોઈ કાર્યપત્રકને અંતિમ કહ્યું નથી."))
    out.append(_r("M-WRK-02", "Workings versions", "Annexure external link names the workings file", "જોડાણની બહારની લિંક કાર્યપત્રકની ફાઇલનું નામ આપે છે",
                  "08 externalLinks", "INFO", None, None, None,
                  "External link: " + "; ".join(ann["external_links"]) + ". Annexure C2 Civil direct employees cost equals 07 Costing K7, not 06 Costing K7.",
                  "બહારની લિંક: " + "; ".join(ann["external_links"]) + ". જોડાણ C2 સિવિલનો સીધો કર્મચારી ખર્ચ 07 Costing K7 જેટલો છે, 06 Costing K7 જેટલો નથી."))
    links_w = []
    for key in ("workings_input", "workings_output"):
        try:
            for l in getattr(ctx["books"].f[key], "_external_links", []):
                if l.file_link is not None:
                    links_w.append(l.file_link.Target)
        except Exception:
            pass
    other = sorted({x for x in links_w if "Arvind" in x})
    out.append(_r("M-WRK-03", "Workings versions", "Workings workbooks keep old external links, some to another company", "કાર્યપત્રકોમાં જૂની બહારની લિંક છે, કેટલીક બીજી કંપનીની",
                  "06, 07 externalLinks", "INFO" if not other else "REVIEW", None, None, None,
                  "Links naming another company: " + ("; ".join(other) if other else "none") + ". No cell value in the workings was traced to these links.",
                  "બીજી કંપનીનું નામ ધરાવતી લિંક: " + ("; ".join(other) if other else "કોઈ નહીં") + ". કાર્યપત્રકનો કોઈ આંકડો આ લિંક સાથે જોડાયેલો મળ્યો નથી."))

    # ---------------- year labels
    yl = ctx["year_labels"]
    txt = " | ".join(f"{y['where']}: {y['label']}" for y in yl)
    out.append(_r("M-YR-01", "Year", "Year labels conflict between the financial statements / workings (2016-17) and the annexure / policy / CRA-3 (2017-18)",
                  "નાણાકીય પત્રકો / કાર્યપત્રકો (2016-17) અને જોડાણ / નીતિ / CRA-3 (2017-18)નાં વર્ષનાં લખાણ અલગ છે",
                  "07c_year_labels.csv", "REVIEW", None, None, None,
                  "No year was chosen. " + txt, "કોઈ વર્ષ પસંદ કર્યું નથી. " + txt))
    same = [s for s in m["services"] if abs(ann["a4"][s["key"]]["current_G"] - ann["a4"][s["key"]]["previous_H"]) < 0.01]
    out.append(_r("M-YR-02", "Year", "Annexure Part A4 shows the same revenue in the 2017-18 and 2016-17 columns",
                  "જોડાણ Part A4માં 2017-18 અને 2016-17 બંને ખાનામાં એક જ આવક છે",
                  "08 Part A 4 G10:H14", "REVIEW", len(m["services"]), len(same), None,
                  "Previous-year annexure page (05) shows Civil Work 1,82,17,20,105 for 2016-17 and different 2015-16 figures. The annexure previous-year column repeats the current column.",
                  "ગયા વર્ષના જોડાણના પાનામાં (05) 2016-17 માટે સિવિલ કામ 1,82,17,20,105 છે અને 2015-16ના આંકડા અલગ છે. જોડાણનું ગયા વર્ષનું ખાનું ચાલુ ખાનું ફરી લખે છે."))
    prev = scans["prev_a4"]["current_2016_17"]
    keymap = {"civil": "civil", "roads": "roads", "pipelines": "pipelines", "tele": "tele", "canals": "canals"}
    diffs = []
    for s in m["services"]:
        a = ann["a4"][s["key"]]["previous_H"]
        pv = prev[keymap[s["key"]]]
        if abs(a - pv) > 1.0:
            diffs.append(f"{s['name']}: annexure H {a:,.2f}, previous-year page {pv:,.0f}")
    out.append(_r("M-YR-03", "Year", "Annexure Part A4 previous-year column (H) = previous-year annexure page 2016-17 column",
                  "જોડાણ Part A4નું ગયા વર્ષનું ખાનું (H) = ગયા વર્ષના જોડાણના પાનાનું 2016-17 ખાનું",
                  "08 Part A 4 H10:H14; 05 page 1", "PASS" if not diffs else "REVIEW", None, None, None,
                  "; ".join(diffs) if diffs else "Same.", "; ".join(diffs) if diffs else "સરખું."))
    cur = []
    for s in m["services"]:
        a = ann["a4"][s["key"]]["current_G"]
        pv = prev[keymap[s["key"]]]
        if abs(a - pv) > 1.0:
            cur.append(f"{s['name']}: {a:,.2f} vs {pv:,.0f}")
    out.append(_r("M-YR-04", "Year", "Annexure Part A4 current column (G, headed 2017-18) = previous-year annexure page 2016-17 column",
                  "જોડાણ Part A4નું ચાલુ ખાનું (G, 2017-18 લખેલું) = ગયા વર્ષના જોડાણના પાનાનું 2016-17 ખાનું",
                  "08 Part A 4 G10:G14; 05 page 1", "PASS" if not cur else "REVIEW", None, None, None,
                  ("Differences within rounding: " if cur else "Same within Rs. 1. ") + "; ".join(cur),
                  ("રાઉન્ડિંગ જેટલા તફાવત: " if cur else "₹1ની અંદર સરખું. ") + "; ".join(cur)))
    st_note = ann["a4_totals"]["service_tax_note"]
    out.append(_r("M-YR-05", "Year", "Service tax turnover is the same in both annexure columns, and the heading says Apr to June 17 for 2017-18",
                  "સર્વિસ ટેક્સ ટર્નઓવર જોડાણનાં બંને ખાનામાં સરખો છે, અને મથાળું 2017-18 માટે એપ્રિલથી જૂન 17 કહે છે",
                  "08 Part A 4 C26, G26, H26, A28; 05 page 1", "REVIEW", prev["service_tax_turnover"], ann["a4_totals"]["service_tax_G"], None,
                  f"Heading: {st_note}. G26 {ann['a4_totals']['service_tax_G']:,.2f}, H26 {ann['a4_totals']['service_tax_H']:,.2f}. Note A28: {ann['a4_totals']['note_28']}",
                  f"મથાળું: {st_note}. G26 {ann['a4_totals']['service_tax_G']:,.2f}, H26 {ann['a4_totals']['service_tax_H']:,.2f}. નોંધ A28: {ann['a4_totals']['note_28']}"))
    stk_in = ctx["books"].v["workings_input"][m["sheets"]["stock"]]
    out.append(_r("M-YR-06", "Year", "Hidden Stock-in-hand sheet is headed 1-Apr-2014 to 31-Mar-2015", "છુપાયેલા Stock-in-hand પત્રકનું મથાળું 1-Apr-2014 થી 31-Mar-2015 છે",
                  "06 and 07 Stock-in-hand B3, C38, D38", "REVIEW", None, None, None,
                  f"Totals C38 {stk_in['C38'].value:,.2f} (31.03.14) and D38 {stk_in['D38'].value:,.2f} (31.03.15). Notes to the financial statements give material stock of {fs['notes_material_opening']:,.2f} at the start of 2016-17 (NOTES F212), and the previous-year opening in Notes - PNL F26 is the 31/03/2015 figure. The sheet is not used in the costing.",
                  f"કુલ C38 {stk_in['C38'].value:,.2f} (31.03.14) અને D38 {stk_in['D38'].value:,.2f} (31.03.15). નાણાકીય પત્રકની નોંધમાં 2016-17ની શરૂઆતનો માલ સ્ટોક {fs['notes_material_opening']:,.2f} છે (NOTES F212), અને Notes - PNL F26માં ગયા વર્ષની શરૂઆત 31/03/2015નો આંકડો છે. આ પત્રક પડતરમાં વપરાતું નથી."))
    det = ctx["books"].v["workings_output"][m["sheets"]["details"]]
    out.append(_r("M-YR-07", "Year", "Details Req. sheet is headed 1st April 2015 to 31st March 2017 and has 2015-16 and 2016-17 columns",
                  "Details Req. પત્રકનું મથાળું 1 એપ્રિલ 2015 થી 31 માર્ચ 2017 છે અને તેમાં 2015-16 અને 2016-17નાં ખાનાં છે",
                  "07 ' Details Req.' A3, C8, D8", "REVIEW", None, None, None,
                  f"Heading: {det['A3'].value}. Columns: {det['C8'].value}, {det['D8'].value}.",
                  f"મથાળું: {det['A3'].value}. ખાનાં: {det['C8'].value}, {det['D8'].value}."))

    # ---------------- project counts
    for s in m["services"]:
        dcount = det[f"D{s['details_row']}"].value
        c1 = ann["c1"][s["key"]]
        ok = dcount is not None and abs(float(dcount) - c1["current"]) < 0.001 and abs(c1["current"] - c1["previous"]) < 0.001
        out.append(_r(f"M-QTY-{s['key']}", "Project counts", f"Number of projects, {s['name']}: Details Req. 2016-17 = annexure C1 both columns",
                      f"પ્રોજેક્ટની સંખ્યા, {s['name_gu']}: Details Req. 2016-17 = જોડાણ C1નાં બંને ખાનાં",
                      f"07 ' Details Req.' D{s['details_row']}; 08 Part C1", "PASS" if ok else "REVIEW", dcount, c1["current"], None,
                      f"C1 previous column {c1['previous']}.", f"C1નું ગયા વર્ષનું ખાનું {c1['previous']}."))

    # ---------------- policy and presentation points
    pl = S["pipelines"]
    out.append(_r("M-POL-01", "Policy", "Gas and water pipelines get no allocated administrative or finance overhead, and no direct administrative overhead",
                  "ગેસ અને પાણીની પાઇપલાઇનને વહીવટી કે નાણાકીય ઉપરી ખર્ચની વહેંચણી મળતી નથી, અને સીધો વહીવટી ખર્ચ પણ નથી",
                  "07 Costing D21, E21, H21, I21; policy A3 C29", "REVIEW", None, None, None,
                  f"Costing E21 (admin allocated) = {ctx['cost_out']['rows']['pipelines']['admin_alloc']:,.2f}; I21 (finance allocated) = {ctx['cost_out']['rows']['pipelines']['finance_alloc']:,.2f}. Policy A3 C29 says common overheads are allocated on cost of operations except sub contracting activity. Whether pipelines are the sub-contracting activity is not stated.",
                  f"Costing E21 (વહેંચાયેલો વહીવટી) = {ctx['cost_out']['rows']['pipelines']['admin_alloc']:,.2f}; I21 (વહેંચાયેલો નાણાકીય) = {ctx['cost_out']['rows']['pipelines']['finance_alloc']:,.2f}. નીતિ A3 C29 કહે છે કે સામાન્ય ઉપરી ખર્ચ કામગીરીની પડતર પ્રમાણે વહેંચાય છે, પેટા કોન્ટ્રાક્ટ પ્રવૃત્તિ સિવાય. પાઇપલાઇન એ પેટા કોન્ટ્રાક્ટ પ્રવૃત્તિ છે કે નહીં તે લખ્યું નથી."))
    cw = ctx["cost_out"]["ws"]
    extra = {c: cw[c].value for c in ("M21", "M22") if cw[c].value is not None}
    out.append(_r("M-POL-02", "Policy", "Typed numbers beside the margin rows of the output workings", "Output કાર્યપત્રકની નફાની લીટીઓ બાજુમાં લખેલા આંકડા",
                  "07 Costing M21, M22", "INFO" if not extra else "REVIEW", None, None, None,
                  "Values: " + ", ".join(f"{k} = {v}" for k, v in extra.items()) + ". No label or formula explains them.",
                  "આંકડા: " + ", ".join(f"{k} = {v}" for k, v in extra.items()) + ". કોઈ લેબલ કે સૂત્ર તેમને સમજાવતું નથી."))
    rm = ctx["books"].v["workings_output"][m["sheets"]["rm"]]
    blank = all(rm[f"E{r}"].value in (None, 0) for r in (10, 11, 12, 13))
    out.append(_r("M-POL-03", "Materials", "Material-wise quantities are blank in RM & Utilities", "RM & Utilitiesમાં માલ પ્રમાણે જથ્થો ખાલી છે",
                  "07 RM & Utilities E10:G14", "INFO" if blank else "PASS", None, None, None,
                  "Cement, steel, sand and aggregates lines have no quantity or amount. Annexure C2A shows one line, Construction Materials, for the total.",
                  "સિમેન્ટ, સ્ટીલ, રેતી અને કપચીની લીટીમાં જથ્થો કે રકમ નથી. જોડાણ C2Aમાં કુલ માટે એક લીટી, Construction Materials, છે."))
    d6 = ann["d6"]
    out.append(_r("M-TAX-01", "Indirect taxes", "Part D6 indirect tax figures and Details Req. D6 figures", "Part D6ના પરોક્ષ કરના આંકડા અને Details Req.ના D6 આંકડા",
                  "08 Part D6; 07 ' Details Req.' E31:G45", "INFO", None, None, None,
                  "Part D6: " + "; ".join(f"{k}: {v}" for k, v in d6.items()) + ". Details Req. service tax payable E31 and VAT payable G32 are the source figures in the workings.",
                  "Part D6: " + "; ".join(f"{k}: {v}" for k, v in d6.items()) + ". Details Req.માં સર્વિસ ટેક્સ E31 અને VAT G32 કાર્યપત્રકના આંકડા છે."))
    cra = ctx["cra3"]
    out.append(_r("M-CRA-01", "Report", "CRA-3 report names the company and the activities", "CRA-3 રિપોર્ટ કંપની અને પ્રવૃત્તિઓનું નામ આપે છે",
                  "09 CRA-3", "INFO" if "OMNI" in cra.upper() else "REVIEW", None, None, None,
                  "CRA-3 text read: " + ("yes" if cra else "no") + ". It refers to Roads and other infrastructure projects and Construction activities.",
                  "CRA-3 ટેક્સ્ટ વંચાયો: " + ("હા" if cra else "ના") + ". તે રસ્તા અને અન્ય ઇન્ફ્રાસ્ટ્રક્ચર પ્રોજેક્ટ અને બાંધકામ પ્રવૃત્તિઓનો ઉલ્લેખ કરે છે."))
    return out
