# નિયમોની યાદી અને પરિણામ (મુસદ્દો)

| નિયમ | જૂથ | સ્થિતિ | તપાસ | સ્ત્રોત |
|---|---|---|---|---|
| R-IN-01 | inputs | PASS | બધી 11 સ્ત્રોત ફાઇલ હાજર છે અને વાંચી શકાય છે | data/company_source/ |
| R-IN-02 | inputs | PASS | ટ્રાયલ બેલેન્સ: કુલ ઉધાર = કુલ જમા | 04_input_trial_balance.xlsx, Trial Balance!C183:D183 |
| R-IN-03-godhra_billet | inputs | PASS | Godhra billet sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Billet Godhra grand total row 2612 |
| R-IN-03-casting | inputs | PASS | Casting sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales of Casting grand total row 24 |
| R-IN-03-awakhal_billet | inputs | PASS | Awakhal billet sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales Of Billet grand total row 451 |
| R-IN-03-noname_billet | inputs | PASS | Billet sales ledger, plant not named: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales Of Billet grand total row 129 |
| R-IN-03-combined_billet | inputs | PASS | Combined billet sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales Of Billet grand total row 3168 |
| R-IN-03-tmt | inputs | PASS | TMT sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales of TMT grand total row 1257 |
| R-IN-04 | inputs | PASS | ગોધરાનું બિલેટ વેચાણ ખાતું બે વાર (ફાઇલ 06 અને 07) આપ્યું છે; બંને સરખાં છે, તેથી એક જ વાર ગણ્યું છે | 06_input_godhra_billet_and_casting_sales.xlsx / 07_input_godhra_billet_sales.xlsx |
| R-IN-05 | inputs | PASS | ભેગું બિલેટ ખાતું = ગોધરા + અવાખલ + નામ વગરનું ખાતું; Kothi Steel Ltd (Mamsa)ને થયેલું આંતર-એકમ વેચાણ એક જ વાર ગણાય છે | 10_input_combined..., 08_input_awakhal... row 78-79, 09_input_billet_sales_plant_not_named... row 45-46 |
| R-IN-06 | inputs | REVIEW | 2,808.74 MT જથ્થાવાળા બિલેટ વેચાણ ખાતાનો પ્લાન્ટ ફાઇલમાં લખેલો નથી | 09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet' |
| R-QTY-01-opening | quantity | PASS | કાચો માલ opening: પ્લાન્ટના જથ્થાનો સરવાળો કંપનીના કુલ જેટલો (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-purchases | quantity | PASS | કાચો માલ purchases: પ્લાન્ટના જથ્થાનો સરવાળો કંપનીના કુલ જેટલો (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-closing | quantity | PASS | કાચો માલ closing: પ્લાન્ટના જથ્થાનો સરવાળો કંપનીના કુલ જેટલો (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-sales | quantity | PASS | કાચા માલનું વેચાણ: પ્લાન્ટના જથ્થાનો સરવાળો કુલ જેટલો | Qty.!L14 |
| R-QTY-02 | quantity | PASS | કુલ વપરાયેલો કાચો માલ = કંપનીનો કુલ વપરાશ (110,829.175 MT) | Qty.!K18, W24 |
| R-QTY-03 | quantity | PASS | ઉત્પાદન પ્રમાણે વહેંચેલો કાચા માલનો વપરાશ ફરી કુલ જેટલો થાય છે | Qty.!O25, U25 |
| R-QTY-04 | quantity | PASS | કુલ ઉત્પાદન = 105,725 MT (ટૅક્સ ઑડિટ રિપોર્ટમાં પણ આ જ) | Costing!E47, E49 |
| R-QTY-05-godhra | quantity | PASS | godhraનું બર્નિંગ લૉસ ધન છે (વપરાશ > ઉત્પાદન) | Qty.!C28:I28 |
| R-QTY-05-awakhal | quantity | PASS | awakhalનું બર્નિંગ લૉસ ધન છે (વપરાશ > ઉત્પાદન) | Qty.!C28:I28 |
| R-QTY-05-mamsa | quantity | PASS | mamsaનું બર્નિંગ લૉસ ધન છે (વપરાશ > ઉત્પાદન) | Qty.!C28:I28 |
| R-QTY-06-ingots | quantity | PASS | M.S. Ingots (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 31 |
| R-QTY-06-casting | quantity | PASS | Casting (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 32 |
| R-QTY-06-cimould | quantity | PASS | C.I. Mould (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 33 |
| R-QTY-06-billets_g | quantity | PASS | Billets (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 34 |
| R-QTY-06-ctd | quantity | PASS | CTD Bars (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 38 |
| R-QTY-06-billets_a | quantity | PASS | Billets (Awakhal): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 40 |
| R-QTY-06-billets_m | quantity | PASS | Billets (Mamsa): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 42 |
| R-QTY-06-tmt | quantity | PASS | TMT Bars (Mamsa): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 44 |
| R-QTY-07 | quantity | FAIL | તૈયાર માલનો શરૂઆતનો સ્ટોક: પડતરમાં 467.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 468 MT | Costing!G46 vs G49; annexure B1!I55:I57 |
| R-QTY-08 | quantity | FAIL | વેચાણ માટે કાઢેલો જથ્થો: પડતરમાં 104,299.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 104,300 MT | Costing!K46 vs K49; annexure B1!I55:I57 |
| R-QTY-09 | quantity | PASS | તૈયાર માલનો અંતિમ સ્ટોક: પડતર અને ટૅક્સ ઑડિટ રિપોર્ટ | Costing!I46 vs I49 |
| R-QTY-10 | quantity | PASS | જોડાણ B1નું બિલેટ ઉત્પાદન = ગોધરા + અવાખલ + મમસાનું બિલેટ ઉત્પાદન | 02_cost_audit_annexure.xlsx, B1!G23 |
| R-QTY-11-Godhra | quantity | INFO | Godhraનું ઉત્પાદન 71,542.182 MT, સ્થાપિત ક્ષમતા 80,000 MT = 89.43% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-11-Awakhal | quantity | INFO | Awakhalનું ઉત્પાદન 11,666.813 MT, સ્થાપિત ક્ષમતા 12,000 MT = 97.22% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-11-Mamsa | quantity | INFO | Mamsaનું ઉત્પાદન 22,516.005 MT, સ્થાપિત ક્ષમતા 25,200 MT = 89.35% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-12 | quantity | REVIEW | ગોધરાની સ્થાપિત ક્ષમતા: કાર્યપત્રકના Proforma Bમાં 66,000 MT, જોડાણ B1ની નોંધ 1માં 2017-18 માટે 80,000 MT | Workings Billets-G!E19 vs annexure B1!A51 |
| R-SAL-01-casting | sales | PASS | Casting: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | Casting sales ledger |
| R-SAL-01-billets_g | sales | FAIL | Billets Godhra: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | Godhra billet sales ledger |
| R-SAL-01-billets_a | sales | PASS | Billets Awakhal: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | Awakhal billet sales ledger |
| R-SAL-01-billets_m | sales | REVIEW | Billets Mamsa: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | No ledger named Mamsa |
| R-SAL-01-tmt | sales | FAIL | TMT Bars: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | TMT sales ledger |
| R-SAL-02-godhra | sales | PASS | ગોધરા બિલેટ: સારાંશનો જથ્થો 71,278.965 - 61.64 = પડતરમાં વેચાણ 71,217.325 | Qty.!H41 formula '=71278.965-61.64-H40'; Qty.!H38 closing '=-264.247-61.64' |
| R-SAL-03-casting | sales | PASS | કાસ્ટિંગ ખાતાનું ચોખ્ખું વેચાણ = પડતરનું ચોખ્ખું વેચાણ | Casting ledger; Costing!R32 |
| R-SAL-03-awakhal | sales | PASS | અવાખલ ખાતાની રકમ = પડતરનું ચોખ્ખું વેચાણ | Awakhal ledger Grand Total Value; Costing!R40 |
| R-SAL-03-combined | sales | PASS | ભેગા બિલેટ ખાતાનું ચોખ્ખું વેચાણ (10,35,096 ઉધાર પછી) = પડતરમાં બધા બિલેટનું ચોખ્ખું વેચાણ | Combined ledger Grand Total 'Sales Of Billet' column; TB 'Sales Of Billet'; Proforma-E!J19 |
| R-SAL-03-tmt | sales | PASS | TMT ખાતાની રકમ + TMT IGST વેચાણ (ટ્રાયલ બેલેન્સ) = પડતરનું TMT ચોખ્ખું વેચાણ | TMT ledger; TB 'Sales of TMT IGST'; Costing!R44 |
| R-SAL-04 | sales | PASS | ટ્રાયલ બેલેન્સનું કુલ વેચાણ = સારાંશનું કુલ ચોખ્ખું વેચાણ | TB 'Sales Accounts' closing; summary G17 |
| R-SAL-05 | sales | INFO | ગોધરા બિલેટ ખાતાની રકમ અને પડતરનું ગોધરા બિલેટ ચોખ્ખું વેચાણ | Godhra ledger Grand Total; Costing!R34 |
| R-TB-17 | trial_balance | PASS | Controlના P&L ખાનામાં 'Salaries & Wages' = ટ્રાયલ બેલેન્સ (Salary, Wages) | Control!C17; 04_input_trial_balance.xlsx |
| R-TB-18 | trial_balance | PASS | Controlના P&L ખાનામાં 'Director Salary' = ટ્રાયલ બેલેન્સ (Directors Salary) | Control!C18; 04_input_trial_balance.xlsx |
| R-TB-19 | trial_balance | PASS | Controlના P&L ખાનામાં 'PF and Leave Encashments' = ટ્રાયલ બેલેન્સ (Employers Contribution to PF, Leave Encashment, Employers Contribution to ESIC) | Control!C19; 04_input_trial_balance.xlsx |
| R-TB-20 | trial_balance | PASS | Controlના P&L ખાનામાં 'Staff and Labour Welfare' = ટ્રાયલ બેલેન્સ (Staff Welfare) | Control!C20; 04_input_trial_balance.xlsx |
| R-TB-21 | trial_balance | FAIL | Controlના P&L ખાનામાં 'Bonus' = ટ્રાયલ બેલેન્સ (BONUS) | Control!C21; 04_input_trial_balance.xlsx |
| R-TB-22 | trial_balance | PASS | Controlના P&L ખાનામાં 'Gratuity' = ટ્રાયલ બેલેન્સ (Gratuity) | Control!C22; 04_input_trial_balance.xlsx |
| R-TB-26 | trial_balance | PASS | Controlના P&L ખાનામાં 'Power' = ટ્રાયલ બેલેન્સ (Power Charges) | Control!C26; 04_input_trial_balance.xlsx |
| R-TB-27 | trial_balance | PASS | Controlના P&L ખાનામાં 'Fuel - Diesel' = ટ્રાયલ બેલેન્સ (Diesel Expenses) | Control!C27; 04_input_trial_balance.xlsx |
| R-TB-28 | trial_balance | PASS | Controlના P&L ખાનામાં 'Labour Charges' = ટ્રાયલ બેલેન્સ (Labour Charges) | Control!C28; 04_input_trial_balance.xlsx |
| R-TB-29 | trial_balance | PASS | Controlના P&L ખાનામાં 'Donations & Gifts' = ટ્રાયલ બેલેન્સ (Gift & Donation) | Control!C29; 04_input_trial_balance.xlsx |
| R-TB-30 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rates & Taxes' = ટ્રાયલ બેલેન્સ (Rates & Taxes) | Control!C30; 04_input_trial_balance.xlsx |
| R-TB-31 | trial_balance | PASS | Controlના P&L ખાનામાં 'Legal & Professional Charges' = ટ્રાયલ બેલેન્સ (Legal & Professional Charges, Professional Fees) | Control!C31; 04_input_trial_balance.xlsx |
| R-TB-33 | trial_balance | PASS | Controlના P&L ખાનામાં 'Repairs & Maintenance - Plant' = ટ્રાયલ બેલેન્સ (Repairs To Others, Repairs to P&M) | Control!C33; 04_input_trial_balance.xlsx |
| R-TB-35 | trial_balance | PASS | Controlના P&L ખાનામાં 'Compensation Cess' = ટ્રાયલ બેલેન્સ (Compensation Cess (Exp)) | Control!C35; 04_input_trial_balance.xlsx |
| R-TB-36 | trial_balance | PASS | Controlના P&L ખાનામાં 'Water Exps.' = ટ્રાયલ બેલેન્સ (Water Exp) | Control!C36; 04_input_trial_balance.xlsx |
| R-TB-37 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rent of portacryo tank' = ટ્રાયલ બેલેન્સ (Rent of Portacryo Tank (Gas)) | Control!C37; 04_input_trial_balance.xlsx |
| R-TB-41 | trial_balance | PASS | Controlના P&L ખાનામાં 'Insurance Charges' = ટ્રાયલ બેલેન્સ (Insurance Charges) | Control!C41; 04_input_trial_balance.xlsx |
| R-TB-42 | trial_balance | PASS | Controlના P&L ખાનામાં 'Freight & Octroi on Sales' = ટ્રાયલ બેલેન્સ (Freight Outward to Sales) | Control!C42; 04_input_trial_balance.xlsx |
| R-TB-44 | trial_balance | PASS | Controlના P&L ખાનામાં 'Bank Charges & Commission' = ટ્રાયલ બેલેન્સ (Bank Charges) | Control!C44; 04_input_trial_balance.xlsx |
| R-TB-49 | trial_balance | FAIL | Controlના P&L ખાનામાં 'Professional Tax' = ટ્રાયલ બેલેન્સ (Professional Tax) | Control!C49; 04_input_trial_balance.xlsx |
| R-TB-50 | trial_balance | FAIL | Controlના P&L ખાનામાં 'Penalty' = ટ્રાયલ બેલેન્સ (VAT Penalty) | Control!C50; 04_input_trial_balance.xlsx |
| R-TB-51 | trial_balance | PASS | Controlના P&L ખાનામાં 'Swachh Bharat Cess & KKC' = ટ્રાયલ બેલેન્સ (Swachh Bharat Cess Tax 0.5%, Krishi Kalyan Cess Tax 0.5%) | Control!C51; 04_input_trial_balance.xlsx |
| R-TB-55 | trial_balance | PASS | Controlના P&L ખાનામાં 'Advt. Exps.' = ટ્રાયલ બેલેન્સ (Advertisement Exps.) | Control!C55; 04_input_trial_balance.xlsx |
| R-TB-56 | trial_balance | PASS | Controlના P&L ખાનામાં 'Income Tax exps.' = ટ્રાયલ બેલેન્સ (Incometax) | Control!C56; 04_input_trial_balance.xlsx |
| R-TB-58 | trial_balance | PASS | Controlના P&L ખાનામાં 'Security Expenses' = ટ્રાયલ બેલેન્સ (Security Expense) | Control!C58; 04_input_trial_balance.xlsx |
| R-TB-59 | trial_balance | PASS | Controlના P&L ખાનામાં 'Interest' = ટ્રાયલ બેલેન્સ (Interest  to Bank, Interest To Bank (LC), Interest on Term Loan, Interest on Vehicle Loan, Interest on Loan (Deposit), Interest on Income Tax, Interest on Servicetax, Interest on EPF) | Control!C59; 04_input_trial_balance.xlsx |
| R-TB-60 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rent - Shreejal Plant' = ટ્રાયલ બેલેન્સ (Rent of Shreejal Plant) | Control!C60; 04_input_trial_balance.xlsx |
| R-TB-61 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rent - Narmada Plant' = ટ્રાયલ બેલેન્સ (Rent of Narmada Plant, Rent of Jamuna Plant) | Control!C61; 04_input_trial_balance.xlsx |
| R-TB-65 | trial_balance | PASS | Controlના P&L ખાનામાં 'Shortage Of Finished Goods' = ટ્રાયલ બેલેન્સ (Shortage of Finish Goods) | Control!C65; 04_input_trial_balance.xlsx |
| R-TB-40 | trial_balance | PASS | Controlના P&L ખાનામાં 'Telephone, Postage, Communication' = ટ્રાયલ બેલેન્સ (Telephone Exps., Postage & Telegramme) | Control!C40; 04_input_trial_balance.xlsx |
| R-TB-106 | trial_balance | PASS | Controlના P&L ખાનામાં 'Interest Receipt' = ટ્રાયલ બેલેન્સ (Interest Receipt A/C.) | Control!C106; 04_input_trial_balance.xlsx |
| R-TB-13 | trial_balance | INFO | Controlનો કાચા માલનો કુલ ખર્ચ અને ટ્રાયલ બેલેન્સની કાચા માલની ખરીદી + અંદરનું ભાડું | Control!C13; TB purchase accounts |
| R-TB-96 | trial_balance | PASS | Controlનું 'Sales Castings' ઓછું એક્સાઇઝ = ટ્રાયલ બેલેન્સ (Sales of Casting) | Control!C96 + C70; 04_input_trial_balance.xlsx |
| R-TB-99 | trial_balance | PASS | Controlનું 'Sales Billets' ઓછું એક્સાઇઝ = ટ્રાયલ બેલેન્સ (Sales Of Billet) | Control!C99 + C74; 04_input_trial_balance.xlsx |
| R-TB-100 | trial_balance | PASS | Controlનું 'Sales TMT Bars' ઓછું એક્સાઇઝ = ટ્રાયલ બેલેન્સ (Sales of TMT, Sales of TMT IGST) | Control!C100 + C75; 04_input_trial_balance.xlsx |
| R-TB-49b | trial_balance | PASS | પ્રોફેશનલ ટૅક્સ: Control = ટ્રાયલ બેલેન્સની ઉધાર બાજુ (જમા 2,400 પછી બાકી અલગ છે) | Control!C49; TB 'Professional Tax' debit |
| R-TB-50b | trial_balance | PASS | Controlનો દંડ = ટ્રાયલ બેલેન્સનો VAT દંડ + GST ફી | Control!C50; TB 'VAT Penalty', 'GST Fees' |
| R-TB-102 | trial_balance | PASS | Controlનું કાચા માલનું વેચાણ + અન્ય સ્ક્રેપ વેચાણ (P&M) = ટ્રાયલ બેલેન્સનાં કાચા માલ વેચાણ ખાતાં | Control!C101, C102; TB 'Sales Of Raw Material', 'Sales of Raw Material (NE)' |
| R-TB-25 | trial_balance | INFO | Controlનો સ્ટોર્સ અને સ્પેર્સ ખર્ચ અને ટ્રાયલ બેલેન્સની સ્ટોર્સ ખરીદી + ભાડું/ડ્યુટી | Control!C25; TB stores accounts |
| R-TB-79 | trial_balance | REVIEW | Controlનો ઘસારો ટ્રાયલ બેલેન્સમાં અલગ ખાતા તરીકે મળતો નથી | Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance |
| R-ALC-01 | allocation | PASS | ફરી કરેલી ખર્ચ કેન્દ્રની વહેંચણી કંપનીના Control પત્રક જેટલી છે (દરેક લીટી, ખાનું અને કુલ) | Control rows 13-130, columns C-O |
| R-ALC-02 | allocation | PASS | Controlનાં બધાં 'Check to Be Zero' ખાનાં શૂન્ય છે | Control!P column |
| R-ALC-03 | allocation | REVIEW | સ્ટોર્સ વપરાશની ટકાવારીનો સરવાળો 100% | Control!F11 = SUM(G11:N11); H11 = 81.8775-7 |
| R-ALC-04 | allocation | PASS | પાવર વહેંચણીની ટકાવારીનો સરવાળો 100% | Control!F121 |
| R-ALC-05 | allocation | PASS | વહેંચેલો પાવર = પાવર ખર્ચ કેન્દ્રનો કુલ ખર્ચ | Control!F123 |
| R-ALC-06 | allocation | PASS | વહેંચેલો કારખાનાનો ઉપરી ખર્ચ = પાવર વહેંચણી પછીનો કારખાનાના ઉપરી ખર્ચનો કુલ | Control!F128 |
| R-ALC-07 | allocation | REVIEW | નીતિ: કારખાનાનો ઉપરી ખર્ચ રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે. ગોધરાનાં ઉત્પાદનો માટે કાર્યપત્રકનું સૂત્ર કાચા માલનો ખર્ચ પણ ગણે છે | Policy A3 (c) C29; Costing!N8 formula =(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13 |
| R-ALC-08 | allocation | REVIEW | કાચા માલના ખર્ચનું વજન: લેબલમાં 'કાચા માલની ગુણવત્તા પર આધારિત' લખ્યું છે, પણ 'ખરેખર વેચાણના ભાવ પર આધારિત' પણ લખ્યું છે | Qty.!B65 |
| R-ALC-09 | allocation | REVIEW | તૈયાર માલનો અંતિમ સ્ટોક ચાલુ વર્ષની સરેરાશ પડતર ઉપરાંત સૂત્રમાં ઉમેરેલી વધારાની રકમે ગણ્યો છે | Costing!J34, J40, J42, J44; policy A3 (f) C46 |
| R-PRD-01 | product_costing | PASS | ફરી કરેલી ઉત્પાદન પડતર કંપનીના Costing પત્રક જેટલી છે (બધાં ઉત્પાદન, બધા ખર્ચ) | Costing rows 7-21 and 31-44 |
| R-PRD-02 | product_costing | PASS | Costingની લીટી 25 'Check to be Zero' (ઉત્પાદનનો કુલ અને Control તથા Qty) બધાં શૂન્ય | Costing!E25:P25 |
| R-PRD-03 | product_costing | PASS | Costingની લીટી 48 'Check to be Zero' બધાં શૂન્ય | Costing!E48:R48 |
| R-PRD-04 | product_costing | PASS | જોડાણ D1નો કુલ નફો = ફરી ગણેલો પડતર નફો | Annexure D1!E20 |
| R-PRD-05 | product_costing | PASS | જોડાણ D1નો બિલેટ નફો = ગોધરા + અવાખલ + મમસા બિલેટનો નફો | Annexure D1!E17 |
| R-PRD-06 | product_costing | PASS | Proforma-Eનો કુલ નફો = Costingનો કુલ નફો | Proforma-E!K23, K25 |
| R-REC-01 | reconciliation | PASS | ફરી કરેલો મેળ નાણાકીય નફા ₹2,83,61,126 સુધી પહોંચે છે | Reco!E47, E49; Control!C114 |
| R-REC-02 | reconciliation | PASS | કંપનીના Reco મુજબ પડતર નફો ₹2,03,98,617 | Reco!E19 |
| R-REC-03 | reconciliation | PASS | જોડાણ D2નો નાણાકીય હિસાબ મુજબ નફો = Controlનો નાણાકીય નફો | Annexure D2!D34, D35 |
| R-REC-04 | reconciliation | PASS | સ્ટોક મૂલ્યાંકનનો તફાવત = જોડાણ D2 | Annexure D2!D25; Reco!E44 |
| R-YR-01 | year | FAIL | કાર્યપત્રકનાં પત્રકો પર 2016-17 લખ્યું છે, જ્યારે જોડાણ અને નીતિ 1 એપ્રિલ 2017થી 31 માર્ચ 2018 માટે છે | Reco!C5; Proforma-A!B8; B&C Ingots!C12; B&C Ingots!C99; Castings!C12; Castings!C99; C.I.Mould!C12; C.I.Mould!C99; B&C CTD Bars!C12; B&C CTD Bars!C99; Billets-G!C12; Billets-G!C99; Billets-A!C12; Billets-A!C99; Billets-M!C12; Billets-M!C99; TMT Bars-M!C12; TMT Bars-M!C99; Proforma-D!C4; Proforma-E!C4; List!B4 |
| R-POL-01 | policy | INFO | નીતિ: કાચા માલનું મૂલ્ય FIFO અને લૅન્ડેડ કૉસ્ટ પર | Policy A3 (b) C19 |
| R-POL-02 | policy | REVIEW | કાચા માલની ખરીદીનું રજિસ્ટર / FIFO કાર્યપત્રક આપ્યું નથી, તેથી ઇનપુટમાંથી કાચા માલનું મૂલ્ય ફરી બનાવી શકાતું નથી | Input files 04-11 |
| R-POL-03 | policy | INFO | સારાંશની નોંધ: કાચા માલની ખરીદી બધા પ્લાન્ટ માટે એકસાથે નોંધાઈ છે, તેથી ખરીદીની નોંધમાંથી પ્લાન્ટ પ્રમાણે વપરાશ મળતો નથી | 05_input_sales_excise_vat_rm_summary.xlsx, C39 |
| R-POL-04 | policy | PASS | સારાંશમાં અવાખલના કાચા માલના વપરાશની રકમ = Controlનો અવાખલનો કાચો માલ | Summary H26; Control!I13 |
| R-POL-05 | policy | PASS | સારાંશમાં મમસાના કાચા માલના વપરાશની રકમ = Controlનો મમસાનો કાચો માલ | Summary H27; Control!J13 |
