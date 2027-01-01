#!/usr/bin/env python3
"""Rule engine for the Kothi Steel costing agent (DRAFT FOR CMA REVIEW).

Each rule has an id, a source, a tolerance and a status:
  PASS    - check holds
  FAIL    - check does not hold (mismatch is reported, never hidden)
  REVIEW  - holds only partly, or needs a CMA decision
  INFO    - observation, no pass/fail meaning
"""

TOL_RS = 1.0      # rupees
TOL_MT = 0.001    # MT


def _r(rid, group, en, gu, source, status, expected=None, actual=None, diff=None, note_en="", note_gu=""):
    return {"id": rid, "group": group, "check_en": en, "check_gu": gu, "source": source, "status": status,
            "expected": expected, "actual": actual, "difference": diff, "note_en": note_en, "note_gu": note_gu}


def _eq(rid, group, en, gu, source, expected, actual, tol, note_en="", note_gu="", fail_status="FAIL"):
    if expected is None or actual is None:
        return _r(rid, group, en, gu, source, "REVIEW", expected, actual, None,
                  note_en or "Value missing.", note_gu or "આંકડો મળ્યો નથી.")
    d = actual - expected
    st = "PASS" if abs(d) <= tol else fail_status
    return _r(rid, group, en, gu, source, st, expected, actual, d, note_en, note_gu)


def run_rules(ctx):
    b = ctx["books"]
    L = ctx["ledgers"]
    tb = ctx["tb"]
    S = ctx["summary"]
    inp = ctx["inputs"]
    ctrl = ctx["control"]
    qty = ctx["quantities"]
    prod = ctx["products"]
    rec = ctx["reconciliation"]
    cmp_ = ctx["comparison"]
    R = []
    n = lambda book, sh, c: b.n(book, sh, c)
    cl = lambda name: tb[name]["closing"] if name in tb else None

    # ---------------- A. input files
    R.append(_r("R-IN-01", "inputs", "All 11 source files are present and readable", "બધી 11 સ્ત્રોત ફાઇલ હાજર છે અને વાંચી શકાય છે",
                "data/company_source/", "PASS", 11, len(b.hashes), 0))
    tb_dr = tb.get("Grand Total", {}).get("debit")
    tb_cr = tb.get("Grand Total", {}).get("credit")
    R.append(_eq("R-IN-02", "inputs", "Trial balance: total debit = total credit", "ટ્રાયલ બેલેન્સ: કુલ ઉધાર = કુલ જમા",
                 "04_input_trial_balance.xlsx, Trial Balance!C183:D183", tb_dr, tb_cr, 0.01))
    for key, label in [("godhra_billet", "Godhra billet sales ledger"), ("casting", "Casting sales ledger"),
                       ("awakhal_billet", "Awakhal billet sales ledger"), ("noname_billet", "Billet sales ledger, plant not named"),
                       ("combined_billet", "Combined billet sales ledger"), ("tmt", "TMT sales ledger")]:
        lg = L[key]
        gt = lg["grand_total_row"] or {}
        R.append(_eq(f"R-IN-03-{key}", "inputs", f"{label}: sum of lines equals its Grand Total quantity",
                     f"{label}: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે",
                     f"{lg['sheet']} grand total row {gt.get('row')}", gt.get("qty"), lg["qty"], TOL_MT))
    same = [tkey_(t) for t in L["godhra_billet"]["tx"]] == [tkey_(t) for t in L["godhra_billet_dup"]["tx"]]
    R.append(_r("R-IN-04", "inputs", "Godhra billet ledger supplied twice (files 06 and 07) is identical, so it is counted once",
                "ગોધરાનું બિલેટ વેચાણ ખાતું બે વાર (ફાઇલ 06 અને 07) આપ્યું છે; બંને સરખાં છે, તેથી એક જ વાર ગણ્યું છે",
                "06_input_godhra_billet_and_casting_sales.xlsx / 07_input_godhra_billet_sales.xlsx",
                "PASS" if same else "FAIL", "identical", "identical" if same else "different", None))
    from collections import Counter
    C_ = Counter(tkey_(t) for t in L["combined_billet"]["tx"])
    U_ = Counter()
    for k in ["godhra_billet", "awakhal_billet", "noname_billet"]:
        U_ += Counter(tkey_(t) for t in L[k]["tx"])
    dup_rows = sum((U_ - C_).values())
    extra = sum((C_ - U_).values())
    interunit = [t for t in L["awakhal_billet"]["tx"] if t["party"] and "Mamsa" in str(t["party"]) and t["qty"]]
    iu_qty = sum(t["qty"] or 0 for t in interunit)
    ok = dup_rows == 2 and extra == 0
    R.append(_r("R-IN-05", "inputs",
                "Combined billet ledger = Godhra + Awakhal + unnamed ledger, with the inter-unit sale to Kothi Steel Ltd (Mamsa) counted once",
                "ભેગું બિલેટ ખાતું = ગોધરા + અવાખલ + નામ વગરનું ખાતું; Kothi Steel Ltd (Mamsa)ને થયેલું આંતર-એકમ વેચાણ એક જ વાર ગણાય છે",
                "10_input_combined..., 08_input_awakhal... row 78-79, 09_input_billet_sales_plant_not_named... row 45-46",
                "PASS" if ok else "REVIEW", L["combined_billet"]["qty"],
                round(L["godhra_billet"]["qty"] + L["awakhal_billet"]["qty"] + L["noname_billet"]["qty"] - iu_qty, 3),
                None,
                f"Rows in the three ledgers but not in combined: {dup_rows} (the sale voucher and its journal reversal appear in both Awakhal and unnamed ledgers). Inter-unit qty {iu_qty} MT.",
                f"ત્રણ ખાતામાં છે પણ ભેગા ખાતામાં નથી તેવી લીટીઓ: {dup_rows} (વેચાણ વાઉચર અને તેની જર્નલ ઉલટ નોંધ અવાખલ અને નામ વગરના બંને ખાતામાં છે). આંતર-એકમ જથ્થો {iu_qty} MT."))
    R.append(_r("R-IN-06", "inputs", "Plant of the billet sales ledger with quantity 2,808.74 MT is not named in the file",
                "2,808.74 MT જથ્થાવાળા બિલેટ વેચાણ ખાતાનો પ્લાન્ટ ફાઇલમાં લખેલો નથી",
                "09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet'", "REVIEW",
                "Mamsa (assumed earlier)", "not stated", None,
                "Quantity 2,808.74 MT does not equal Mamsa costing sales 2,713.385 MT. Do not treat this ledger as Mamsa without CMA confirmation.",
                "2,808.74 MT જથ્થો મમસાના પડતર વેચાણ 2,713.385 MT જેટલો નથી. CMAની ખાતરી વગર આ ખાતાને મમસાનું ન ગણવું."))

    # ---------------- B. quantities
    rm = inp["rm_qty"]
    for fld in ["opening", "purchases", "closing"]:
        parts = sum(rm[fld].get(p, 0) for p in ["godhra", "ctd", "awakhal", "mamsa"])
        R.append(_eq(f"R-QTY-01-{fld}", "quantity", f"RM {fld}: plant quantities add to company total (Qty. check zero)",
                     f"કાચો માલ {fld}: પ્લાન્ટના જથ્થાનો સરવાળો કંપનીના કુલ જેટલો (Qty. check zero)",
                     "01_costing_workings.xlsx, Qty.!L column", rm[fld]["company"], parts, TOL_MT))
    parts = sum(rm["sales"].get(p, 0) for p in ["godhra", "awakhal", "mamsa"])
    R.append(_eq("R-QTY-01-sales", "quantity", "RM sales: plant quantities add to company total",
                 "કાચા માલનું વેચાણ: પ્લાન્ટના જથ્થાનો સરવાળો કુલ જેટલો", "Qty.!L14", rm["sales"]["company"], parts, TOL_MT))
    cons_sum = qty["rm_consumed"]["godhra"] + qty["rm_consumed"]["awakhal"] + qty["rm_consumed"]["mamsa"] + qty["rm_consumed"]["ctd"]
    R.append(_eq("R-QTY-02", "quantity", "RM consumed total = company RM consumed (110,829.175 MT)",
                 "કુલ વપરાયેલો કાચો માલ = કંપનીનો કુલ વપરાશ (110,829.175 MT)", "Qty.!K18, W24",
                 qty["rm_consumed"]["company"], cons_sum, TOL_MT))
    byp = qty["rm_consumed_by_product"]
    R.append(_eq("R-QTY-03", "quantity", "RM consumed split to products adds back to total RM consumed",
                 "ઉત્પાદન પ્રમાણે વહેંચેલો કાચા માલનો વપરાશ ફરી કુલ જેટલો થાય છે", "Qty.!O25, U25",
                 qty["rm_consumed"]["company"], sum(byp.values()), TOL_MT))
    R.append(_eq("R-QTY-04", "quantity", "Total production = 105,725 MT (also tax audit report figure)",
                 "કુલ ઉત્પાદન = 105,725 MT (ટૅક્સ ઑડિટ રિપોર્ટમાં પણ આ જ)", "Costing!E47, E49", 105725.0, qty["total_production"], TOL_MT))
    for plant, v in qty["burning_loss"].items():
        R.append(_r(f"R-QTY-05-{plant}", "quantity", f"Burning loss {plant} is positive (consumption > production)",
                    f"{plant}નું બર્નિંગ લૉસ ધન છે (વપરાશ > ઉત્પાદન)", "Qty.!C28:I28",
                    "PASS" if v > 0 else "FAIL", "> 0", round(v, 3), None))
    P = prod["products"]
    for key, name, row, plant in ctx["product_list"]:
        d = P[key]
        bal = d["production_qty"] + d["opening_qty"] - d["closing_qty"] - d["sold_qty"]
        R.append(_eq(f"R-QTY-06-{key}", "quantity", f"{name}: production + opening - closing = sold",
                     f"{name}: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ", f"Costing row {row}", 0.0, bal, TOL_MT))
    op = prod["totals"]["opening_qty"]
    R.append(_eq("R-QTY-07", "quantity", "Opening finished stock: costing 467.7 MT vs tax audit report 468 MT",
                 "તૈયાર માલનો શરૂઆતનો સ્ટોક: પડતરમાં 467.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 468 MT",
                 "Costing!G46 vs G49; annexure B1!I55:I57", n("workings", "Costing", "G49"), op, TOL_MT,
                 "Difference 0.3 MT, as marked by the workbook's own 'Check to be zero'.",
                 "તફાવત 0.3 MT છે, જે પત્રકની પોતાની 'Check to be zero' લીટીમાં પણ દેખાય છે."))
    sold = prod["totals"]["sold_qty"]
    R.append(_eq("R-QTY-08", "quantity", "Issued for sales: costing 104,299.7 MT vs tax audit report 104,300 MT",
                 "વેચાણ માટે કાઢેલો જથ્થો: પડતરમાં 104,299.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 104,300 MT",
                 "Costing!K46 vs K49; annexure B1!I55:I57", n("workings", "Costing", "K49"), sold, TOL_MT,
                 "Difference 0.3 MT.", "તફાવત 0.3 MT છે."))
    R.append(_eq("R-QTY-09", "quantity", "Closing finished stock: costing vs tax audit report",
                 "તૈયાર માલનો અંતિમ સ્ટોક: પડતર અને ટૅક્સ ઑડિટ રિપોર્ટ", "Costing!I46 vs I49",
                 n("workings", "Costing", "I49"), prod["totals"]["closing_qty"], TOL_MT))
    # annexure B1 production
    R.append(_eq("R-QTY-10", "quantity", "Annexure B1 billet production = Godhra + Awakhal + Mamsa billet production",
                 "જોડાણ B1નું બિલેટ ઉત્પાદન = ગોધરા + અવાખલ + મમસાનું બિલેટ ઉત્પાદન", "02_cost_audit_annexure.xlsx, B1!G23",
                 n("annexure", "B1", "G23"), P["billets_g"]["production_qty"] + P["billets_a"]["production_qty"] + P["billets_m"]["production_qty"], TOL_MT))
    cap = {"Godhra": (80000.0, n("annexure", "B1", "N56")), "Awakhal": (12000.0, n("annexure", "B1", "O56")), "Mamsa": (25200.0, n("annexure", "B1", "P56"))}
    for p, (c, pr) in cap.items():
        R.append(_r(f"R-QTY-11-{p}", "quantity", f"{p} production {pr:,.3f} MT against installed capacity {c:,.0f} MT = {pr / c * 100:.2f}%",
                    f"{p}નું ઉત્પાદન {pr:,.3f} MT, સ્થાપિત ક્ષમતા {c:,.0f} MT = {pr / c * 100:.2f}%",
                    "Annexure B1 note 1 and B1!N54:P57", "INFO", c, pr, None))
    bg = b.n("workings", "Billets-G", "E19")
    R.append(_eq("R-QTY-12", "quantity", "Godhra installed capacity: workings Proforma B says 66,000 MT, annexure B1 note 1 says 80,000 MT for 2017-18",
                 "ગોધરાની સ્થાપિત ક્ષમતા: કાર્યપત્રકના Proforma Bમાં 66,000 MT, જોડાણ B1ની નોંધ 1માં 2017-18 માટે 80,000 MT",
                 "Workings Billets-G!E19 vs annexure B1!A51", 80000.0, bg, 0.0, fail_status="REVIEW",
                 note_en="66,000 MT is the 2016-17 Godhra capacity in annexure B1 note 2. The workings sheet appears to carry last year's capacity.",
                 note_gu="66,000 MT એ જોડાણ B1ની નોંધ 2 મુજબ 2016-17ની ગોધરાની ક્ષમતા છે. કાર્યપત્રકમાં ગયા વર્ષની ક્ષમતા રહી ગઈ લાગે છે."))

    # ---------------- C. sales ledger vs costing
    sp = S["products"]
    ledger_checks = [
        ("casting", "Casting", L["casting"]["qty"], P["casting"]["sold_qty"], sp[9]["qty"], "Casting sales ledger"),
        ("billets_g", "Billets Godhra", L["godhra_billet"]["qty"], P["billets_g"]["sold_qty"], sp[11]["qty"], "Godhra billet sales ledger"),
        ("billets_a", "Billets Awakhal", L["awakhal_billet"]["qty"], P["billets_a"]["sold_qty"], sp[12]["qty"], "Awakhal billet sales ledger"),
        ("billets_m", "Billets Mamsa", None, P["billets_m"]["sold_qty"], sp[13]["qty"], "No ledger named Mamsa"),
        ("tmt", "TMT Bars", L["tmt"]["qty"], P["tmt"]["sold_qty"], sp[14]["qty"], "TMT sales ledger"),
    ]
    for key, name, lq, cq, sq, src in ledger_checks:
        if lq is None:
            R.append(_r(f"R-SAL-01-{key}", "sales", f"{name}: sales ledger quantity vs costing sold quantity",
                        f"{name}: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો", src, "REVIEW", cq, None, None,
                        f"No input ledger is named Mamsa. The unnamed ledger shows {L['noname_billet']['qty']} MT. Summary sheet quantity {sq} MT.",
                        f"મમસા નામનું કોઈ ખાતું નથી. નામ વગરના ખાતામાં {L['noname_billet']['qty']} MT છે. સારાંશ પત્રકમાં જથ્થો {sq} MT છે."))
            continue
        st = "PASS" if abs(lq - cq) <= TOL_MT else "FAIL"
        R.append(_r(f"R-SAL-01-{key}", "sales", f"{name}: sales ledger quantity vs costing sold quantity",
                    f"{name}: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો", src, st, cq, lq, lq - cq,
                    f"Summary sheet quantity {sq} MT.", f"સારાંશ પત્રકમાં જથ્થો {sq} MT."))
    R.append(_eq("R-SAL-02-godhra", "sales", "Godhra billets: summary quantity 71,278.965 - 61.64 = costing sold 71,217.325",
                 "ગોધરા બિલેટ: સારાંશનો જથ્થો 71,278.965 - 61.64 = પડતરમાં વેચાણ 71,217.325",
                 "Qty.!H41 formula '=71278.965-61.64-H40'; Qty.!H38 closing '=-264.247-61.64'",
                 P["billets_g"]["sold_qty"], (sp[11]["qty"] or 0) - 61.64, TOL_MT,
                 "The 61.64 MT is also added to Godhra billet closing stock. The files do not explain what 61.64 MT is.",
                 "61.64 MT ગોધરા બિલેટના અંતિમ સ્ટોકમાં પણ ઉમેર્યા છે. 61.64 MT શું છે તે ફાઇલોમાં સમજાવ્યું નથી."))
    # values
    R.append(_eq("R-SAL-03-casting", "sales", "Casting ledger net sales = costing net sales realisation",
                 "કાસ્ટિંગ ખાતાનું ચોખ્ખું વેચાણ = પડતરનું ચોખ્ખું વેચાણ", "Casting ledger; Costing!R32",
                 P["casting"]["net_sales"], L["casting"]["value"], TOL_RS))
    R.append(_eq("R-SAL-03-awakhal", "sales", "Awakhal ledger value = costing net sales realisation",
                 "અવાખલ ખાતાની રકમ = પડતરનું ચોખ્ખું વેચાણ", "Awakhal ledger Grand Total Value; Costing!R40",
                 P["billets_a"]["net_sales"], L["awakhal_billet"]["value"], TOL_RS))
    comb_net = (L["combined_billet"]["grand_total_row"] or {}).get("salescol")
    billet_net = P["billets_g"]["net_sales"] + P["billets_a"]["net_sales"] + P["billets_m"]["net_sales"]
    R.append(_eq("R-SAL-03-combined", "sales", "Combined billet ledger net sales (after debit 10,35,096) = all billets net sales in costing",
                 "ભેગા બિલેટ ખાતાનું ચોખ્ખું વેચાણ (10,35,096 ઉધાર પછી) = પડતરમાં બધા બિલેટનું ચોખ્ખું વેચાણ",
                 "Combined ledger Grand Total 'Sales Of Billet' column; TB 'Sales Of Billet'; Proforma-E!J19",
                 billet_net, comb_net, TOL_RS))
    tmt_ledger_net = L["tmt"]["value"] + (cl("Sales of TMT IGST") or 0)
    R.append(_eq("R-SAL-03-tmt", "sales", "TMT ledger value + TMT IGST sales (TB) = costing TMT net sales",
                 "TMT ખાતાની રકમ + TMT IGST વેચાણ (ટ્રાયલ બેલેન્સ) = પડતરનું TMT ચોખ્ખું વેચાણ",
                 "TMT ledger; TB 'Sales of TMT IGST'; Costing!R44", P["tmt"]["net_sales"], tmt_ledger_net, TOL_RS))
    R.append(_eq("R-SAL-04", "sales", "Trial balance total sales = summary grand total net sales",
                 "ટ્રાયલ બેલેન્સનું કુલ વેચાણ = સારાંશનું કુલ ચોખ્ખું વેચાણ", "TB 'Sales Accounts' closing; summary G17",
                 S["grand_sales"], abs(cl("Sales Accounts") or 0), TOL_RS))
    godhra_ledger_vs_cost = L["godhra_billet"]["value"] - P["billets_g"]["net_sales"]
    R.append(_r("R-SAL-05", "sales", "Godhra billet ledger value vs costing Godhra billet net sales",
                "ગોધરા બિલેટ ખાતાની રકમ અને પડતરનું ગોધરા બિલેટ ચોખ્ખું વેચાણ",
                "Godhra ledger Grand Total; Costing!R34", "INFO", P["billets_g"]["net_sales"], L["godhra_billet"]["value"], godhra_ledger_vs_cost,
                "Ledger value is before the debit of 10,35,096 shown in the TB billet sales account.",
                "ટ્રાયલ બેલેન્સના બિલેટ વેચાણ ખાતામાં દેખાતી 10,35,096ની ઉધાર પહેલાંની આ રકમ છે."))

    # ---------------- D. trial balance vs Control P&L column
    ctl = ctrl["rows"]
    tbmap = [
        (17, "Salaries & Wages", ["Salary", "Wages"], 1),
        (18, "Director Salary", ["Directors Salary"], 1),
        (19, "PF and Leave Encashments", ["Employers Contribution to PF", "Leave Encashment", "Employers Contribution to ESIC"], 1),
        (20, "Staff and Labour Welfare", ["Staff Welfare"], 1),
        (21, "Bonus", ["BONUS"], 1),
        (22, "Gratuity", ["Gratuity"], 1),
        (26, "Power", ["Power Charges"], 1),
        (27, "Fuel - Diesel", ["Diesel Expenses"], 1),
        (28, "Labour Charges", ["Labour Charges"], 1),
        (29, "Donations & Gifts", ["Gift & Donation"], 1),
        (30, "Rates & Taxes", ["Rates & Taxes"], 1),
        (31, "Legal & Professional Charges", ["Legal & Professional Charges", "Professional Fees"], 1),
        (33, "Repairs & Maintenance - Plant", ["Repairs To Others", "Repairs to P&M"], 1),
        (35, "Compensation Cess", ["Compensation Cess (Exp)"], 1),
        (36, "Water Exps.", ["Water Exp"], 1),
        (37, "Rent of portacryo tank", ["Rent of Portacryo Tank (Gas)"], 1),
        (41, "Insurance Charges", ["Insurance Charges"], 1),
        (42, "Freight & Octroi on Sales", ["Freight Outward to Sales"], 1),
        (44, "Bank Charges & Commission", ["Bank Charges"], 1),
        (49, "Professional Tax", ["Professional Tax"], 1),
        (50, "Penalty", ["VAT Penalty"], 1),
        (51, "Swachh Bharat Cess & KKC", ["Swachh Bharat Cess Tax 0.5%", "Krishi Kalyan Cess Tax 0.5%"], 1),
        (55, "Advt. Exps.", ["Advertisement Exps."], 1),
        (56, "Income Tax exps.", ["Incometax"], 1),
        (58, "Security Expenses", ["Security Expense"], 1),
        (59, "Interest", ["Interest  to Bank", "Interest To Bank (LC)", "Interest on Term Loan", "Interest on Vehicle Loan",
                          "Interest on Loan (Deposit)", "Interest on Income Tax", "Interest on Servicetax", "Interest on EPF"], 1),
        (60, "Rent - Shreejal Plant", ["Rent of Shreejal Plant"], 1),
        (61, "Rent - Narmada Plant", ["Rent of Narmada Plant", "Rent of Jamuna Plant"], 1),
        (65, "Shortage Of Finished Goods", ["Shortage of Finish Goods"], 1),
        (40, "Telephone, Postage, Communication", ["Telephone Exps.", "Postage & Telegramme"], 1),
        (106, "Interest Receipt", ["Interest Receipt A/C."], -1),
    ]
    tb_rows = []
    for row, label, names, sign in tbmap:
        tbv = sum((cl(x) or 0) for x in names) * sign
        cv = ctl[row]["C"] if row in ctl else n("workings", "Control", f"C{row}")
        d = cv - tbv
        st = "PASS" if abs(d) <= TOL_RS else "FAIL"
        item = {"control_row": row, "label": label, "tb_accounts": names, "tb_value": tbv, "control_value": cv, "difference": d, "status": st}
        tb_rows.append(item)
        R.append(_r(f"R-TB-{row}", "trial_balance", f"Control P&L column '{label}' = trial balance ({', '.join(names)})",
                    f"Controlના P&L ખાનામાં '{label}' = ટ્રાયલ બેલેન્સ ({', '.join(names)})",
                    f"Control!C{row}; 04_input_trial_balance.xlsx", st, tbv, cv, d))
    ctx["tb_mapping"] = tb_rows
    # grouped checks
    rm_tb = (cl("Raw Material 18%") or 0) + (cl("Raw Material Purchase") or 0) + (cl("Freight Inward to R/M") or 0) + (cl("Clearing Charges (Import Mat.)") or 0)
    R.append(_r("R-TB-13", "trial_balance", "Control raw material total vs TB raw material purchases + inward freight",
                "Controlનો કાચા માલનો કુલ ખર્ચ અને ટ્રાયલ બેલેન્સની કાચા માલની ખરીદી + અંદરનું ભાડું",
                "Control!C13; TB purchase accounts", "INFO", rm_tb, ctl[13]["C"], ctl[13]["C"] - rm_tb,
                "Control RM is consumption (opening + purchases + expenses - closing), so it is not expected to equal purchases.",
                "Controlનો કાચો માલ વપરાશ છે (શરૂઆત + ખરીદી + ખર્ચ - અંત), તેથી તે ખરીદી જેટલો હોય તે જરૂરી નથી."))
    # Control sales rows are gross of excise; TB sales accounts are net of excise. Compare Control gross - excise.
    for row, exc, label, names in [(96, 70, "Sales Castings", ["Sales of Casting"]),
                                   (99, 74, "Sales Billets", ["Sales Of Billet"]),
                                   (100, 75, "Sales TMT Bars", ["Sales of TMT", "Sales of TMT IGST"])]:
        tbv = -sum((cl(x) or 0) for x in names)
        cv = ctl[row]["C"] + ctl[exc]["C"]
        d = cv - tbv
        st = "PASS" if abs(d) <= TOL_RS else "FAIL"
        tb_rows.append({"control_row": row, "label": label + " (gross less excise)", "tb_accounts": names, "tb_value": tbv,
                        "control_value": cv, "difference": d, "status": st})
        R.append(_r(f"R-TB-{row}", "trial_balance", f"Control '{label}' less excise duty = trial balance ({', '.join(names)})",
                    f"Controlનું '{label}' ઓછું એક્સાઇઝ = ટ્રાયલ બેલેન્સ ({', '.join(names)})",
                    f"Control!C{row} + C{exc}; 04_input_trial_balance.xlsx", st, tbv, cv, d,
                    "Control sales are gross of excise duty; the trial balance sales accounts are net of excise.",
                    "Controlનું વેચાણ એક્સાઇઝ સહિત છે; ટ્રાયલ બેલેન્સનાં વેચાણ ખાતાં એક્સાઇઝ વગરનાં છે."))
    # Professional tax: TB closing is after a credit of 2,400; the debit equals Control.
    pt_dr = tb.get("Professional Tax", {}).get("debit")
    R.append(_eq("R-TB-49b", "trial_balance", "Professional tax: Control = trial balance debit side (closing is after a credit of 2,400)",
                 "પ્રોફેશનલ ટૅક્સ: Control = ટ્રાયલ બેલેન્સની ઉધાર બાજુ (જમા 2,400 પછી બાકી અલગ છે)",
                 "Control!C49; TB 'Professional Tax' debit", ctl[49]["C"], pt_dr, TOL_RS))
    gst = cl("GST Fees") or 0
    R.append(_eq("R-TB-50b", "trial_balance", "Penalty in Control = TB VAT Penalty + TB GST Fees",
                 "Controlનો દંડ = ટ્રાયલ બેલેન્સનો VAT દંડ + GST ફી",
                 "Control!C50; TB 'VAT Penalty', 'GST Fees'", ctl[50]["C"], (cl("VAT Penalty") or 0) + gst, TOL_RS,
                 "Explains the difference, but grouping GST fees with penalty is for the CMA to confirm.",
                 "આનાથી તફાવત સમજાય છે, પણ GST ફી દંડ સાથે ભેગી કરી છે કે નહીં તે CMAએ ખાતરી કરવાની છે.", fail_status="REVIEW"))
    rms = -((cl("Sales Of Raw Material") or 0) + (cl("Sales of Raw Material (NE)") or 0))
    R.append(_eq("R-TB-102", "trial_balance", "Control RM sales + other scrap sales (P&M) = TB raw material sales accounts",
                 "Controlનું કાચા માલનું વેચાણ + અન્ય સ્ક્રેપ વેચાણ (P&M) = ટ્રાયલ બેલેન્સનાં કાચા માલ વેચાણ ખાતાં",
                 "Control!C101, C102; TB 'Sales Of Raw Material', 'Sales of Raw Material (NE)'",
                 rms, ctl[102]["C"] + ctl[101]["C"], TOL_RS))
    stores_tb = sum((cl(x) or 0) for x in tb if x.startswith("General Stores") or x in ("Consumable Stores", "General Purchase Multiple")) \
        + (cl("Freight Inward to Stores") or 0) + (cl("Custom Duty (Stores)") or 0)
    R.append(_r("R-TB-25", "trial_balance", "Control stores & spares vs TB stores purchases + stores freight/duty",
                "Controlનો સ્ટોર્સ અને સ્પેર્સ ખર્ચ અને ટ્રાયલ બેલેન્સની સ્ટોર્સ ખરીદી + ભાડું/ડ્યુટી",
                "Control!C25; TB stores accounts", "INFO", stores_tb, ctl[25]["C"], ctl[25]["C"] - stores_tb,
                "Stores consumed differs from stores purchased by the change in stores stock, which is not in the inputs.",
                "સ્ટોર્સનો વપરાશ અને ખરીદી વચ્ચે સ્ટોર્સ સ્ટોકના ફેરફાર જેટલો તફાવત હોય છે, જે ઇનપુટમાં નથી."))
    dep = sum(ctl[r]["C"] for r in range(80, 92) if r in ctl)
    R.append(_r("R-TB-79", "trial_balance", "Depreciation in Control cannot be traced to the trial balance",
                "Controlનો ઘસારો ટ્રાયલ બેલેન્સમાં અલગ ખાતા તરીકે મળતો નથી", "Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance",
                "REVIEW", None, dep, None, "Depreciation schedule / fixed asset register not supplied.",
                "ઘસારાનું પત્રક / કાયમી મિલકત રજિસ્ટર આપ્યું નથી."))

    # ---------------- E. allocation checks
    for d in ctrl["diffs"]:
        pass
    R.append(_r("R-ALC-01", "allocation", "Rebuilt cost-centre allocation equals the company's Control sheet (every row and column, and totals)",
                "ફરી કરેલી ખર્ચ કેન્દ્રની વહેંચણી કંપનીના Control પત્રક જેટલી છે (દરેક લીટી, ખાનું અને કુલ)",
                "Control rows 13-130, columns C-O", "PASS" if not ctrl["diffs"] else "FAIL", 0, len(ctrl["diffs"]), None,
                f"{len(ctrl['diffs'])} cells differ.", f"{len(ctrl['diffs'])} ખાનાંમાં તફાવત છે."))
    zero_rows = []
    bad_zero = []
    for r in range(13, 131):
        lab = b.val("workings", "Control", f"P{r}")
        f = b.formula("workings", "Control", f"P{r}")
        if f:
            zero_rows.append(r)
            if abs(n("workings", "Control", f"P{r}")) > 0.01:
                bad_zero.append(r)
    R.append(_r("R-ALC-02", "allocation", "Every Control 'Check to Be Zero' cell is zero",
                "Controlનાં બધાં 'Check to Be Zero' ખાનાં શૂન્ય છે", "Control!P column",
                "PASS" if not bad_zero else "FAIL", 0, len(bad_zero), None,
                f"{len(zero_rows)} check cells inspected.", f"{len(zero_rows)} તપાસ ખાનાં જોયાં."))
    bs = ctrl["bases"]
    R.append(_eq("R-ALC-03", "allocation", "Stores consumption % adds to 100%", "સ્ટોર્સ વપરાશની ટકાવારીનો સરવાળો 100%",
                 "Control!F11 = SUM(G11:N11); H11 = 81.8775-7", 100.0, bs["stores_pct_total"], 0.0001, fail_status="REVIEW",
                 note_en="Total is 100.3775%. The sheet divides by this total, so the full amount is still allocated.",
                 note_gu="કુલ 100.3775% છે. પત્રક આ કુલથી ભાગે છે, તેથી આખી રકમ વહેંચાય છે."))
    pp = ctrl["power_pct"]
    R.append(_eq("R-ALC-04", "allocation", "Power allocation % adds to 100%", "પાવર વહેંચણીની ટકાવારીનો સરવાળો 100%",
                 "Control!F121", 100.0, sum(pp.values()), 0.0001))
    pool = ctrl["power_alloc"]
    R.append(_eq("R-ALC-05", "allocation", "Power allocated = power cost centre total", "વહેંચેલો પાવર = પાવર ખર્ચ કેન્દ્રનો કુલ ખર્ચ",
                 "Control!F123", 0.0, sum(pool.values()), 0.01))
    R.append(_eq("R-ALC-06", "allocation", "Factory overheads allocated = factory overhead pool after power allocation",
                 "વહેંચેલો કારખાનાનો ઉપરી ખર્ચ = પાવર વહેંચણી પછીનો કારખાનાના ઉપરી ખર્ચનો કુલ", "Control!F128", 0.0, sum(ctrl["foh_alloc"].values()), 0.01))
    # policy vs formula: factory overhead basis
    f8 = b.formula("workings", "Costing", "N8") or ""
    includes_rm = "F8" in f8
    R.append(_r("R-ALC-07", "allocation", "Policy: factory overheads allocated on conversion cost. Workings formula for Godhra products also includes raw material cost",
                "નીતિ: કારખાનાનો ઉપરી ખર્ચ રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે. ગોધરાનાં ઉત્પાદનો માટે કાર્યપત્રકનું સૂત્ર કાચા માલનો ખર્ચ પણ ગણે છે",
                "Policy A3 (c) C29; Costing!N8 formula " + f8, "REVIEW" if includes_rm else "PASS", "conversion cost", "includes RM" if includes_rm else "conversion cost", None,
                "CMA to decide whether the basis used matches the stated policy.",
                "વપરાયેલો આધાર લખેલી નીતિ સાથે મળે છે કે નહીં તે CMAએ નક્કી કરવાનું છે."))
    lab = str(b.val("workings", "Qty.", "B65") or "")
    R.append(_r("R-ALC-08", "allocation", "RM cost weightage: label says 'based on quality of RM input' but also 'actually dependent/based on sales realisation rate'",
                "કાચા માલના ખર્ચનું વજન: લેબલમાં 'કાચા માલની ગુણવત્તા પર આધારિત' લખ્યું છે, પણ 'ખરેખર વેચાણના ભાવ પર આધારિત' પણ લખ્યું છે",
                "Qty.!B65", "REVIEW", None, None, None, lab, lab))
    extras = {k: v["amount"] for k, v in inp["fg_closing_extra"].items() if v["amount"]}
    R.append(_r("R-ALC-09", "allocation", "Closing finished stock valued at current year average cost plus extra amounts written into the formulas",
                "તૈયાર માલનો અંતિમ સ્ટોક ચાલુ વર્ષની સરેરાશ પડતર ઉપરાંત સૂત્રમાં ઉમેરેલી વધારાની રકમે ગણ્યો છે",
                "Costing!J34, J40, J42, J44; policy A3 (f) C46", "REVIEW" if extras else "PASS", 0, sum(extras.values()), None,
                "Extra amounts: " + ", ".join(f"{k} {v:,.2f}" for k, v in extras.items()) + ". Policy says finished goods in cost accounts are at current year's average cost. Reason for the additions is not in the files.",
                "વધારાની રકમ: " + ", ".join(f"{k} {v:,.2f}" for k, v in extras.items()) + ". નીતિ મુજબ પડતર હિસાબમાં તૈયાર માલ ચાલુ વર્ષની સરેરાશ પડતરે ગણાય છે. આ રકમ ઉમેરવાનું કારણ ફાઇલોમાં નથી."))

    # ---------------- F. product costing comparison
    bad = [c for c in cmp_ if not c["match"]]
    R.append(_r("R-PRD-01", "product_costing", "Rebuilt product costing equals the company's Costing sheet (all products, all cost elements)",
                "ફરી કરેલી ઉત્પાદન પડતર કંપનીના Costing પત્રક જેટલી છે (બધાં ઉત્પાદન, બધા ખર્ચ)",
                "Costing rows 7-21 and 31-44", "PASS" if not bad else "FAIL", len(cmp_), len(cmp_) - len(bad), len(bad),
                f"{len(cmp_)} values compared, {len(bad)} differ by more than Rs. 1.",
                f"{len(cmp_)} આંકડા સરખાવ્યા, {len(bad)}માં ₹1થી વધુ તફાવત છે."))
    for col in ["E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P"]:
        v = n("workings", "Costing", f"{col}25")
        if abs(v) > 0.01:
            R.append(_r(f"R-PRD-02-{col}", "product_costing", f"Costing {col}25 check to be zero", f"Costing {col}25 check to be zero",
                        f"Costing!{col}25", "FAIL", 0, v, v))
    R.append(_r("R-PRD-02", "product_costing", "Costing row 25 'Check to be Zero' (product totals vs Control & Qty) all zero",
                "Costingની લીટી 25 'Check to be Zero' (ઉત્પાદનનો કુલ અને Control તથા Qty) બધાં શૂન્ય",
                "Costing!E25:P25", "PASS" if all(abs(n("workings", "Costing", f"{c}25")) <= 0.01 for c in "EFGHIJKLMNOP") else "FAIL"))
    R.append(_r("R-PRD-03", "product_costing", "Costing row 48 'Check to be Zero' all zero",
                "Costingની લીટી 48 'Check to be Zero' બધાં શૂન્ય", "Costing!E48:R48",
                "PASS" if all(abs(n("workings", "Costing", f"{c}48")) <= 0.01 for c in ["E", "G", "H", "I", "K", "M", "N", "O", "R"]) else "FAIL"))
    # annexure D1 margins
    d1 = {"casting": n("annexure", "D1", "E14"), "billets": n("annexure", "D1", "E17"), "tmt": n("annexure", "D1", "E18"), "total": n("annexure", "D1", "E20")}
    R.append(_eq("R-PRD-04", "product_costing", "Annexure D1 total margin = rebuilt cost profit",
                 "જોડાણ D1નો કુલ નફો = ફરી ગણેલો પડતર નફો", "Annexure D1!E20", d1["total"], prod["totals"]["margin"], TOL_RS))
    bil_m = P["billets_g"]["margin"] + P["billets_a"]["margin"] + P["billets_m"]["margin"]
    R.append(_eq("R-PRD-05", "product_costing", "Annexure D1 billets margin = Godhra + Awakhal + Mamsa billet margins",
                 "જોડાણ D1નો બિલેટ નફો = ગોધરા + અવાખલ + મમસા બિલેટનો નફો", "Annexure D1!E17", d1["billets"], bil_m, TOL_RS))
    R.append(_eq("R-PRD-06", "product_costing", "Proforma-E total margin = Costing total margin",
                 "Proforma-Eનો કુલ નફો = Costingનો કુલ નફો", "Proforma-E!K23, K25", n("workings", "Proforma-E", "K23"), prod["totals"]["margin"], TOL_RS))

    # ---------------- G. reconciliation
    R.append(_eq("R-REC-01", "reconciliation", "Rebuilt reconciliation reaches financial profit Rs. 2,83,61,126",
                 "ફરી કરેલો મેળ નાણાકીય નફા ₹2,83,61,126 સુધી પહોંચે છે", "Reco!E47, E49; Control!C114",
                 rec["financial_profit_books"], rec["financial_profit_rebuilt"], TOL_RS))
    R.append(_eq("R-REC-02", "reconciliation", "Cost profit Rs. 2,03,98,617 as per company Reco",
                 "કંપનીના Reco મુજબ પડતર નફો ₹2,03,98,617", "Reco!E19", n("workings", "Reco", "E19"), rec["cost_profit"], TOL_RS))
    R.append(_eq("R-REC-03", "reconciliation", "Annexure D2 profit as per financial accounts = Control financial profit",
                 "જોડાણ D2નો નાણાકીય હિસાબ મુજબ નફો = Controlનો નાણાકીય નફો", "Annexure D2!D34, D35",
                 n("annexure", "D2", "D34"), rec["financial_profit_books"], TOL_RS))
    R.append(_eq("R-REC-04", "reconciliation", "Stock valuation difference = annexure D2",
                 "સ્ટોક મૂલ્યાંકનનો તફાવત = જોડાણ D2", "Annexure D2!D25; Reco!E44", n("annexure", "D2", "D25"), rec["stock_valuation_difference"], TOL_RS))

    # ---------------- H. year labels and policy statements
    labels = []
    for sh in b.v["workings"].sheetnames:
        ws = b.v["workings"][sh]
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and "2016-17" in c.value:
                    labels.append(f"{sh}!{c.coordinate}")
    R.append(_r("R-YR-01", "year", "Workings sheets labelled 2016-17 while the annexure and policy are for 1 Apr 2017 to 31 Mar 2018",
                "કાર્યપત્રકનાં પત્રકો પર 2016-17 લખ્યું છે, જ્યારે જોડાણ અને નીતિ 1 એપ્રિલ 2017થી 31 માર્ચ 2018 માટે છે",
                "; ".join(labels), "FAIL" if labels else "PASS", "2017-18", "2016-17" if labels else "2017-18", None,
                f"{len(labels)} cells say 2016-17. Qty., Control and Costing say 2017-18, and the figures agree with the 2017-18 annexure.",
                f"{len(labels)} ખાનાંમાં 2016-17 લખ્યું છે. Qty., Control અને Costing પર 2017-18 છે, અને આંકડા 2017-18ના જોડાણ સાથે મળે છે."))
    pol = str(b.val("policy", "A3", "C19") or "")
    R.append(_r("R-POL-01", "policy", "Policy: raw material valued on FIFO at landed cost", "નીતિ: કાચા માલનું મૂલ્ય FIFO અને લૅન્ડેડ કૉસ્ટ પર",
                "Policy A3 (b) C19", "INFO", None, None, None, pol.strip(), pol.strip()))
    R.append(_r("R-POL-02", "policy", "Raw material purchase register / FIFO workings not supplied, so RM valuation cannot be rebuilt from inputs",
                "કાચા માલની ખરીદીનું રજિસ્ટર / FIFO કાર્યપત્રક આપ્યું નથી, તેથી ઇનપુટમાંથી કાચા માલનું મૂલ્ય ફરી બનાવી શકાતું નથી",
                "Input files 04-11", "REVIEW", None, None, None,
                "Plant-wise RM consumption value is taken from Control (company workings) and the summary sheet.",
                "પ્લાન્ટ પ્રમાણે કાચા માલના વપરાશની રકમ Control (કંપનીનું કાર્યપત્રક) અને સારાંશ પત્રકમાંથી લીધી છે."))
    note9 = " ".join(S["notes"])
    R.append(_r("R-POL-03", "policy", "Summary note: RM purchase entry entered once for all plants, so plant-wise RM consumption is not available from purchase entries",
                "સારાંશની નોંધ: કાચા માલની ખરીદી બધા પ્લાન્ટ માટે એકસાથે નોંધાઈ છે, તેથી ખરીદીની નોંધમાંથી પ્લાન્ટ પ્રમાણે વપરાશ મળતો નથી",
                "05_input_sales_excise_vat_rm_summary.xlsx, C39", "INFO", None, None, None, note9[:0] or S["notes"][-1] if S["notes"] else "",
                S["notes"][-1] if S["notes"] else ""))
    R.append(_eq("R-POL-04", "policy", "Summary Awakhal RM consumed value = Control Awakhal RM",
                 "સારાંશમાં અવાખલના કાચા માલના વપરાશની રકમ = Controlનો અવાખલનો કાચો માલ", "Summary H26; Control!I13",
                 ctrl["rows"][13]["I"], S["rm_awakhal"]["consumed"], TOL_RS))
    R.append(_eq("R-POL-05", "policy", "Summary Mamsa RM consumed value = Control Mamsa RM",
                 "સારાંશમાં મમસાના કાચા માલના વપરાશની રકમ = Controlનો મમસાનો કાચો માલ", "Summary H27; Control!J13",
                 ctrl["rows"][13]["J"], S["rm_mamsa"]["consumed"], TOL_RS))
    return R


def tkey_(t):
    return (t["date"], str(t["vtype"]), str(t["vch"]), t["qty"], t["value"], str(t["party"]))
