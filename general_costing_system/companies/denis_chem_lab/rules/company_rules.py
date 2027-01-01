#!/usr/bin/env python3
"""Rule engine for Denis Chem Lab Limited (DRAFT FOR CMA REVIEW).

Company-specific checks for Denis Chem Lab. General checks are listed in
rule_engine/general_checks.json; the shared rule engine marks each result as
general or company by its id.

  PASS    - check holds
  FAIL    - check does not hold (mismatch is reported, never hidden)
  REVIEW  - needs a CMA decision, or the files disagree
  INFO    - observation, or a check that cannot run because data is missing
"""

TOL_RS = 1.0
TOL_QTY = 0.01


def _r(rid, group, en, gu, source, status, expected=None, actual=None, diff=None, note_en="", note_gu=""):
    return {"id": rid, "group": group, "check_en": en, "check_gu": gu, "source": source, "status": status,
            "expected": expected, "actual": actual, "difference": diff, "note_en": note_en, "note_gu": note_gu}


def _eq(rid, group, en, gu, source, expected, actual, tol=TOL_RS, note_en="", note_gu="", fail_status="FAIL"):
    if expected is None or actual is None:
        return _r(rid, group, en, gu, source, "REVIEW", expected, actual, None,
                  note_en or "Value missing.", note_gu or "આંકડો મળ્યો નથી.")
    d = actual - expected
    st = "PASS" if abs(d) <= tol else fail_status
    return _r(rid, group, en, gu, source, st, expected, actual, d, note_en, note_gu)


def run_rules(ctx):
    b = ctx["books"]
    ctrl = ctx["control"]
    prod = ctx["products"]
    rec = ctx["reconciliation"]
    out = ctx["company_outputs"]
    m = ctx["mapping"]
    R = []
    g = prod["groups"]
    cr = rec["company_reco"]

    # ---------------- inputs
    R.append(_r("R-IN-01", "inputs", "All 5 source files named in the mapping are present and readable",
                "મેપિંગમાં નામ આપેલી બધી 5 સ્ત્રોત ફાઇલ હાજર છે અને વાંચી શકાય છે", "data/company_source/",
                "PASS" if not b.missing else "FAIL", 5, 5 - len(b.missing), None,
                "Missing: " + ", ".join(b.missing) if b.missing else "", "ખૂટે છે: " + ", ".join(b.missing) if b.missing else ""))
    tb = out["tb_grand_total"]
    R.append(_eq("R-IN-02", "inputs", "Trial balance: grand total debit = grand total credit",
                 "ટ્રાયલ બેલેન્સ: કુલ ઉધાર = કુલ જમા", "05_financial_statements_trial_balance.xlsx, '020618 Trial Balance' Grand Total row",
                 tb["debit"] if tb else None, tb["credit"] if tb else None))
    R.append(_r("R-IN-03", "inputs", "Sales ledgers: none were supplied for this company, so the ledger line check cannot run",
                "વેચાણ ખાતાં: આ કંપનીનાં વેચાણ ખાતાં મળ્યાં નથી, તેથી ખાતાની લીટીઓની તપાસ થઈ શકતી નથી", "supplied files", "INFO",
                note_en="Sales quantities come from the Costing sheet of the workings.",
                note_gu="વેચાણનો જથ્થો કાર્યપત્રકના Costing પત્રકમાંથી લીધો છે."))
    bad_hash = [k for k, v in ctx["hash_check"].items() if v != "OK"]
    R.append(_r("R-IN-04", "inputs", "Source file copies match the SHA256SUMS written when they were copied",
                "સ્ત્રોત ફાઇલની નકલો, નકલ કરતી વખતે લખેલા SHA256SUMS સાથે મળે છે", "data/company_source/SHA256SUMS",
                "PASS" if not bad_hash else "FAIL", len(ctx["hash_check"]), len(ctx["hash_check"]) - len(bad_hash)))
    R.append(_r("R-IN-05", "inputs", "The annexure links to external workbooks that were not supplied",
                "જોડાણ બહારની વર્કબુક સાથે જોડાયેલું છે, જે મળી નથી", "01_cost_audit_annexure.xlsx external links", "REVIEW",
                note_en="Linked files: " + "; ".join(out["annexure_external_links"]) + ". The annexure figures are cached values from those files.",
                note_gu="જોડાયેલી ફાઇલો: " + "; ".join(out["annexure_external_links"]) + ". જોડાણના આંકડા તે ફાઇલોમાંથી સાચવેલા છે."))

    # ---------------- Control allocation
    R.append(_r("R-CTL-01", "allocation", "Control primary allocation rebuilt from the P&L column and bases matches the Control sheet",
                "P&L ખાના અને આધાર પરથી ફરી કરેલી Controlની પ્રાથમિક વહેંચણી Control પત્રક સાથે મળે છે", "03_costing_workings.xlsx, Control G8:U164",
                "PASS" if not ctrl["primary_diffs"] else "FAIL", 0, len(ctrl["primary_diffs"])))
    R.append(_r("R-CTL-02", "allocation", "Net by department (row 166) matches",
                "વિભાગ પ્રમાણે ચોખ્ખી રકમ (લીટી 166) મળે છે", "Control row 166",
                "PASS" if not ctrl["net_diffs"] else "FAIL", 0, len(ctrl["net_diffs"])))
    R.append(_r("R-CTL-03", "allocation", "Secondary allocation of service departments (power, borewell, RO, DM, boiler, WFI, ETP, factory overheads) matches",
                "સેવા વિભાગોની બીજી વહેંચણી (પાવર, બોરવેલ, RO, DM, બોઇલર, WFI, ETP, ફેક્ટરી ઓવરહેડ) મળે છે", "Control rows 178-206",
                "PASS" if not ctrl["secondary_diffs"] else "FAIL", 0, len(ctrl["secondary_diffs"])))
    R.append(_r("R-CTL-04", "allocation", "Final cost of Glass, Plastic and Aqua Pulse (row 219) matches",
                "ગ્લાસ, પ્લાસ્ટિક અને એક્વા પલ્સની આખરી પડતર (લીટી 219) મળે છે", "Control row 219",
                "PASS" if not ctrl["final_diffs"] else "FAIL", 0, len(ctrl["final_diffs"])))
    errs = ctrl["errors"]
    ref = [e for e in errs if e["error"] == "#REF!"]
    R.append(_r("R-CTL-05", "allocation", "Error cells in the workings (#REF!, #DIV/0!, #VALUE!)",
                "કાર્યપત્રકમાં ભૂલવાળાં ખાનાં (#REF!, #DIV/0!, #VALUE!)", "Workings Control, Costing, CC Old",
                "REVIEW" if errs else "PASS", 0, len(errs), None,
                f"{len(errs)} error cells, of which {len(ref)} are #REF!: " + ", ".join(f"{e['sheet']}!{e['cell']} {e['error']}" for e in errs),
                f"{len(errs)} ભૂલવાળાં ખાનાં, જેમાંથી {len(ref)} #REF! છે: " + ", ".join(f"{e['sheet']}!{e['cell']} {e['error']}" for e in errs)))
    side = ctrl["side_block_errors"]
    R.append(_r("R-CTL-06", "allocation", "The side block AB:AE of the Control sheet shows #REF! on the total rows",
                "Control પત્રકના AB:AE બાજુના ભાગમાં કુલની લીટીઓ પર #REF! છે", "Control AB8:AE8, AB22:AE22, AB164:AE164, AB166:AE166",
                "REVIEW" if side else "PASS", 0, len(side), None,
                "The side block cannot be rebuilt or checked.", "બાજુનો ભાગ ફરી ગણી કે તપાસી શકાતો નથી."))

    # ---------------- product costing
    bad = [x for x in prod["comparison"] if not x["match"]]
    R.append(_r("R-PRD-01", "product", "Product costing rebuilt from typed inputs and Control pools matches the Costing sheet (tolerance Rs. 1)",
                "લખેલા ઇનપુટ અને Controlની રકમ પરથી ફરી ગણેલી ઉત્પાદન પડતર Costing પત્રક સાથે મળે છે (મર્યાદા ₹1)", "Costing product rows",
                "PASS" if not bad else "FAIL", len(prod["comparison"]), len(prod["comparison"]) - len(bad), None,
                f"{len(prod['comparison'])} values compared.", f"{len(prod['comparison'])} આંકડા સરખાવ્યા."))
    cbad = [x for x in ctx["ceta_comparison"] if not x["match"]]
    R.append(_r("R-PRD-02", "product", "CETA Wise summary rebuilt matches the workings CETA Wise sheet",
                "ફરી ગણેલો CETA Wise સારાંશ કાર્યપત્રકના CETA Wise પત્રક સાથે મળે છે", "CETA Wise rows 14-17",
                "PASS" if not cbad else "FAIL", len(ctx["ceta_comparison"]), len(ctx["ceta_comparison"]) - len(cbad)))
    R.append(_eq("R-PRD-03", "product", "Raw material of all product rows = Control raw material consumed (C26)",
                 "બધી ઉત્પાદન લીટીનો કાચો માલ = Controlનો વપરાયેલો કાચો માલ (C26)", "Control!C26",
                 ctrl["rm_consumed"], sum(d["rm"] for d in prod["rows"].values())))
    R.append(_eq("R-PRD-04", "product", "Packing of all product rows = Control packing materials (C28)",
                 "બધી ઉત્પાદન લીટીનું પૅકિંગ = Controlનું પૅકિંગ મટિરિયલ (C28)", "Control!C28",
                 ctrl["packing_consumed"], sum(d["packing"] for d in prod["rows"].values())))
    R.append(_eq("R-PRD-05", "product", "Conversion cost of all product rows = Glass + Plastic + Aqua Pulse cost",
                 "બધી ઉત્પાદન લીટીની રૂપાંતર પડતર = ગ્લાસ + પ્લાસ્ટિક + એક્વા પલ્સની પડતર", "Control row 219",
                 sum(ctrl["production_cost"].values()), sum(d["conversion"] for d in prod["rows"].values())))
    R.append(_eq("R-PRD-06", "product", "Admin overhead of all product rows = admin pool (F253)",
                 "બધી ઉત્પાદન લીટીનું વહીવટી ઓવરહેડ = વહીવટી રકમ (F253)", "Control!F253",
                 ctrl["admin_pool"], sum(d["admin"] for d in prod["rows"].values())))
    R.append(_eq("R-PRD-07", "product", "Financial overhead of all product rows = financial pool (C255)",
                 "બધી ઉત્પાદન લીટીનું નાણાકીય ઓવરહેડ = નાણાકીય રકમ (C255)", "Control!C255",
                 ctrl["finance_pool"], sum(d["finance"] for d in prod["rows"].values())))
    sell = sum(d["selling"] for d in prod["rows"].values())
    R.append(_eq("R-PRD-08", "product", "Selling overhead of all product rows = selling pool (F254)",
                 "બધી ઉત્પાદન લીટીનું વેચાણ ઓવરહેડ = વેચાણ રકમ (F254)", "Control!F254; Costing AH300 adds +4",
                 ctrl["selling_pool"], sell, fail_status="REVIEW",
                 note_en="The Costing sheet adds a fixed +4 to the job-work row AH300 and takes the job amount out before spreading the rest to row 21. The product rows still match the Costing sheet one by one.",
                 note_gu="Costing પત્રક જોબ વર્કની લીટી AH300માં +4 ઉમેરે છે અને લીટી 21 પર બાકીની રકમ વહેંચતાં પહેલાં જોબની રકમ બાદ કરે છે. છતાં ઉત્પાદનની લીટીઓ Costing પત્રક સાથે એક એક કરીને મળે છે."))
    R.append(_eq("R-PRD-09", "product", "Net sales of all product rows = Control sales (E227) + conversion charges (E226)",
                 "બધી ઉત્પાદન લીટીનું ચોખ્ખું વેચાણ = Controlનું વેચાણ (E227) + કન્વર્ઝન ચાર્જ (E226)", "Control!E227, E226",
                 ctrl["sales_direct"] + ctrl["conversion_income"], prod["totals"]["net_sales"]))
    for key, d in g.items():
        R.append(_eq(f"R-QTY-01-{key}", "quantity", f"{d['name']}: production in annexure B1 = workings CETA Wise production",
                     f"{d['name']}: જોડાણ B1નું ઉત્પાદન = કાર્યપત્રક CETA Wiseનું ઉત્પાદન", "Annexure B1 row 22; CETA Wise column C",
                     d["production_qty"], out["b1"][key]["production"], TOL_QTY))
        R.append(_eq(f"R-QTY-02-{key}", "quantity", f"{d['name']}: quantity sold in annexure B1 = workings CETA Wise sold",
                     f"{d['name']}: જોડાણ B1નો વેચાયેલો જથ્થો = કાર્યપત્રક CETA Wiseનો વેચાયેલો જથ્થો", "Annexure B1 row 49; CETA Wise column I",
                     d["sold_qty"], out["b1"][key]["sold"], TOL_QTY))
    R.append(_r("R-QTY-03", "quantity", "Installed capacity in annexure B1 compared with total production",
                "જોડાણ B1ની સ્થાપિત ક્ષમતા અને કુલ ઉત્પાદનની સરખામણી", "Annexure B1 C15", "INFO",
                out["b1"]["capacity"], prod["totals"]["production_qty"], None,
                "Observation only; capacity utilisation was not recomputed as a standard.",
                "ફક્ત નોંધ; ક્ષમતાના ઉપયોગની ટકાવારી ધોરણ તરીકે ફરી ગણી નથી."))

    # ---------------- reconciliation
    R.append(_eq("R-REC-01", "reconciliation", "Rebuilt cost profit, own products = workings Reco D8",
                 "ફરી ગણેલો પોતાના ઉત્પાદનનો પડતર નફો = કાર્યપત્રક Reco D8", "Reco!D8", cr["own"], rec["cost_profit_own"]))
    R.append(_eq("R-REC-02", "reconciliation", "Rebuilt cost profit, job work = workings Reco D9",
                 "ફરી ગણેલો જોબ વર્કનો પડતર નફો = કાર્યપત્રક Reco D9", "Reco!D9", cr["job"], rec["cost_profit_job"]))
    R.append(_eq("R-REC-03", "reconciliation", "Rebuilt financial profit from the reconciliation = workings Reco D32",
                 "મેળમાંથી ફરી ગણેલો નાણાકીય નફો = કાર્યપત્રક Reco D32", "Reco!D32", cr["financial"], rec["financial_profit_rebuilt"]))
    R.append(_eq("R-REC-04", "reconciliation", "Workings Reco: financial profit (D32) = revised margin as per Control (D33); check D34 should be zero",
                 "કાર્યપત્રક Reco: નાણાકીય નફો (D32) = Control મુજબ સુધારેલો નફો (D33); તપાસ D34 શૂન્ય હોવી જોઈએ", "Reco!D32:D34",
                 0.0, cr["check"], fail_status="FAIL",
                 note_en="The workings reconciliation does not close.", note_gu="કાર્યપત્રકનો મેળ બંધ થતો નથી."))
    d2 = out["d2"]
    R.append(_eq("R-REC-05", "reconciliation", "Annexure D2: financial profit = revised margin; check should be zero",
                 "જોડાણ D2: નાણાકીય નફો = સુધારેલો નફો; તપાસ શૂન્ય હોવી જોઈએ", "Annexure D2 D36:D38",
                 0.0, d2["check"], tol=0.005, fail_status="REVIEW",
                 note_en="Difference is small (about Rs. 0.41) but not zero.", note_gu="તફાવત નાનો છે (લગભગ ₹0.41) પણ શૂન્ય નથી."))
    R.append(_eq("R-REC-06", "reconciliation", "Annexure D2 revised margin = current Control revised margin (C166)",
                 "જોડાણ D2નો સુધારેલો નફો = હાલના Controlનો સુધારેલો નફો (C166)", "Annexure D2 D37; Control!C166",
                 ctrl["revised_margin"], d2["revised_margin"], fail_status="FAIL",
                 note_en="The annexure revised margin does not agree with the supplied workings Control sheet.",
                 note_gu="જોડાણનો સુધારેલો નફો આપેલા કાર્યપત્રકના Control પત્રક સાથે મળતો નથી."))

    # ---------------- annexure vs workings
    for key, d in g.items():
        a = out["d1"][key]
        R.append(_eq(f"R-ANN-01-{key}", "annexure", f"{d['name']}: annexure D1 margin = workings CETA Wise margin",
                     f"{d['name']}: જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો", "Annexure D1; CETA Wise column P",
                     d["margin"], a["margin"], fail_status="FAIL"))
        R.append(_eq(f"R-ANN-02-{key}", "annexure", f"{d['name']}: annexure B2 cost of sales = workings CETA Wise cost of sales",
                     f"{d['name']}: જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર", "Annexure B2 G46; CETA Wise column N",
                     d["cost_of_sales"], out["b2"][key]["cost_of_sales"], fail_status="FAIL"))
    R.append(_eq("R-ANN-03", "annexure", "Annexure D1 total margin = rebuilt total margin from the workings",
                 "જોડાણ D1નો કુલ નફો = કાર્યપત્રક પરથી ફરી ગણેલો કુલ નફો", "Annexure D1 E18",
                 prod["totals"]["margin"], out["d1"]["total"]["margin"], fail_status="FAIL"))
    R.append(_eq("R-ANN-04", "annexure", "Annexure D2 financial profit = workings Reco financial profit",
                 "જોડાણ D2નો નાણાકીય નફો = કાર્યપત્રક Recoનો નાણાકીય નફો", "Annexure D2 D36; Reco D32",
                 cr["financial"], d2["financial"], fail_status="FAIL"))
    same = all(abs(out["d1"][k]["sales"] - out["d1"][k]["prev_sales"]) <= TOL_RS and abs(out["d1"][k]["margin"] - out["d1"][k]["prev_margin"]) <= TOL_RS for k in out["d1"])
    R.append(_r("R-ANN-05", "annexure", "Annexure D1: the 2017-18 and 2016-17 columns hold different figures",
                "જોડાણ D1: 2017-18 અને 2016-17ના ખાનામાં અલગ આંકડા છે", "Annexure D1 columns C:E and F:H",
                "REVIEW" if same else "PASS", "different", "same figures" if same else "different", None,
                "The previous-year column repeats the current-year column." if same else "",
                "પાછલા વર્ષનો ખાનો ચાલુ વર્ષના ખાનાની નકલ છે." if same else ""))
    R.append(_eq("R-ANN-06", "annexure", "Annexure A4 net revenue = annexure D1 total sales",
                 "જોડાણ A4ની ચોખ્ખી આવક = જોડાણ D1નું કુલ વેચાણ", "Annexure A4 G18; D1 C18",
                 out["d1"]["total"]["sales"], out["a4"]["net_revenue"]))

    # ---------------- financial statements
    pl, cf = out["pnl"], out["cash_flow"]
    R.append(_eq("R-FIN-01", "financial", "Cash flow profit before tax = P&L profit before tax (year ended 31 March 2018)",
                 "રોકડ પ્રવાહનો કર પહેલાંનો નફો = P&Lનો કર પહેલાંનો નફો (31 માર્ચ 2018ના વર્ષનો)", "Cash Flow B8; P&L D19",
                 pl["pbt"], cf["pbt"]))
    R.append(_eq("R-FIN-02", "financial", "Workings Reco financial profit = P&L profit before tax, year ended 31 March 2018",
                 "કાર્યપત્રક Recoનો નાણાકીય નફો = 31 માર્ચ 2018ના વર્ષનો P&Lનો કર પહેલાંનો નફો", "Reco D32; P&L D19",
                 pl["pbt"], cr["financial"], fail_status="FAIL"))
    R.append(_eq("R-FIN-03", "financial", "Annexure D2 financial profit = P&L profit before tax, year ended 31 March 2018",
                 "જોડાણ D2નો નાણાકીય નફો = 31 માર્ચ 2018ના વર્ષનો P&Lનો કર પહેલાંનો નફો", "Annexure D2 D36; P&L D19",
                 pl["pbt"], d2["financial"], fail_status="FAIL"))
    R.append(_eq("R-FIN-04", "financial", "Annexure D2 financial profit = previous-year P&L profit before tax",
                 "જોડાણ D2નો નાણાકીય નફો = પાછલા વર્ષનો P&Lનો કર પહેલાંનો નફો", "Annexure D2 D36; P&L F19",
                 pl["prev_pbt"], d2["financial"], fail_status="REVIEW",
                 note_en="Shown to see which financial year the annexure figures are closer to. A difference does not by itself settle the year.",
                 note_gu="જોડાણના આંકડા કયા નાણાકીય વર્ષની વધુ નજીક છે તે જોવા બતાવ્યું છે. તફાવતથી વર્ષ નક્કી થતું નથી."))
    C = b.ws("workings", "control")
    c169 = C[m["control"]["pbt_difference_cell"]].value
    R.append(_r("R-FIN-05", "financial", "Control C169 shows the difference between profit before tax and Control net profit C166",
                "Control C169 કર પહેલાંના નફા અને Controlના ચોખ્ખા નફા C166 વચ્ચેનો તફાવત બતાવે છે", "Control!C169",
                "REVIEW" if isinstance(c169, (int, float)) and abs(c169) > TOL_RS else "PASS", 0.0, c169, c169,
                "No explanation of this difference is in the supplied files.", "આ તફાવતની સમજૂતી આપેલી ફાઇલોમાં નથી."))

    # ---------------- year
    labels = out["year_labels"]
    R.append(_r("D-YR-01", "year", "Year labels of the supplied files agree with each other",
                "આપેલી ફાઇલોમાં વર્ષનાં લખાણ એકબીજા સાથે મળે છે", "Annexure, A1-A3, workings, CRA-3, financial statements",
                "REVIEW", "one year", "conflicting labels", None,
                "; ".join(f"{x['where']}: {x['label'].strip()}" for x in labels) + ". The agent did not choose a year.",
                "; ".join(f"{x['where']}: {x['label'].strip()}" for x in labels) + ". Agentએ કોઈ વર્ષ પસંદ કર્યું નથી."))
    R.append(_r("D-YR-02", "year", "Annexure figures belong to the year in its header (1 April 2017 to 31 March 2018)",
                "જોડાણના આંકડા તેના મથાળાના વર્ષના (1 એપ્રિલ 2017થી 31 માર્ચ 2018) છે", "Annexure external links; D3, D4; financial notes",
                "REVIEW", None, None, None,
                "The annexure links to 'Denis Costing 16-17 KJM.xlsx' and 'Excise Return Summary 1617.xlsx'. Its D2 items (foreign exchange gain, sundry balances, rent, bad debts) and D4 paid-up capital agree with the previous-year figures in the financial statements, not with the year ended 31 March 2018. CMA to decide.",
                "જોડાણ 'Denis Costing 16-17 KJM.xlsx' અને 'Excise Return Summary 1617.xlsx' સાથે જોડાયેલું છે. તેના D2ની વિગતો (વિદેશી ચલણનો નફો, પરચૂરણ બાકી, ભાડું, ડૂબત લેણું) અને D4ની ભરપાઈ થયેલી મૂડી નાણાકીય પત્રકના પાછલા વર્ષના આંકડા સાથે મળે છે, 31 માર્ચ 2018ના વર્ષ સાથે નહીં. CMAએ નક્કી કરવાનું છે."))

    # ---------------- missing inputs
    for i, mi in enumerate(ctx["profile"].get("missing_inputs", []), 1):
        R.append(_r(f"D-MISS-{i:02d}", "missing", "Missing input: " + mi[0], "મળ્યું નથી: " + mi[1], "supplied files", "INFO",
                    note_en=mi[2], note_gu=mi[3]))
    return R
