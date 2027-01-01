#!/usr/bin/env python3
"""Rule engine for HK Ispat Private Limited, Godhra (DRAFT FOR CMA REVIEW).

Company-specific checks for HK Ispat. General checks are listed in
rule_engine/general_checks.json; the shared rule engine marks each result as
general or company by its id.

  PASS    - check holds
  FAIL    - check does not hold (mismatch is reported, never hidden)
  REVIEW  - needs a CMA decision, or the files disagree
  INFO    - observation, or a check that cannot run because data is missing
"""

TOL_RS = 1.0
TOL_QTY = 0.001


def _r(rid, group, en, gu, source, status, expected=None, actual=None, diff=None, note_en="", note_gu=""):
    return {"id": rid, "group": group, "check_en": en, "check_gu": gu, "source": source, "status": status,
            "expected": expected, "actual": actual, "difference": diff, "note_en": note_en, "note_gu": note_gu}


def _eq(rid, group, en, gu, source, expected, actual, tol=TOL_RS, note_en="", note_gu="", fail_status="FAIL"):
    if expected is None or actual is None:
        return _r(rid, group, en, gu, source, "REVIEW", expected, actual, None,
                  note_en or "Value missing.", note_gu or "આંકડો મળ્યો નથી.")
    d = actual - expected
    st = "PASS" if abs(d) <= tol else fail_status
    return _r(rid, group, en, gu, source, st, round(expected, 4), round(actual, 4), round(d, 4), note_en, note_gu)


def _num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def run_rules(ctx):
    b = ctx["books"]
    m = ctx["mapping"]
    inp = ctx["inputs"]
    L = inp["ledgers"]
    S = inp["stock"]
    ctrl = ctx["control"]
    qty = ctx["quantities"]
    prod = ctx["products"]
    rec = ctx["reconciliation"]
    an = ctx["annexure"]
    out = []
    C = b.ws("workings", "control")
    Q = b.ws("workings", "qty")
    K = b.ws("workings", "costing")

    # ---------------- inputs and source files
    missing = b.missing
    out.append(_r("R-IN-01", "inputs", "All 13 source files named in the mapping are present and readable",
                  "મેપિંગમાં નામ આપેલી બધી 13 સ્ત્રોત ફાઇલ હાજર છે અને વાંચી શકાય છે", "data/company_source/",
                  "PASS" if not missing else "FAIL", len(m["files"]), len(m["files"]) - len(missing), None,
                  "Missing: " + ", ".join(missing) if missing else "4 supplied output files (annexure, policy .xls and its converted copy, workings, CRA-3) and 8 supplied input files.",
                  ("ખૂટે છે: " + ", ".join(missing)) if missing else "આપેલી 4 output ફાઇલ (જોડાણ, પૉલિસી .xls અને તેની ફેરવેલી નકલ, કાર્યપત્રક, CRA-3) અને 8 input ફાઇલ."))
    hc = ctx["hash_check"]
    bad = [k for k, v in hc.items() if v != "OK"]
    out.append(_r("R-IN-04", "inputs", "Source file copies are unchanged (SHA256SUMS)", "સ્ત્રોત ફાઇલની નકલ બદલાઈ નથી (SHA256SUMS)",
                  "data/company_source/SHA256SUMS", "PASS" if not bad else "FAIL", len(hc), len(hc) - len(bad), None,
                  "Changed: " + ", ".join(bad) if bad else "", "બદલાયેલ: " + ", ".join(bad) if bad else ""))
    out.append(_r("R-IN-02", "inputs", "Trial balance: total debit equals total credit", "ટ્રાયલ બેલેન્સ: કુલ ઉધાર કુલ જમા જેટલી છે",
                  "supplied files", "INFO", None, None, None,
                  "No trial balance or financial statements were supplied for HK Ispat. The Control P&L column cannot be checked against a trial balance.",
                  "HK Ispatનું ટ્રાયલ બેલેન્સ કે નાણાકીય પત્રકો મળ્યાં નથી. Controlના P&L ખાનાને ટ્રાયલ બેલેન્સ સાથે તપાસી શકાતું નથી."))
    for key, lg in L.items():
        gt = lg["grand_total"] or {}
        gq = gt.get("Quantity")
        gv = None
        for h in ("Gross Total",):
            if h in gt:
                gv = gt[h]
        ok_q = gq is not None and abs(lg["qty"] - gq) <= 0.001
        ok_v = gv is not None and abs(lg["sums"].get("Gross Total", 0) - gv) <= TOL_RS
        st = "PASS" if (ok_q and ok_v) else "FAIL"
        out.append(_r(f"R-IN-03-{key}", "inputs", f"{lg['file']}: sum of lines equals its Grand Total (quantity and gross total)",
                      f"{lg['file']}: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ)",
                      f"{lg['file']} '{lg['sheet']}'", st, gq, lg["qty"], None if gq is None else round(lg["qty"] - gq, 4),
                      f"{lg['lines']} lines, {lg['date_from']} to {lg['date_to']}; gross total lines {lg['sums'].get('Gross Total')} vs Grand Total {gv}.",
                      f"{lg['lines']} લીટી, {lg['date_from']} થી {lg['date_to']}; લીટીઓની કુલ રકમ {lg['sums'].get('Gross Total')}, Grand Total {gv}."))

    # ---------------- raw material from inputs
    rmq_in = L["rm_purchase_apr_jun"]["qty"] + L["rm_purchase_gst"]["qty"]
    out.append(_eq("R-QTY-01-RM", "quantities", "Raw material purchases: Apr-Jun ledger + GST ledger quantity = Qty C8",
                   "કાચા માલની ખરીદી: એપ્રિલ-જૂન ખાતું + GST ખાતાનો જથ્થો = Qty C8",
                   "12_input_raw_material_purchase_apr_jun.xlsx, 06_input_raw_material_purchase_gst_18.xlsx, Qty!C8",
                   qty["rm_purchase"], rmq_in, TOL_QTY,
                   f"{L['rm_purchase_apr_jun']['qty']} + {L['rm_purchase_gst']['qty']} MT.",
                   f"{L['rm_purchase_apr_jun']['qty']} + {L['rm_purchase_gst']['qty']} MT."))
    rmv_in = L["rm_purchase_apr_jun"]["sums"].get("RAW MATERAIL (Purchase)", 0) + L["rm_purchase_gst"]["sums"].get("Raw Material Purchase - GST - 18%", 0)
    out.append(_eq("R-TB-RM", "inputs", "Raw material purchase value: Apr-Jun ledger + GST ledger = Control C11",
                   "કાચા માલની ખરીદીની રકમ: એપ્રિલ-જૂન ખાતું + GST ખાતું = Control C11",
                   "input ledgers, Control!C11", _num(C["C11"].value), rmv_in, TOL_RS))
    prn = inp["purchase_register_notes"]
    out.append(_eq("R-TB-RM-PR", "inputs", "Purchase Register note H3314 (RM Apr-Jun + GST) = Control C11",
                   "Purchase Registerની નોંધ H3314 (કાચો માલ એપ્રિલ-જૂન + GST) = Control C11",
                   "10_input_purchase_register.xlsx H3314, Control!C11", _num(C["C11"].value), _num(prn["rm_total"]), TOL_RS))
    out.append(_eq("R-QTY-01-STOCK", "quantities", "Stock Summary raw material inward quantity = Qty C8 purchases",
                   "સ્ટોક સારાંશમાં કાચા માલની આવકનો જથ્થો = Qty C8 ખરીદી", "08_input_stock_summary.xlsx E32, Qty!C8",
                   qty["rm_purchase"], _num(S["rm_inward_qty"]), TOL_QTY))
    out.append(_eq("R-QTY-02", "quantities", "Raw material consumed = opening + purchases - returns - closing (Qty C16)",
                   "વપરાયેલો કાચો માલ = શરૂઆત + ખરીદી - પરત - અંતિમ સ્ટોક (Qty C16)", "Qty!C6:C16",
                   qty["rm_consumed"], qty["rebuilt_rm_consumed"], TOL_QTY))
    out.append(_eq("R-QTY-03", "quantities", "Stock Summary raw material outward quantity = Qty C16 consumption",
                   "સ્ટોક સારાંશમાં કાચા માલની જાવકનો જથ્થો = Qty C16 વપરાશ", "08_input_stock_summary.xlsx H32, Qty!C16",
                   qty["rm_consumed"], _num(S["rm_outward_qty"]), TOL_QTY))
    out.append(_r("R-QTY-05-BURN", "quantities", "Burning loss (consumption - net production) is not negative",
                  "બર્નિંગ લૉસ (વપરાશ - ચોખ્ખું ઉત્પાદન) ઋણ નથી", "Qty!C16:C21",
                  "PASS" if qty["rebuilt_burning_loss"] >= -TOL_QTY else "FAIL", 0, round(qty["rebuilt_burning_loss"], 3), None,
                  f"Burning loss {qty['burning_loss']:.3f} MT, {Q['C21'].value * 100:.4f}% of consumption.",
                  f"બર્નિંગ લૉસ {qty['burning_loss']:.3f} MT, વપરાશના {Q['C21'].value * 100:.4f}%."))
    for p in m["products"]:
        s = qty["sizes"][p["key"]]
        out.append(_eq(f"R-QTY-06-{p['key']}", "quantities", f"{p['name']}: production + opening - closing = quantity sold",
                       f"{p['name']}: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો", f"Qty row {p['qty_row']}",
                       s["sales"], s["rebuilt_sales"], TOL_QTY))
    cz = qty["check_zero"]
    out.append(_r("R-QTY-07", "quantities", "Qty C34 'Check to be zero' (71,246 - scrap sales - finished goods sales) is zero",
                  "Qty C34 'Check to be zero' (71,246 - ભંગારનું વેચાણ - તૈયાર માલનું વેચાણ) શૂન્ય છે", "Qty!C34",
                  "PASS" if abs(cz) <= TOL_QTY else "REVIEW", 0, round(cz, 3), round(cz, 3),
                  f"Finished goods sales {qty['fg_sales']} + scrap sales {qty['scrap_sales']} = {qty['fg_sales'] + qty['scrap_sales']} MT, against 71,246 MT typed in the check. Annexure B1 N43 shows the same 0.335.",
                  f"તૈયાર માલનું વેચાણ {qty['fg_sales']} + ભંગારનું વેચાણ {qty['scrap_sales']} = {qty['fg_sales'] + qty['scrap_sales']} MT, જ્યારે તપાસમાં 71,246 MT લખેલ છે. જોડાણ B1 N43માં પણ એ જ 0.335 છે."))

    # ---------------- stock summary vs workings, size-wise
    for p in m["products"]:
        k = p["key"]
        s = qty["sizes"][k]
        ss = S["sizes"][k]
        diffs = []
        for f_ss, f_q, lab in (("inward", "production", "production"), ("opening", "opening", "opening"), ("closing", "closing", "closing"), ("outward", "sales", "sales")):
            if abs(ss[f_ss] - s[f_q]) > TOL_QTY:
                diffs.append(f"{lab}: stock summary {ss[f_ss]} vs Qty {round(s[f_q], 3)}")
        out.append(_r(f"R-STK-{k}", "quantities", f"{p['name']}: Stock Summary quantities agree with Qty sheet",
                      f"{p['name']}: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે", f"08_input_stock_summary.xlsx row {m['inputs']['stock']['size_rows'][k]}, Qty row {p['qty_row']}",
                      "PASS" if not diffs else "REVIEW", None, None, None,
                      "; ".join(diffs) if diffs else "", "; ".join(diffs) if diffs else ""))
    fg_open_ss = _num(S["fg_opening_qty"]) + _num(S["kay2_opening_qty"])
    out.append(_eq("R-STK-FG-OPEN", "quantities", "Stock Summary finished goods opening + Kay 2 opening = Qty C27 opening finished goods",
                   "સ્ટોક સારાંશનો તૈયાર માલનો શરૂઆતનો સ્ટોક + Kay 2નો શરૂઆતનો સ્ટોક = Qty C27", "Stock Summary B13, B25; Qty!C27",
                   qty["fg_opening"], fg_open_ss, TOL_QTY,
                   f"{S['fg_opening_qty']} + {S['kay2_opening_qty']} MT.", f"{S['fg_opening_qty']} + {S['kay2_opening_qty']} MT."))
    out.append(_eq("R-STK-FG-PROD", "quantities", "Stock Summary finished goods inward quantity = Qty C25 finished goods production",
                   "સ્ટોક સારાંશમાં તૈયાર માલની આવક = Qty C25 તૈયાર માલનું ઉત્પાદન", "Stock Summary E13; Qty!C25",
                   qty["fg_production"], _num(S["fg_inward_qty"]), TOL_QTY, fail_status="REVIEW",
                   note_en="Stock summary inward 67,910.468 MT; Qty production 67,929.918 MT, which includes 19.45 MT added to TMT 8 MM production (Qty E42 = 18536.415+19.45).",
                   note_gu="સ્ટોક સારાંશની આવક 67,910.468 MT; Qtyનું ઉત્પાદન 67,929.918 MT, જેમાં TMT 8 MMના ઉત્પાદનમાં ઉમેરેલા 19.45 MT છે (Qty E42 = 18536.415+19.45)."))

    # ---------------- sales from inputs
    s4 = L["sales_4pct"]["voucher_types"]
    sgst = L["sales_gst_register"]
    inter = L["sales_interstate"]
    sales_net_inputs = s4.get("Excise-Sales", {}).get("cols", {}).get("Sales @ 4%", 0) + sgst["sums"].get("Sales - GST - 18%", 0) + sgst["sums"].get("Sales ( Inter State ) - 18%", 0)
    net_fg_scrap = qty["sales_block"]["total_net"]
    out.append(_eq("R-SAL-04", "sales", "Net sales in input ledgers (Sales @ 4% Excise-Sales + GST register local + inter-state) = net sales of finished goods and scrap (Qty J61)",
                   "input ખાતાંનું ચોખ્ખું વેચાણ (Sales @ 4% Excise-Sales + GST રજિસ્ટર સ્થાનિક + આંતરરાજ્ય) = તૈયાર માલ અને ભંગારનું ચોખ્ખું વેચાણ (Qty J61)",
                   "11_input_sales_4pct.xlsx, 05_input_sales_gst_register.xlsx, Qty!J61", net_fg_scrap, sales_net_inputs, TOL_RS, fail_status="REVIEW"))
    out.append(_eq("R-SAL-03-INTERSTATE", "sales", "Inter-state sales ledger = inter-state column of the Sales GST Register",
                   "આંતરરાજ્ય વેચાણ ખાતું = Sales GST Registerનું આંતરરાજ્ય ખાનું", "09 and 05",
                   sgst["sums"].get("Sales ( Inter State ) - 18%", 0), inter["sums"].get("Sales ( Inter State ) - 18%", 0), TOL_RS))
    gl = L["sales_gst_ledger"]["voucher_types"]
    out.append(_eq("R-SAL-03-GSTLEDGER", "sales", "Sales GST 18% ledger, voucher 'Sales -GST' = Sales GST Register local sales column",
                   "Sales GST 18% ખાતું, 'Sales -GST' વાઉચર = Sales GST Registerનું સ્થાનિક વેચાણ ખાનું", "07 and 05",
                   sgst["sums"].get("Sales - GST - 18%", 0), gl.get("Sales -GST", {}).get("cols", {}).get("Sales - GST - 18%", 0), TOL_RS))
    trading_in = s4.get("EXCISE - SALES ( TRADING)", {}).get("cols", {}).get("Sales @ 4%", 0) + gl.get("Sales Trading GST-18%", {}).get("cols", {}).get("Sales - GST - 18%", 0)
    trading_net = _num(C["C116"].value) - _num(C["C29"].value)
    out.append(_eq("R-SAL-03-TRADING", "sales", "Trading sales in input ledgers (net of excise) = Control trading sales C116 less trading excise C29",
                   "input ખાતાંનું ટ્રેડિંગ વેચાણ (એક્સાઇઝ બાદ) = Controlનું ટ્રેડિંગ વેચાણ C116 બાદ ટ્રેડિંગ એક્સાઇઝ C29",
                   "11, 07, Control C116, C29", trading_net, trading_in, TOL_RS, fail_status="REVIEW"))
    qty_sales_inputs = s4.get("Excise-Sales", {}).get("qty", 0) + sgst["qty"]
    qty_sales_cost = qty["fg_sales"] + qty["scrap_sales"]
    out.append(_eq("R-SAL-01-QTY", "sales", "Sales quantity in input ledgers (Sales @ 4% Excise-Sales + Sales GST Register) = finished goods + scrap sales quantity",
                   "input ખાતાંનો વેચાણ જથ્થો (Sales @ 4% Excise-Sales + Sales GST Register) = તૈયાર માલ + ભંગારનો વેચાણ જથ્થો",
                   "11, 05, Qty C33, D33", qty_sales_cost, qty_sales_inputs, TOL_QTY, fail_status="REVIEW",
                   note_en="Ledgers have no product or size column, so size-wise sales cannot be checked from the inputs.",
                   note_gu="ખાતાંમાં ઉત્પાદન કે સાઇઝનું ખાનું નથી, તેથી input પરથી સાઇઝ પ્રમાણે વેચાણ તપાસી શકાતું નથી."))
    out.append(_eq("R-SAL-01-STOCK", "sales", "Stock Summary finished goods outward value = Qty H51 sales realisation as per stock summary",
                   "સ્ટોક સારાંશમાં તૈયાર માલની જાવકની રકમ = Qty H51 સ્ટોક સારાંશ પ્રમાણે વેચાણ", "Stock Summary J13; Qty H51",
                   _num(Q["H51"].value), _num(S["fg_outward_value"]), TOL_RS))

    # ---------------- control allocation
    nd = len(ctrl["diffs"])
    out.append(_r("R-ALC-01", "allocation", "Rebuilt Control allocation equals the company's Control sheet (columns D to K)",
                  "ફરી કરેલી Control વહેંચણી કંપનીના Control પત્રક સાથે મળે છે (D થી K ખાનાં)", "Control",
                  "PASS" if nd == 0 else "FAIL", 0, nd, nd, f"{nd} differences.", f"{nd} તફાવત."))
    chk = []
    for r in list(range(10, 127)):
        v = C[f"L{r}"].value
        if isinstance(v, (int, float)) and abs(v) > 0.01:
            chk.append(f"L{r}={v}")
    out.append(_r("R-ALC-02", "allocation", "Control check column L is zero on every row", "Controlનું તપાસ ખાનું L દરેક લીટીમાં શૂન્ય છે",
                  "Control column L", "PASS" if not chk else "FAIL", 0, len(chk), None, "; ".join(chk), "; ".join(chk)))
    shares = m["control"]["power"]["shares"]
    out.append(_eq("R-ALC-03", "allocation", "Power allocation shares 95% + 4% + 1% add to 100%", "પાવર વહેંચણીના હિસ્સા 95% + 4% + 1%નો સરવાળો 100% છે",
                   "Control F131, G131, I131", 1.0, sum(shares.values()), 0.0001))
    sd = len(ctrl["summary_diffs"])
    out.append(_r("R-ALC-04", "allocation", "Rebuilt cost pools (summary C154:C174) equal the Control summary",
                  "ફરી ગણેલા ખર્ચના કુલ આંકડા (સારાંશ C154:C174) Controlના સારાંશ સાથે મળે છે", "Control C154:C174",
                  "PASS" if sd == 0 else "FAIL", 0, sd, sd))
    out.append(_eq("R-ALC-05", "allocation", "Salary and wages split 82% manufacturing, 12% plant overheads, 6% admin",
                   "પગાર અને વેતનની વહેંચણી 82% ઉત્પાદન, 12% પ્લાન્ટ ઉપરી ખર્ચ, 6% વહીવટી", "Control F49, G49, I49",
                   _num(C["C49"].value), _num(C["F49"].value) + _num(C["G49"].value) + _num(C["I49"].value), TOL_RS))
    fi = _num(C["C26"].value)
    out.append(_eq("R-ALC-06", "allocation", "Freight inward: trading part D26 + manufacturing part F26 = C26",
                   "આવક માલનું ભાડું: ટ્રેડિંગ ભાગ D26 + ઉત્પાદન ભાગ F26 = C26", "Control C26, D26, F26",
                   fi, _num(C["D26"].value) + _num(C["E26"].value) + _num(C["F26"].value), TOL_RS))
    it = _num(C["C59"].value)
    out.append(_r("R-ALC-07", "allocation", "Interest on income tax is excluded from costing", "આવકવેરા પરનું વ્યાજ પડતરમાંથી બાકાત છે",
                  "Control C59, D59, K59; Reco D26", "REVIEW" if abs(it) > TOL_RS and abs(_num(C["D59"].value)) <= TOL_RS else "PASS",
                  0, it, None,
                  f"Control D59 is typed 0 and K59 = C59, so interest on income tax of Rs. {it:,.2f} is charged to financial overheads and reaches product cost. Reco D26 shows 0 for this item.",
                  f"Control D59માં 0 લખેલ છે અને K59 = C59 છે, તેથી આવકવેરા પરનું ₹{it:,.2f} વ્યાજ નાણાકીય ઉપરી ખર્ચમાં જાય છે અને ઉત્પાદનની પડતરમાં પહોંચે છે. Reco D26માં આ બાબત 0 છે."))

    # ---------------- product costing
    bad = [c for c in prod["comparison"] if not c["match"]]
    out.append(_r("R-PRD-01", "products", "Rebuilt size-wise costing equals the company Costing sheet",
                  "ફરી ગણેલી સાઇઝ પ્રમાણેની પડતર કંપનીના Costing પત્રક સાથે મળે છે", "Costing",
                  "PASS" if not bad else "FAIL", len(prod["comparison"]), len(prod["comparison"]) - len(bad), len(bad),
                  f"{len(prod['comparison'])} values compared, {len(bad)} mismatches.",
                  f"{len(prod['comparison'])} આંકડા સરખાવ્યા, {len(bad)} મળતા નથી."))
    t = prod["totals"]
    out.append(_eq("R-PRD-02", "products", "Total cost of production = Costing T19 check (Control RM + manufacturing - scrap credit)",
                   "કુલ ઉત્પાદન પડતર = Costing T19 તપાસ", "Costing T19", _num(K["T19"].value), t["cost_of_production"], TOL_RS))
    out.append(_eq("R-PRD-03", "products", "Total margin = Costing S39 check", "કુલ નફો = Costing S39 તપાસ", "Costing S39",
                   _num(K["S39"].value), t["margin"], TOL_RS))
    out.append(_eq("R-PRD-04", "products", "Sum of size-wise net sales = net sales of finished goods (Qty J59)",
                   "સાઇઝ પ્રમાણેના ચોખ્ખા વેચાણનો સરવાળો = તૈયાર માલનું ચોખ્ખું વેચાણ (Qty J59)", "Qty I41:I50, J59",
                   qty["sales_block"]["fg_net"], t["net_sales"], TOL_RS))
    adj = prod["closing_adjustment_per_mt"]
    out.append(_r("R-PRD-05", "products", "Closing stock adjustment in Costing I22 is explained", "Costing I22ની અંતિમ સ્ટોક ગોઠવણની સમજૂતી છે",
                  "Costing I22; Purchase Register I3311, H3315", "REVIEW", None, round(adj, 4), None,
                  f"I22 = 34,700 - 27,536.7953 = {adj:,.4f} per MT, added to closing stock of the TMT sizes except 28 MM and Round Bar (their closing quantity is nil). Purchase Register notes: 'March Month Ingots Avg rate' 34,700 and 'Avg Rate' 27,536.7953. Policy A3 says cost accounts value finished goods at closing RM rate and current year conversion cost.",
                  f"I22 = 34,700 - 27,536.7953 = {adj:,.4f} પ્રતિ MT, જે 28 MM સિવાયની TMT સાઇઝના અંતિમ સ્ટોકમાં ઉમેરાય છે; 28 MM અને Round Barનો અંતિમ જથ્થો શૂન્ય છે. Purchase Registerની નોંધ: 'March Month Ingots Avg rate' 34,700 અને 'Avg Rate' 27,536.7953. પૉલિસી A3 કહે છે કે પડતર ખાતાંમાં તૈયાર માલ કાચા માલના અંતિમ ભાવે અને ચાલુ વર્ષના રૂપાંતર ખર્ચે ગણાય છે."))
    sell_hours = "sold quantity"
    out.append(_r("R-PRD-06", "products", "Selling and distribution overhead basis agrees with the cost accounting policy",
                  "વેચાણ અને વિતરણ ઉપરી ખર્ચનો આધાર પડતર હિસાબી પૉલિસી સાથે મળે છે", "Policy A3 C33; Costing M26 formula; Control C173",
                  "REVIEW", None, None, None,
                  "Policy A3: selling and distribution overheads are charged to products sold on the basis of sales realisation. Costing formula M26 = $M$39/$J$38*J26 uses quantity sold, and Control C173 says '(Qty. Sold)'. Admin (production quantity) and financial overheads (cost of sales) agree with the policy.",
                  "પૉલિસી A3: વેચાણ અને વિતરણ ઉપરી ખર્ચ વેચાયેલા ઉત્પાદન પર વેચાણની ઊપજના આધારે નંખાય છે. Costingનું સૂત્ર M26 = $M$39/$J$38*J26 વેચાયેલો જથ્થો વાપરે છે, અને Control C173માં '(Qty. Sold)' લખેલ છે. વહીવટી (ઉત્પાદન જથ્થો) અને નાણાકીય ઉપરી ખર્ચ (વેચાણ પડતર) પૉલિસી સાથે મળે છે."))

    # ---------------- reconciliation
    cr = rec["company_reco"]
    out.append(_eq("R-REC-01", "reconciliation", "Rebuilt financial profit = Control C126 profit before tax",
                   "ફરી ગણેલો નાણાકીય નફો = Control C126 કર પહેલાંનો નફો", "Control C126", ctrl["company_pbt"], rec["financial_profit_rebuilt"], TOL_RS))
    out.append(_eq("R-REC-02", "reconciliation", "Rebuilt cost profit = Reco E13 cost profit", "ફરી ગણેલો પડતર નફો = Reco E13 પડતર નફો",
                   "Reco E13", cr["cost_profit"], rec["cost_profit"], TOL_RS))
    out.append(_eq("R-REC-03", "reconciliation", "Rebuilt financial profit = Reco E40 financial profit", "ફરી ગણેલો નાણાકીય નફો = Reco E40 નાણાકીય નફો",
                   "Reco E40", cr["financial_profit"], rec["financial_profit_rebuilt"], TOL_RS))
    out.append(_r("R-REC-04", "reconciliation", "Reco check F43 (Control profit - reconciled profit) is zero",
                  "Reco તપાસ F43 (Controlનો નફો - મેળવેલો નફો) શૂન્ય છે", "Reco F43",
                  "PASS" if abs(rec["check"]) <= TOL_RS else "FAIL", 0, round(rec["check"], 4), round(rec["check"], 4)))
    typed = _num(C["C128"].value)
    out.append(_r("R-REC-05", "reconciliation", "Control C128 (typed 26,319,085 - C126) is zero", "Control C128 (લખેલ 26,319,085 - C126) શૂન્ય છે",
                  "Control C128", "PASS" if abs(typed) <= TOL_RS else "REVIEW", 0, round(typed, 2), round(typed, 2),
                  f"Control C126 is {ctrl['company_pbt']:,.2f}; the typed figure 26,319,085 differs by {typed:,.2f}. The reconciliation itself uses C126.",
                  f"Control C126 = {ctrl['company_pbt']:,.2f}; લખેલો આંકડો 26,319,085 તેનાથી {typed:,.2f} જેટલો અલગ છે. મેળ પોતે C126 વાપરે છે."))

    # ---------------- annexure
    d1, d2 = an["d1"], an["d2"]
    out.append(_eq("R-ANX-D1", "annexure", "Annexure D1 total margin = rebuilt cost profit", "જોડાણ D1નો કુલ નફો = ફરી ગણેલો પડતર નફો",
                   "Annexure D1 E17", _num(d1["total_margin"]), rec["cost_profit"], TOL_RS))
    out.append(_eq("R-ANX-D1-TMT", "annexure", "Annexure D1 TMT Bars margin = rebuilt TMT margin", "જોડાણ D1 TMT Bars નફો = ફરી ગણેલો TMT નફો",
                   "Annexure D1 E14", _num(d1["tmt_margin"]), prod["groups"]["tmt"]["margin"], TOL_RS))
    out.append(_eq("R-ANX-D1-ROUND", "annexure", "Annexure D1 Round Bar margin = rebuilt Round Bar margin", "જોડાણ D1 Round Bar નફો = ફરી ગણેલો Round Bar નફો",
                   "Annexure D1 E15", _num(d1["round_margin"]), prod["groups"]["round"]["margin"], TOL_RS))
    out.append(_eq("R-ANX-D2", "annexure", "Annexure D2 financial profit = rebuilt financial profit", "જોડાણ D2 નાણાકીય નફો = ફરી ગણેલો નાણાકીય નફો",
                   "Annexure D2 D36", _num(d2["financial_profit"]), rec["financial_profit_rebuilt"], TOL_RS))
    g = prod["groups"]
    bt, br = an["b2_tmt"], an["b2_round"]
    pairs = [("materials", "rm_cost"), ("employees", "salaries"), ("direct_expenses", "direct_expenses"), ("stores", "stores"),
             ("repairs", "repairs"), ("royalty", "royalty"), ("depreciation", "depreciation"), ("production_oh", "production_oh"),
             ("recoveries", "scrap_credit"), ("cost_of_production", "cost_of_production"), ("admin", "admin"), ("selling", "selling"),
             ("finance", "finance"), ("cost_of_sales", "cost_of_sales"), ("net_sales", "net_sales"), ("margin", "margin")]
    for grp, bx in (("tmt", bt), ("round", br)):
        mism = []
        for ak, pk in pairs:
            a = _num(bx[ak])
            pv = g[grp][pk]
            if grp == "tmt" and ak == "materials":
                pv = g[grp]["rm_cost"] + g[grp]["rm_expenses"]
            if abs(a - pv) > TOL_RS:
                mism.append(f"{ak}: annexure {a:,.2f} vs rebuilt {pv:,.2f}")
        util = _num(bx["utilities"])
        pw = g[grp]["power"]
        out.append(_r(f"R-ANX-B2-{grp.upper()}", "annexure", f"Annexure B2 {grp.upper()} cost statement agrees with rebuilt costing",
                      f"જોડાણ B2 {grp.upper()} પડતર પત્રક ફરી ગણેલી પડતર સાથે મળે છે", f"Annexure B2 {grp}",
                      "PASS" if not mism else "FAIL", len(pairs), len(pairs) - len(mism), len(mism),
                      ("; ".join(mism) + ". " if mism else "") + f"Utilities {util:,.2f} = power {pw:,.2f} + other power related expenses {util - pw:,.2f}.",
                      ("; ".join(mism) + ". " if mism else "") + f"યુટિલિટી {util:,.2f} = પાવર {pw:,.2f} + પાવર સંબંધિત અન્ય ખર્ચ {util - pw:,.2f}."))
    b1 = an["b1"]
    tmt_prod = g["tmt"]["production"]
    out.append(_r("R-ANX-B1-EXCISE", "annexure", "B1 production as per excise records agrees with actual production",
                  "B1 એક્સાઇઝ રેકોર્ડ પ્રમાણેનું ઉત્પાદન ખરેખર ઉત્પાદન સાથે મળે છે", "Annexure B1 D28, E28, D23, E23", "REVIEW",
                  round(tmt_prod + g["round"]["production"], 3), round(_num(b1["tmt_excise_production"]) + _num(b1["round_excise_production"]), 3), None,
                  f"TMT: excise records {_num(b1['tmt_excise_production']):,.3f} MT vs actual {tmt_prod:,.3f} MT. Round Bar: excise records {_num(b1['round_excise_production']):,.3f} MT vs actual {g['round']['production']:,.3f} MT. Annexure A4 notes that excise records cover April-June 2017 only, which may explain the gap; the CMA should confirm.",
                  f"TMT: એક્સાઇઝ રેકોર્ડ {_num(b1['tmt_excise_production']):,.3f} MT, ખરેખર {tmt_prod:,.3f} MT. Round Bar: એક્સાઇઝ રેકોર્ડ {_num(b1['round_excise_production']):,.3f} MT, ખરેખર {g['round']['production']:,.3f} MT. જોડાણ A4ની નોંધ કહે છે કે એક્સાઇઝ રેકોર્ડ ફક્ત એપ્રિલ-જૂન 2017ના છે, જે આ તફાવત સમજાવી શકે; CMAએ ખાતરી કરવી."))
    ar, car, scr, ck = b1["annual_report"], b1["car"], b1["car_scrap"], b1["check"]
    out.append(_r("R-ANX-B1-AR", "annexure", "B1 quantities as per annual report agree with cost audit report quantities",
                  "B1 વાર્ષિક અહેવાલ પ્રમાણેનો જથ્થો પડતર ઑડિટ અહેવાલના જથ્થા સાથે મળે છે", "Annexure B1 L40:O43", "REVIEW", None, None, None,
                  "Annual report vs CAR (FG + scrap), difference: " + "; ".join(
                      f"{k} {ar[k]} vs {round(_num(car[k]) + _num(scr[k]), 3)} (check {round(_num(ck[k]), 3)})" for k in ("opening", "production", "sales", "closing")),
                  "વાર્ષિક અહેવાલ અને CAR (તૈયાર માલ + ભંગાર), તફાવત: " + "; ".join(
                      f"{k} {ar[k]} vs {round(_num(car[k]) + _num(scr[k]), 3)} (તપાસ {round(_num(ck[k]), 3)})" for k in ("opening", "production", "sales", "closing"))))
    pb = b.ws("workings", "proforma_bc")
    out.append(_r("R-ANX-PROFORMA", "annexure", "Proforma B/C labelled 'TMT Bars' covers TMT Bars only",
                  "'TMT Bars' લખેલ Proforma B/C ફક્ત TMT Barsનું છે", "Proforma-B,C D12, E26", "REVIEW",
                  round(tmt_prod, 3), _num(pb["E26"].value), round(_num(pb["E26"].value) - tmt_prod, 3),
                  f"Proforma B names the product TMT Bars, but production E26 = Costing D18 = {_num(pb['E26'].value):,.3f} MT includes Round Bar {g['round']['production']:,.3f} MT. Annexure B2 TMT shows {tmt_prod:,.3f} MT.",
                  f"Proforma Bમાં ઉત્પાદનનું નામ TMT Bars છે, પણ ઉત્પાદન E26 = Costing D18 = {_num(pb['E26'].value):,.3f} MTમાં Round Barના {g['round']['production']:,.3f} MT સામેલ છે. જોડાણ B2 TMTમાં {tmt_prod:,.3f} MT છે."))
    errs = ctx["error_cells"]
    out.append(_r("R-ANX-PARTC", "annexure", "Annexure Part C sheets have no error cells", "જોડાણના Part C પત્રકમાં ભૂલનાં ખાનાં નથી",
                  "Annexure C1, Part C (2), Part C (2A,B,C)", "INFO" if errs else "PASS", 0, len(errs), None,
                  f"{len(errs)} #REF! cells in the Part C sheets. CRA-3 says the company is a manufacturing unit only and Part C does not apply; 'Part-C NA' states the same.",
                  f"Part C પત્રકોમાં {len(errs)} #REF! ખાનાં છે. CRA-3 કહે છે કે કંપની ફક્ત ઉત્પાદન એકમ છે અને Part C લાગુ પડતું નથી; 'Part-C NA' પણ એ જ કહે છે."))

    # ---------------- year labels
    yl = ctx["year_labels"]
    odd = [y for y in yl if ("2015-16" in y["label"] or "2014-15" in y["label"] or "2013-14" in y["label"])]
    out.append(_r("H-YR-01", "year", "Year labels agree across the supplied files", "આપેલી ફાઇલોમાં વર્ષનાં લખાણ એકસરખાં છે",
                  "07c_year_labels.csv", "REVIEW" if odd else "PASS", None, None, None,
                  "Most sheets and all input files say 2017-18 (1-Apr-2017 to 31-Mar-2018). Different labels: " + "; ".join(f"{y['where']}: {y['label']}" for y in odd) + ". No year was chosen by the agent.",
                  "મોટા ભાગનાં પત્રક અને બધી input ફાઇલ 2017-18 (1-Apr-2017 થી 31-Mar-2018) કહે છે. અલગ લખાણ: " + "; ".join(f"{y['where']}: {y['label']}" for y in odd) + ". Agentએ કોઈ વર્ષ પસંદ કર્યું નથી."))

    # ---------------- information
    out.append(_r("H-INFO-01", "inputs", "Inputs used for calculation", "ગણતરીમાં વપરાયેલા input", "supplied files", "INFO", None, None, None,
                  "Size-wise quantities, MT per hour, opening stock values at cost, typed Control amounts and allocation shares exist only inside the workings (labelled output). The input files support raw material purchases, sales totals and stock quantities, but not size-wise sales.",
                  "સાઇઝ પ્રમાણે જથ્થો, કલાક દીઠ MT, પડતરે શરૂઆતના સ્ટોકની રકમ, Controlમાં લખેલી રકમ અને વહેંચણીના હિસ્સા ફક્ત કાર્યપત્રકમાં છે (જેને output કહ્યું છે). Input ફાઇલો કાચા માલની ખરીદી, વેચાણના કુલ આંકડા અને સ્ટોકનો જથ્થો આપે છે, પણ સાઇઝ પ્રમાણે વેચાણ નહીં."))
    out.append(_r("H-INFO-02", "policy", "Raw material and related party", "કાચો માલ અને સંબંધિત પક્ષ", "Policy A3 C19; Annexure D5", "INFO", None, None, None,
                  "Policy: the company purchases M.S. Ingots as raw material, valued FIFO at landed cost. D5: purchases of M.S. Ingots/Billets from Kothi Steels Limited 70,428.345 MT, Rs. 2,467,527,842. Input purchase ledgers show Kothi Steel Limited as the supplier on every raw material line.",
                  "પૉલિસી: કંપની કાચા માલ તરીકે M.S. Ingots ખરીદે છે, જે FIFO પદ્ધતિએ લૅન્ડેડ પડતરે ગણાય છે. D5: Kothi Steels Limited પાસેથી M.S. Ingots/Billetsની ખરીદી 70,428.345 MT, ₹2,467,527,842. Input ખરીદી ખાતાંમાં કાચા માલની દરેક લીટીમાં સપ્લાયર Kothi Steel Limited છે."))
    d5 = b.ws("annexure", "d5")
    out.append(_r("H-INFO-03", "annexure", "Annexure D5 related party purchase value vs purchase ledgers", "જોડાણ D5 સંબંધિત પક્ષની ખરીદીની રકમ અને ખરીદી ખાતાં",
                  "Annexure D5 I9", "INFO", None, _num(d5["I9"].value), None,
                  f"D5 related party purchase {_num(d5['I9'].value):,.2f} for {_num(d5['G9'].value):,.3f} MT. Raw material purchase ledgers excluding GST/taxes total {rmv_in:,.2f} for {rmq_in:,.3f} MT. The difference is not explained in the supplied files.",
                  f"D5 સંબંધિત પક્ષની ખરીદી {_num(d5['I9'].value):,.2f}, {_num(d5['G9'].value):,.3f} MT. GST/વેરા વગરનાં કાચા માલનાં ખરીદી ખાતાંનો કુલ {rmv_in:,.2f}, {rmq_in:,.3f} MT. આપેલી ફાઇલોમાં આ તફાવતની સમજૂતી નથી."))
    return out
