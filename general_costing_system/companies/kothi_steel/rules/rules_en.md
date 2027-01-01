# Rule catalogue and results (draft)

| Rule | Group | Status | Check | Source |
|---|---|---|---|---|
| R-IN-01 | inputs | PASS | All 11 source files are present and readable | data/company_source/ |
| R-IN-02 | inputs | PASS | Trial balance: total debit = total credit | 04_input_trial_balance.xlsx, Trial Balance!C183:D183 |
| R-IN-03-godhra_billet | inputs | PASS | Godhra billet sales ledger: sum of lines equals its Grand Total quantity | Billet Godhra grand total row 2612 |
| R-IN-03-casting | inputs | PASS | Casting sales ledger: sum of lines equals its Grand Total quantity | Sales of Casting grand total row 24 |
| R-IN-03-awakhal_billet | inputs | PASS | Awakhal billet sales ledger: sum of lines equals its Grand Total quantity | Sales Of Billet grand total row 451 |
| R-IN-03-noname_billet | inputs | PASS | Billet sales ledger, plant not named: sum of lines equals its Grand Total quantity | Sales Of Billet grand total row 129 |
| R-IN-03-combined_billet | inputs | PASS | Combined billet sales ledger: sum of lines equals its Grand Total quantity | Sales Of Billet grand total row 3168 |
| R-IN-03-tmt | inputs | PASS | TMT sales ledger: sum of lines equals its Grand Total quantity | Sales of TMT grand total row 1257 |
| R-IN-04 | inputs | PASS | Godhra billet ledger supplied twice (files 06 and 07) is identical, so it is counted once | 06_input_godhra_billet_and_casting_sales.xlsx / 07_input_godhra_billet_sales.xlsx |
| R-IN-05 | inputs | PASS | Combined billet ledger = Godhra + Awakhal + unnamed ledger, with the inter-unit sale to Kothi Steel Ltd (Mamsa) counted once | 10_input_combined..., 08_input_awakhal... row 78-79, 09_input_billet_sales_plant_not_named... row 45-46 |
| R-IN-06 | inputs | REVIEW | Plant of the billet sales ledger with quantity 2,808.74 MT is not named in the file | 09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet' |
| R-QTY-01-opening | quantity | PASS | RM opening: plant quantities add to company total (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-purchases | quantity | PASS | RM purchases: plant quantities add to company total (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-closing | quantity | PASS | RM closing: plant quantities add to company total (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-sales | quantity | PASS | RM sales: plant quantities add to company total | Qty.!L14 |
| R-QTY-02 | quantity | PASS | RM consumed total = company RM consumed (110,829.175 MT) | Qty.!K18, W24 |
| R-QTY-03 | quantity | PASS | RM consumed split to products adds back to total RM consumed | Qty.!O25, U25 |
| R-QTY-04 | quantity | PASS | Total production = 105,725 MT (also tax audit report figure) | Costing!E47, E49 |
| R-QTY-05-godhra | quantity | PASS | Burning loss godhra is positive (consumption > production) | Qty.!C28:I28 |
| R-QTY-05-awakhal | quantity | PASS | Burning loss awakhal is positive (consumption > production) | Qty.!C28:I28 |
| R-QTY-05-mamsa | quantity | PASS | Burning loss mamsa is positive (consumption > production) | Qty.!C28:I28 |
| R-QTY-06-ingots | quantity | PASS | M.S. Ingots (Godhra): production + opening - closing = sold | Costing row 31 |
| R-QTY-06-casting | quantity | PASS | Casting (Godhra): production + opening - closing = sold | Costing row 32 |
| R-QTY-06-cimould | quantity | PASS | C.I. Mould (Godhra): production + opening - closing = sold | Costing row 33 |
| R-QTY-06-billets_g | quantity | PASS | Billets (Godhra): production + opening - closing = sold | Costing row 34 |
| R-QTY-06-ctd | quantity | PASS | CTD Bars (Godhra): production + opening - closing = sold | Costing row 38 |
| R-QTY-06-billets_a | quantity | PASS | Billets (Awakhal): production + opening - closing = sold | Costing row 40 |
| R-QTY-06-billets_m | quantity | PASS | Billets (Mamsa): production + opening - closing = sold | Costing row 42 |
| R-QTY-06-tmt | quantity | PASS | TMT Bars (Mamsa): production + opening - closing = sold | Costing row 44 |
| R-QTY-07 | quantity | FAIL | Opening finished stock: costing 467.7 MT vs tax audit report 468 MT | Costing!G46 vs G49; annexure B1!I55:I57 |
| R-QTY-08 | quantity | FAIL | Issued for sales: costing 104,299.7 MT vs tax audit report 104,300 MT | Costing!K46 vs K49; annexure B1!I55:I57 |
| R-QTY-09 | quantity | PASS | Closing finished stock: costing vs tax audit report | Costing!I46 vs I49 |
| R-QTY-10 | quantity | PASS | Annexure B1 billet production = Godhra + Awakhal + Mamsa billet production | 02_cost_audit_annexure.xlsx, B1!G23 |
| R-QTY-11-Godhra | quantity | INFO | Godhra production 71,542.182 MT against installed capacity 80,000 MT = 89.43% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-11-Awakhal | quantity | INFO | Awakhal production 11,666.813 MT against installed capacity 12,000 MT = 97.22% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-11-Mamsa | quantity | INFO | Mamsa production 22,516.005 MT against installed capacity 25,200 MT = 89.35% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-12 | quantity | REVIEW | Godhra installed capacity: workings Proforma B says 66,000 MT, annexure B1 note 1 says 80,000 MT for 2017-18 | Workings Billets-G!E19 vs annexure B1!A51 |
| R-SAL-01-casting | sales | PASS | Casting: sales ledger quantity vs costing sold quantity | Casting sales ledger |
| R-SAL-01-billets_g | sales | FAIL | Billets Godhra: sales ledger quantity vs costing sold quantity | Godhra billet sales ledger |
| R-SAL-01-billets_a | sales | PASS | Billets Awakhal: sales ledger quantity vs costing sold quantity | Awakhal billet sales ledger |
| R-SAL-01-billets_m | sales | REVIEW | Billets Mamsa: sales ledger quantity vs costing sold quantity | No ledger named Mamsa |
| R-SAL-01-tmt | sales | FAIL | TMT Bars: sales ledger quantity vs costing sold quantity | TMT sales ledger |
| R-SAL-02-godhra | sales | PASS | Godhra billets: summary quantity 71,278.965 - 61.64 = costing sold 71,217.325 | Qty.!H41 formula '=71278.965-61.64-H40'; Qty.!H38 closing '=-264.247-61.64' |
| R-SAL-03-casting | sales | PASS | Casting ledger net sales = costing net sales realisation | Casting ledger; Costing!R32 |
| R-SAL-03-awakhal | sales | PASS | Awakhal ledger value = costing net sales realisation | Awakhal ledger Grand Total Value; Costing!R40 |
| R-SAL-03-combined | sales | PASS | Combined billet ledger net sales (after debit 10,35,096) = all billets net sales in costing | Combined ledger Grand Total 'Sales Of Billet' column; TB 'Sales Of Billet'; Proforma-E!J19 |
| R-SAL-03-tmt | sales | PASS | TMT ledger value + TMT IGST sales (TB) = costing TMT net sales | TMT ledger; TB 'Sales of TMT IGST'; Costing!R44 |
| R-SAL-04 | sales | PASS | Trial balance total sales = summary grand total net sales | TB 'Sales Accounts' closing; summary G17 |
| R-SAL-05 | sales | INFO | Godhra billet ledger value vs costing Godhra billet net sales | Godhra ledger Grand Total; Costing!R34 |
| R-TB-17 | trial_balance | PASS | Control P&L column 'Salaries & Wages' = trial balance (Salary, Wages) | Control!C17; 04_input_trial_balance.xlsx |
| R-TB-18 | trial_balance | PASS | Control P&L column 'Director Salary' = trial balance (Directors Salary) | Control!C18; 04_input_trial_balance.xlsx |
| R-TB-19 | trial_balance | PASS | Control P&L column 'PF and Leave Encashments' = trial balance (Employers Contribution to PF, Leave Encashment, Employers Contribution to ESIC) | Control!C19; 04_input_trial_balance.xlsx |
| R-TB-20 | trial_balance | PASS | Control P&L column 'Staff and Labour Welfare' = trial balance (Staff Welfare) | Control!C20; 04_input_trial_balance.xlsx |
| R-TB-21 | trial_balance | FAIL | Control P&L column 'Bonus' = trial balance (BONUS) | Control!C21; 04_input_trial_balance.xlsx |
| R-TB-22 | trial_balance | PASS | Control P&L column 'Gratuity' = trial balance (Gratuity) | Control!C22; 04_input_trial_balance.xlsx |
| R-TB-26 | trial_balance | PASS | Control P&L column 'Power' = trial balance (Power Charges) | Control!C26; 04_input_trial_balance.xlsx |
| R-TB-27 | trial_balance | PASS | Control P&L column 'Fuel - Diesel' = trial balance (Diesel Expenses) | Control!C27; 04_input_trial_balance.xlsx |
| R-TB-28 | trial_balance | PASS | Control P&L column 'Labour Charges' = trial balance (Labour Charges) | Control!C28; 04_input_trial_balance.xlsx |
| R-TB-29 | trial_balance | PASS | Control P&L column 'Donations & Gifts' = trial balance (Gift & Donation) | Control!C29; 04_input_trial_balance.xlsx |
| R-TB-30 | trial_balance | PASS | Control P&L column 'Rates & Taxes' = trial balance (Rates & Taxes) | Control!C30; 04_input_trial_balance.xlsx |
| R-TB-31 | trial_balance | PASS | Control P&L column 'Legal & Professional Charges' = trial balance (Legal & Professional Charges, Professional Fees) | Control!C31; 04_input_trial_balance.xlsx |
| R-TB-33 | trial_balance | PASS | Control P&L column 'Repairs & Maintenance - Plant' = trial balance (Repairs To Others, Repairs to P&M) | Control!C33; 04_input_trial_balance.xlsx |
| R-TB-35 | trial_balance | PASS | Control P&L column 'Compensation Cess' = trial balance (Compensation Cess (Exp)) | Control!C35; 04_input_trial_balance.xlsx |
| R-TB-36 | trial_balance | PASS | Control P&L column 'Water Exps.' = trial balance (Water Exp) | Control!C36; 04_input_trial_balance.xlsx |
| R-TB-37 | trial_balance | PASS | Control P&L column 'Rent of portacryo tank' = trial balance (Rent of Portacryo Tank (Gas)) | Control!C37; 04_input_trial_balance.xlsx |
| R-TB-41 | trial_balance | PASS | Control P&L column 'Insurance Charges' = trial balance (Insurance Charges) | Control!C41; 04_input_trial_balance.xlsx |
| R-TB-42 | trial_balance | PASS | Control P&L column 'Freight & Octroi on Sales' = trial balance (Freight Outward to Sales) | Control!C42; 04_input_trial_balance.xlsx |
| R-TB-44 | trial_balance | PASS | Control P&L column 'Bank Charges & Commission' = trial balance (Bank Charges) | Control!C44; 04_input_trial_balance.xlsx |
| R-TB-49 | trial_balance | FAIL | Control P&L column 'Professional Tax' = trial balance (Professional Tax) | Control!C49; 04_input_trial_balance.xlsx |
| R-TB-50 | trial_balance | FAIL | Control P&L column 'Penalty' = trial balance (VAT Penalty) | Control!C50; 04_input_trial_balance.xlsx |
| R-TB-51 | trial_balance | PASS | Control P&L column 'Swachh Bharat Cess & KKC' = trial balance (Swachh Bharat Cess Tax 0.5%, Krishi Kalyan Cess Tax 0.5%) | Control!C51; 04_input_trial_balance.xlsx |
| R-TB-55 | trial_balance | PASS | Control P&L column 'Advt. Exps.' = trial balance (Advertisement Exps.) | Control!C55; 04_input_trial_balance.xlsx |
| R-TB-56 | trial_balance | PASS | Control P&L column 'Income Tax exps.' = trial balance (Incometax) | Control!C56; 04_input_trial_balance.xlsx |
| R-TB-58 | trial_balance | PASS | Control P&L column 'Security Expenses' = trial balance (Security Expense) | Control!C58; 04_input_trial_balance.xlsx |
| R-TB-59 | trial_balance | PASS | Control P&L column 'Interest' = trial balance (Interest  to Bank, Interest To Bank (LC), Interest on Term Loan, Interest on Vehicle Loan, Interest on Loan (Deposit), Interest on Income Tax, Interest on Servicetax, Interest on EPF) | Control!C59; 04_input_trial_balance.xlsx |
| R-TB-60 | trial_balance | PASS | Control P&L column 'Rent - Shreejal Plant' = trial balance (Rent of Shreejal Plant) | Control!C60; 04_input_trial_balance.xlsx |
| R-TB-61 | trial_balance | PASS | Control P&L column 'Rent - Narmada Plant' = trial balance (Rent of Narmada Plant, Rent of Jamuna Plant) | Control!C61; 04_input_trial_balance.xlsx |
| R-TB-65 | trial_balance | PASS | Control P&L column 'Shortage Of Finished Goods' = trial balance (Shortage of Finish Goods) | Control!C65; 04_input_trial_balance.xlsx |
| R-TB-40 | trial_balance | PASS | Control P&L column 'Telephone, Postage, Communication' = trial balance (Telephone Exps., Postage & Telegramme) | Control!C40; 04_input_trial_balance.xlsx |
| R-TB-106 | trial_balance | PASS | Control P&L column 'Interest Receipt' = trial balance (Interest Receipt A/C.) | Control!C106; 04_input_trial_balance.xlsx |
| R-TB-13 | trial_balance | INFO | Control raw material total vs TB raw material purchases + inward freight | Control!C13; TB purchase accounts |
| R-TB-96 | trial_balance | PASS | Control 'Sales Castings' less excise duty = trial balance (Sales of Casting) | Control!C96 + C70; 04_input_trial_balance.xlsx |
| R-TB-99 | trial_balance | PASS | Control 'Sales Billets' less excise duty = trial balance (Sales Of Billet) | Control!C99 + C74; 04_input_trial_balance.xlsx |
| R-TB-100 | trial_balance | PASS | Control 'Sales TMT Bars' less excise duty = trial balance (Sales of TMT, Sales of TMT IGST) | Control!C100 + C75; 04_input_trial_balance.xlsx |
| R-TB-49b | trial_balance | PASS | Professional tax: Control = trial balance debit side (closing is after a credit of 2,400) | Control!C49; TB 'Professional Tax' debit |
| R-TB-50b | trial_balance | PASS | Penalty in Control = TB VAT Penalty + TB GST Fees | Control!C50; TB 'VAT Penalty', 'GST Fees' |
| R-TB-102 | trial_balance | PASS | Control RM sales + other scrap sales (P&M) = TB raw material sales accounts | Control!C101, C102; TB 'Sales Of Raw Material', 'Sales of Raw Material (NE)' |
| R-TB-25 | trial_balance | INFO | Control stores & spares vs TB stores purchases + stores freight/duty | Control!C25; TB stores accounts |
| R-TB-79 | trial_balance | REVIEW | Depreciation in Control cannot be traced to the trial balance | Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance |
| R-ALC-01 | allocation | PASS | Rebuilt cost-centre allocation equals the company's Control sheet (every row and column, and totals) | Control rows 13-130, columns C-O |
| R-ALC-02 | allocation | PASS | Every Control 'Check to Be Zero' cell is zero | Control!P column |
| R-ALC-03 | allocation | REVIEW | Stores consumption % adds to 100% | Control!F11 = SUM(G11:N11); H11 = 81.8775-7 |
| R-ALC-04 | allocation | PASS | Power allocation % adds to 100% | Control!F121 |
| R-ALC-05 | allocation | PASS | Power allocated = power cost centre total | Control!F123 |
| R-ALC-06 | allocation | PASS | Factory overheads allocated = factory overhead pool after power allocation | Control!F128 |
| R-ALC-07 | allocation | REVIEW | Policy: factory overheads allocated on conversion cost. Workings formula for Godhra products also includes raw material cost | Policy A3 (c) C29; Costing!N8 formula =(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13 |
| R-ALC-08 | allocation | REVIEW | RM cost weightage: label says 'based on quality of RM input' but also 'actually dependent/based on sales realisation rate' | Qty.!B65 |
| R-ALC-09 | allocation | REVIEW | Closing finished stock valued at current year average cost plus extra amounts written into the formulas | Costing!J34, J40, J42, J44; policy A3 (f) C46 |
| R-PRD-01 | product_costing | PASS | Rebuilt product costing equals the company's Costing sheet (all products, all cost elements) | Costing rows 7-21 and 31-44 |
| R-PRD-02 | product_costing | PASS | Costing row 25 'Check to be Zero' (product totals vs Control & Qty) all zero | Costing!E25:P25 |
| R-PRD-03 | product_costing | PASS | Costing row 48 'Check to be Zero' all zero | Costing!E48:R48 |
| R-PRD-04 | product_costing | PASS | Annexure D1 total margin = rebuilt cost profit | Annexure D1!E20 |
| R-PRD-05 | product_costing | PASS | Annexure D1 billets margin = Godhra + Awakhal + Mamsa billet margins | Annexure D1!E17 |
| R-PRD-06 | product_costing | PASS | Proforma-E total margin = Costing total margin | Proforma-E!K23, K25 |
| R-REC-01 | reconciliation | PASS | Rebuilt reconciliation reaches financial profit Rs. 2,83,61,126 | Reco!E47, E49; Control!C114 |
| R-REC-02 | reconciliation | PASS | Cost profit Rs. 2,03,98,617 as per company Reco | Reco!E19 |
| R-REC-03 | reconciliation | PASS | Annexure D2 profit as per financial accounts = Control financial profit | Annexure D2!D34, D35 |
| R-REC-04 | reconciliation | PASS | Stock valuation difference = annexure D2 | Annexure D2!D25; Reco!E44 |
| R-YR-01 | year | FAIL | Workings sheets labelled 2016-17 while the annexure and policy are for 1 Apr 2017 to 31 Mar 2018 | Reco!C5; Proforma-A!B8; B&C Ingots!C12; B&C Ingots!C99; Castings!C12; Castings!C99; C.I.Mould!C12; C.I.Mould!C99; B&C CTD Bars!C12; B&C CTD Bars!C99; Billets-G!C12; Billets-G!C99; Billets-A!C12; Billets-A!C99; Billets-M!C12; Billets-M!C99; TMT Bars-M!C12; TMT Bars-M!C99; Proforma-D!C4; Proforma-E!C4; List!B4 |
| R-POL-01 | policy | INFO | Policy: raw material valued on FIFO at landed cost | Policy A3 (b) C19 |
| R-POL-02 | policy | REVIEW | Raw material purchase register / FIFO workings not supplied, so RM valuation cannot be rebuilt from inputs | Input files 04-11 |
| R-POL-03 | policy | INFO | Summary note: RM purchase entry entered once for all plants, so plant-wise RM consumption is not available from purchase entries | 05_input_sales_excise_vat_rm_summary.xlsx, C39 |
| R-POL-04 | policy | PASS | Summary Awakhal RM consumed value = Control Awakhal RM | Summary H26; Control!I13 |
| R-POL-05 | policy | PASS | Summary Mamsa RM consumed value = Control Mamsa RM | Summary H27; Control!J13 |
