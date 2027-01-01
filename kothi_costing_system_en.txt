# Kothi Steel Limited - complete costing system (DRAFT FOR CMA REVIEW)

This file has five parts: the specialist costing agent, the knowledge base, the industry knowledge base, the rule engine, and the end-to-end run result.

Folder: /workspace/kothi-steel-costing-system/

- agent/ agent specification and runnable program costing_agent.py
- knowledge_base/ company costing knowledge
- industry_knowledge_base/ steel industry costing knowledge
- rule_engine/ rules and results
- data/company_source/ original company files (confidential company data)
- outputs/ results of the run

The company data is confidential. Before putting anything in a public repository, decide whether data/company_source/ and the outputs derived from it should be included.

Nothing was pushed to GitHub, no email was sent, and no company data was uploaded anywhere.


# Specialist costing agent - specification (draft)

## Purpose
Prepare draft process costing for Kothi Steel Limited (steel billets, castings, TMT) from the company inputs, check it with the rule engine, compare it with the company's own costing sheets, reconcile cost profit with financial profit, and give the CMA a review list.

## What it does
1. Reads the files in data/company_source/ (read only) and records their SHA-256.
2. Reads sales ledgers, trial balance and the summary sheet.
3. Reads quantities and allocation bases from the company workings, because they are not in the eight input files.
4. Rebuilds the cost-centre allocation (Control / Proforma F), including power and factory overhead allocation.
5. Rebuilds product costing: raw material by weight, conversion cost by production, finished stock at current year average cost, admin, selling and finance overheads.
6. Compares every rebuilt value with the company's Costing and Control sheets.
7. Rebuilds the reconciliation.
8. Runs the rule engine and writes the draft report and CMA review list in Gujarati and English.

## What it must not do
- It does not sign, approve, file or send anything.
- It does not change the source files.
- It does not hide mismatches. Every FAIL and REVIEW stays in the review list.
- It does not decide accounting treatment. The CMA decides.

## Run

    python3 agent/costing_agent.py
    python3 agent/costing_agent.py --data <folder> --out <folder>

## Outputs (outputs/)
01 sales ledger summary, 02 trial balance vs Control, 03 rebuilt cost-centre allocation, 04 rebuilt product costing, 05 comparison with company costing, 06 reconciliation, 07 rule results, 08 result JSON, 09 draft report (gu, en), 10 CMA review list (gu, en).

## Knowledge used
- knowledge_base/ company costing knowledge.
- industry_knowledge_base/ steel process-costing knowledge.
- rule_engine/ rules with ids, sources and results.

## Limit
The rebuild starts from the P&L column of the company Control sheet and the allocation bases. Raw material valuation (FIFO, landed cost), depreciation and quantities cannot be rebuilt from the eight input files alone, because those inputs were not supplied.


# Kothi Steel Limited - costing knowledge base (draft)

Knowledge taken from the company's three costing files and eight input files. Each fact has its source. Not approved by a CMA.

## K01. Company and period

- Company: Kothi Steel Limited, Godhra. Costing period: 1 April 2017 to 31 March 2018. (source: Policy A1 B2, C29, C33; Annexure A4 A3)
- Three plants: Godhra; Shreejal plant at Awakhal (on lease); Narmada plant at Mamsa (on lease). (source: Policy A3 C9, E9-E13)
- Products: M.S. Ingots, Casting, CTD Bars, C.I. Mould, Billets, TMT Bars. Production of M.S. Ingots and CTD Bars was discontinued in 2017-18. (source: Policy A2 C45; Summary C31)
- The rolling mill at Godhra is closed; its depreciation is not taken into cost. (source: Summary C32; Control D91)
- Reco, Proforma A-E, the product sheets and List in the workings say 2016-17, but the figures agree with the 2017-18 annexure. (source: Workings Reco C5, List B4; rule R-YR-01)

## K02. Cost accounting policy

- The method is process costing. Conversion costs are first traced to process activities, then allocated within each process to product groups on a suitable basis. (source: Policy A3 C15)
- The company buys steel scrap and converts it into billets or castings. Raw material is valued on FIFO at landed cost. (source: Policy A3 C19)
- Salaries and wages, stores and spares, repairs and maintenance are identified to cost centres where reasonable. Other expenses are collected as factory, administrative, selling and distribution, and financial overheads. (source: Policy A3 C21)
- Utility (power) expenses are recovered from other cost centres on the basis of estimated consumption. (source: Policy A3 C23)
- Production cost centre expenses are recovered on products on the basis of production at each centre. (source: Policy A3 C25)
- Factory overheads are allocated on the basis of conversion cost of production cost centres after allocation of power. (source: Policy A3 C29)
- Administration overheads are allocated on the basis of cost of sales before allocation of these overheads. (source: Policy A3 C31)
- Financial overheads are charged on the basis of cost of sales. Direct selling expenses go to the products sold; common selling expenses are charged on the basis of sales realisation. (source: Policy A3 C33)
- Depreciation is absorbed as manufacturing, administrative or selling overhead depending on the nature and use of the asset. (source: Policy A3 C38)
- Scrap and wastage are valued at realisation value and credited to the cost of the main products. (source: Policy A3 C42)
- In financial records finished goods are valued at cost or market value, whichever is lower; in cost accounts at the current year's average cost. (source: Policy A3 C46)
- Inter-unit transactions are valued at cost for costing. Related party transactions follow Part D5. (source: Policy A3 C50, C52)
- Abnormal, non-recurring and non-cost items are not included in costing; they are shown in the reconciliation statement. (source: Policy A3 C56)
- Cost statements are prepared at the end of the year, based on incomes and expenses in the financial records. (source: Policy A3 C62, C64)

## K03. Cost centres

- Control sheet (Proforma F) columns: G Godhra rolling mill (CTD), H Godhra plant, I Shreejal (Awakhal), J Narmada (Mamsa), K Godhra power, L Godhra factory overheads, M admin, N selling and distribution, O financial. (source: Workings Control G4:O6)
- Column D 'Not for costing': donations, loss on sale of vehicles, income tax, depreciation of the closed rolling mill, P&M scrap sales, amount written back, stock change. (source: Control D29, D43, D56, D91, D101, D108, D112)
- Column E 'Direct treatment': raw material (Godhra), excise and product sales. (source: Control E13, E69:E76, E95:E102)

## K04. Allocation bases

- Salaries and PF: by staff numbers. Total staff 51. (source: Control row 9, 17, 19)
- Staff welfare and bonus: by staff + workers. Total workers 36. (source: Control row 10, 20, 21)
- For Mamsa (J), PF, welfare and bonus are split in the salary ratio (J17/F17). (source: Control J19, J20, J21)
- Director salary and gratuity go fully to admin. (source: Control M18, M22)
- Stores and spares: by stores consumption %. The percentages add to 100.3775%. (source: Control row 11, 25)
- Power: Awakhal and Mamsa power given directly; the balance goes to the Godhra power centre. Godhra power is then split by percentage: Godhra plant 97.4149%, factory overheads 2.05%, admin 0.5351%. (source: Control row 26, 120-123)
- Factory overheads after power go to the Godhra plant (rolling mill is zero). (source: Control row 127-128)
- Within Godhra, salaries, power, stores, repairs and depreciation are split by production quantity. Factory overhead is split in proportion to cost including raw material. (source: Costing H7:N10)
- Mamsa costs are split between billets and TMT in proportion to production. (source: Costing row 19, 21)
- Raw material cost at Godhra is split between casting and billets by weights: casting 1.085, billets 0.867. At Mamsa: billets 0.979, TMT 1.16. (source: Qty. D65:K65, D73:K73)

## K05. Quantity statement

- RM consumed = opening stock + purchases − RM sales − closing stock. Total 110,829.175 MT. (source: Qty. rows 11-18)
- Godhra consumption 74,507.54 MT, Awakhal 12,035.48 MT, Mamsa 24,286.155 MT. (source: Qty. C18, H18, I18)
- Burning loss = consumption − production. Godhra 2,965.358 MT (3.98%), Awakhal 368.667 MT (3.06%), Mamsa 1,770.15 MT (7.29%). (source: Qty. rows 28-30)
- Total production 105,725 MT. Sales = production + opening finished stock − closing finished stock. (source: Qty. rows 34-40)
- Runners and risers generation and consumption are nil this year. (source: Qty. rows 21-22; Summary C34)

## K06. Product statements

- Cost of production = raw material + salaries + power + stores + direct expenses + repairs + depreciation + factory overheads − recoveries. (source: Costing P7:P21)
- Direct expenses of Awakhal and Mamsa include plant rent; their factory overhead column holds security expenses. (source: Costing K17, K19, N17, N19)
- Cost of goods sold = cost of production + opening stock − closing stock. Admin, selling and finance overheads are then added to get cost of sales. (source: Costing rows 31-46)
- Extra amounts are added in the closing stock formulas: Godhra billets 18,90,000; Awakhal 8,50,000; Mamsa billets 2,00,000; TMT 3,580 × 1,402.05. (source: Costing J34, J40, J42, J44)
- Proforma B and C show cost of production and cost of sales for each product. Proforma D shows finished goods movement, Proforma E cost of sales and margin. (source: Workings B&C sheets, Proforma-D, Proforma-E)
- Annexure B2 is the abridged cost statement for each product, taking figures from the workings Costing sheet. D1 shows product-wise margin. (source: Annexure B2 sheets, D1)

## K07. Profit reconciliation

- Profit as per cost accounts ₹2,03,98,617. (source: Reco E19; Costing S46)
- Add: amount written back ₹2,90,508 and P&M scrap sales ₹19,94,075. (source: Reco D25, D26)
- Less: donations ₹1,06,800, loss on sale of vehicles ₹8,54,105, income tax ₹22,860, rolling mill depreciation ₹4,01,869. (source: Reco D33:D37)
- Stock valuation difference ₹70,63,560 (finance stock increase ₹6,25,85,077 − costing stock increase ₹5,55,21,517). (source: Reco D42:E44)
- Profit as per financial accounts ₹2,83,61,126. (source: Reco E47; Control C114; Annexure D2 D34)

## K08. Company inputs

- Trial balance 1 April 2017 to 31 March 2018. Total sales ₹3,19,63,52,564. (source: TB A6, Sales Accounts)
- The summary sheet has product-wise sales, excise, VAT, and RM consumption of Awakhal and Mamsa. (source: Summary rows 7-27)
- The Godhra billet sales ledger was supplied twice; both are identical. (source: Files 06 and 07; rule R-IN-04)
- Combined billet ledger = Godhra + Awakhal + unnamed ledger, with the 38.055 MT inter-unit sale to Kothi Steel Ltd (Mamsa) counted once. (source: Files 08, 09, 10; rule R-IN-05)
- Quantities, staff numbers, percentages and opening stock values are only in the workings, not in the eight input files. (source: Workings Qty., Control, Costing)

## K09. Differences and review points

- Opening finished stock 467.7 MT vs tax audit 468 MT; issued for sales 104,299.7 MT vs 104,300 MT. Difference 0.3 MT. (source: Costing G49:K50; Annexure B1 I55:I57)
- Godhra billet ledger quantity 71,280.5 MT, summary 71,278.965 MT, costing sold 71,217.325 MT. Difference between summary and costing is 61.64 MT. (source: Qty. H38, H41)
- TMT ledger quantity 18,545.34 MT, costing sold 18,617.94 MT. Difference 72.6 MT. (source: TMT ledger; Costing K44)
- Bonus: trial balance ₹5,53,250, Control ₹5,53,350, difference ₹100. (source: TB BONUS; Control C21)
- Professional tax: trial balance closing ₹100, debit side ₹2,500 = Control. Penalty: VAT penalty ₹15,500 + GST fees ₹4,400 = Control ₹19,900. (source: TB; Control C49, C50)
- Godhra installed capacity is 66,000 MT in the workings and 80,000 MT for 2017-18 in the annexure. (source: Billets-G E19; Annexure B1 A51)


# Steel industry costing knowledge base (draft)

Steel, billet, casting and TMT process-costing knowledge supported by this company's policy and statements, plus the earlier general CMA costing knowledge where it applies. No industry rules were invented.

## I01. Process costing in steel

- [company file] In this company the raw material is steel scrap, converted into billets or castings. At Mamsa, TMT is made from billets. (source: Policy A3 C19; Qty. J34 formula)
- [general knowledge] General knowledge: in process costing each process collects its own cost and passes it to the next process. (source: Earlier general costing KB C05.3)

## I02. Burning loss and yield

- [company file] The workings compute burning loss = raw material consumed − production, and show it as a percentage of consumption. (source: Qty. rows 28-30)
- [general knowledge] General knowledge: normal process loss is absorbed by good production; abnormal loss is shown separately. This company has not split its loss into normal and abnormal. (source: Earlier general costing KB C05.3)

## I03. Power and service centre

- [company file] Power is a service cost centre. Its cost is allocated on estimated consumption. (source: Policy A3 C12, C23)
- [company file] Power units are derived per product: Godhra ₹5.04 per unit, Mamsa (4.7 + 7.76)/2. (source: Costing rows 53-60)

## I04. Co-products and weights

- [company file] At Godhra, casting and billets come from the same raw material. Raw material cost is split by weights linked to sales realisation. (source: Qty. B65)
- [company file] The policy says scrap value is credited to the main products; runners and risers are nil this year. (source: Policy A3 C42; Summary C34)

## I05. General cost sheet order

- [general knowledge] General order: material + labour + direct expenses = prime cost; + factory overhead = cost of production; ± finished stock = cost of goods sold; + admin and selling = cost of sales; sales − cost = profit. (source: Earlier costing plan cma_india_costing.md section 1.1)
- [company file] In this company's statement, financial overhead is also added to cost of sales. (source: Costing O31:O46)

## I06. Cost and financial profit reconciliation

- [general knowledge] General knowledge: items taken in one set of accounts but not the other, and stock valuation differences, are shown in the reconciliation. (source: Earlier costing plan cma_india_costing.md section 1.1)
- [company file] In this company the stock difference arises because financial accounts value finished goods at cost or market, whichever is lower, while cost accounts use current year average cost. (source: Policy A3 C46; Reco rows 40-44)

## I07. Proposals

- [proposal] Proposal: collect quantities, staff numbers and allocation percentages each year in separate input files, so the agent can build costing without the workings. (source: Proposal, not from company files)
- [proposal] Proposal: add the explanation of 61.64 MT, the closing stock additions and the 0.3 MT difference as notes in the knowledge base. (source: Proposal, not from company files)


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


# Kothi Steel Limited, Godhra - Costing result (DRAFT FOR CMA REVIEW)

Period: 1 April 2017 to 31 March 2018. Prepared by the specialist costing agent. This is a draft. It is not signed, filed or sent.

## Flow

1. Inputs: trial balance, sales/excise/VAT/RM summary, sales ledgers, and the company workings (for quantities and allocation bases that are not in the input files).
2. Validation rules: 114 rules run. PASS 89, FAIL 8, REVIEW 9, INFO 8.
3. Cost-centre allocation rebuilt from the P&L column and allocation bases: 0 cells differ from the company Control sheet.
4. Product costing rebuilt and compared with the company Costing sheet: 184 values compared, 0 differ by more than Rs. 1.
5. Reconciliation of cost profit with financial profit.
6. This draft report and the CMA review list.

## Product costing (rebuilt)

| Product | Production MT | Cost of production ₹ | Sold MT | Cost of sales ₹ | Net sales ₹ | Margin ₹ |
|---|---:|---:|---:|---:|---:|---:|
| M.S. Ingots (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Casting (Godhra) | 173.480 | 60,28,658.52 | 173.480 | 61,37,935.95 | 61,56,951.00 | 19,015.05 |
| C.I. Mould (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Godhra) | 71,368.702 | 2,08,01,57,103.27 | 71,217.325 | 2,11,05,46,354.95 | 2,12,60,20,108.00 | 1,54,73,753.05 |
| CTD Bars (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Awakhal) | 11,666.813 | 33,80,79,039.89 | 11,577.570 | 34,04,75,844.55 | 34,35,89,931.00 | 31,14,086.45 |
| Billets (Mamsa) | 2,673.775 | 7,62,56,047.66 | 2,713.385 | 7,84,40,135.37 | 7,87,88,807.00 | 3,48,671.63 |
| TMT Bars (Mamsa) | 19,842.230 | 64,04,89,890.62 | 18,617.940 | 60,58,52,765.82 | 60,72,95,857.00 | 14,43,091.18 |
| Total | 1,05,725.000 | 3,14,10,10,739.96 | 1,04,299.700 | 3,14,14,53,036.64 | 3,16,18,51,654.00 | 2,03,98,617.36 |

## Reconciliation

| Item | ₹ |
|---|---:|
| Profit as per cost accounts | 2,03,98,617.36 |
| Add: incomes not considered in cost accounts | 22,84,583.00 |
| Less: expenses not considered in cost accounts | -13,85,634.00 |
| Stock valuation difference (finance - costing) | 70,63,559.64 |
| Profit as per financial accounts (rebuilt) | 2,83,61,126.00 |
| Profit as per financial accounts (books) | 2,83,61,126.00 |
| Difference | 0.00 |

## Failed and review rules

| Rule | Status | Check | Expected | Actual | Difference |
|---|---|---|---:|---:|---:|
| R-IN-06 | REVIEW | Plant of the billet sales ledger with quantity 2,808.74 MT is not named in the file | Mamsa (assumed earlier) | not stated | - |
| R-QTY-07 | FAIL | Opening finished stock: costing 467.7 MT vs tax audit report 468 MT | 468.000 | 467.700 | -0.300 |
| R-QTY-08 | FAIL | Issued for sales: costing 104,299.7 MT vs tax audit report 104,300 MT | 1,04,300.000 | 1,04,299.700 | -0.300 |
| R-QTY-12 | REVIEW | Godhra installed capacity: workings Proforma B says 66,000 MT, annexure B1 note 1 says 80,000 MT for 2017-18 | 80,000.000 | 66,000.000 | -14,000.000 |
| R-SAL-01-billets_g | FAIL | Billets Godhra: sales ledger quantity vs costing sold quantity | 71,217.325 | 71,280.500 | 63.175 |
| R-SAL-01-billets_m | REVIEW | Billets Mamsa: sales ledger quantity vs costing sold quantity | 2,713.385 | - | - |
| R-SAL-01-tmt | FAIL | TMT Bars: sales ledger quantity vs costing sold quantity | 18,617.940 | 18,545.340 | -72.600 |
| R-TB-21 | FAIL | Control P&L column 'Bonus' = trial balance (BONUS) | 5,53,250.000 | 5,53,350.000 | 100.000 |
| R-TB-49 | FAIL | Control P&L column 'Professional Tax' = trial balance (Professional Tax) | 100.000 | 2,500.000 | 2,400.000 |
| R-TB-50 | FAIL | Control P&L column 'Penalty' = trial balance (VAT Penalty) | 15,500.000 | 19,900.000 | 4,400.000 |
| R-TB-79 | REVIEW | Depreciation in Control cannot be traced to the trial balance | - | 3,36,37,873.000 | - |
| R-ALC-03 | REVIEW | Stores consumption % adds to 100% | 100.000 | 100.377 | 0.377 |
| R-ALC-07 | REVIEW | Policy: factory overheads allocated on conversion cost. Workings formula for Godhra products also includes raw material cost | conversion cost | includes RM | - |
| R-ALC-08 | REVIEW | RM cost weightage: label says 'based on quality of RM input' but also 'actually dependent/based on sales realisation rate' | - | - | - |
| R-ALC-09 | REVIEW | Closing finished stock valued at current year average cost plus extra amounts written into the formulas | 0 | 79,59,339.000 | - |
| R-YR-01 | FAIL | Workings sheets labelled 2016-17 while the annexure and policy are for 1 Apr 2017 to 31 Mar 2018 | 2017-18 | 2016-17 | - |
| R-POL-02 | REVIEW | Raw material purchase register / FIFO workings not supplied, so RM valuation cannot be rebuilt from inputs | - | - | - |

## Inputs that are missing

- Raw material purchase register / FIFO valuation workings: Needed to rebuild raw material consumption value independently. Plant-wise RM value is taken from the company Control sheet and summary.
- Raw material stock quantities (opening, purchases, sales, closing) by plant, as a separate company input: Only inside the workings Qty. sheet ('As per data provided by Co.'). Summary note says purchases were entered once for all plants.
- Production and finished goods stock quantities by product, as a separate company input: Only inside the workings Qty. sheet.
- Staff and worker numbers by cost centre, stores consumption %, power units and power allocation %: Allocation bases are only in Control rows 9-11 and 120-121.
- Depreciation schedule / fixed asset register: Depreciation is not a separate account in the trial balance.
- Opening finished goods stock values (previous year cost records): Taken from Costing column H of the workings.
- Mamsa billet sales ledger named as Mamsa: The unnamed ledger (2,808.74 MT) does not match Mamsa costing sales (2,713.385 MT).
- Explanation of 61.64 MT in Godhra billet quantity and of extra amounts added to closing stock values: Needed before the CMA can accept those adjustments.
- Tax audit report (only figures quoted inside the workings and annexure are available): The 0.3 MT difference cannot be traced to the original report.

## CMA review

The CMA should check every FAIL and REVIEW item, decide the treatment, and only then approve. The agent does not sign or file.


# CMA review list (DRAFT)

| Rule | Status | Check | Note | Source |
|---|---|---|---|---|
| R-IN-06 | REVIEW | Plant of the billet sales ledger with quantity 2,808.74 MT is not named in the file | Quantity 2,808.74 MT does not equal Mamsa costing sales 2,713.385 MT. Do not treat this ledger as Mamsa without CMA confirmation. | 09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet' |
| R-QTY-07 | FAIL | Opening finished stock: costing 467.7 MT vs tax audit report 468 MT | Difference 0.3 MT, as marked by the workbook's own 'Check to be zero'. | Costing!G46 vs G49; annexure B1!I55:I57 |
| R-QTY-08 | FAIL | Issued for sales: costing 104,299.7 MT vs tax audit report 104,300 MT | Difference 0.3 MT. | Costing!K46 vs K49; annexure B1!I55:I57 |
| R-QTY-12 | REVIEW | Godhra installed capacity: workings Proforma B says 66,000 MT, annexure B1 note 1 says 80,000 MT for 2017-18 | 66,000 MT is the 2016-17 Godhra capacity in annexure B1 note 2. The workings sheet appears to carry last year's capacity. | Workings Billets-G!E19 vs annexure B1!A51 |
| R-SAL-01-billets_g | FAIL | Billets Godhra: sales ledger quantity vs costing sold quantity | Summary sheet quantity 71278.965 MT. | Godhra billet sales ledger |
| R-SAL-01-billets_m | REVIEW | Billets Mamsa: sales ledger quantity vs costing sold quantity | No input ledger is named Mamsa. The unnamed ledger shows 2808.74 MT. Summary sheet quantity 2713.385 MT. | No ledger named Mamsa |
| R-SAL-01-tmt | FAIL | TMT Bars: sales ledger quantity vs costing sold quantity | Summary sheet quantity 18617.94 MT. | TMT sales ledger |
| R-TB-21 | FAIL | Control P&L column 'Bonus' = trial balance (BONUS) |  | Control!C21; 04_input_trial_balance.xlsx |
| R-TB-49 | FAIL | Control P&L column 'Professional Tax' = trial balance (Professional Tax) |  | Control!C49; 04_input_trial_balance.xlsx |
| R-TB-50 | FAIL | Control P&L column 'Penalty' = trial balance (VAT Penalty) |  | Control!C50; 04_input_trial_balance.xlsx |
| R-TB-79 | REVIEW | Depreciation in Control cannot be traced to the trial balance | Depreciation schedule / fixed asset register not supplied. | Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance |
| R-ALC-03 | REVIEW | Stores consumption % adds to 100% | Total is 100.3775%. The sheet divides by this total, so the full amount is still allocated. | Control!F11 = SUM(G11:N11); H11 = 81.8775-7 |
| R-ALC-07 | REVIEW | Policy: factory overheads allocated on conversion cost. Workings formula for Godhra products also includes raw material cost | CMA to decide whether the basis used matches the stated policy. | Policy A3 (c) C29; Costing!N8 formula =(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13 |
| R-ALC-08 | REVIEW | RM cost weightage: label says 'based on quality of RM input' but also 'actually dependent/based on sales realisation rate' | RM Cost Weightage based on quality of RM Input. But this is actually dependent/based on sales realisation rate | Qty.!B65 |
| R-ALC-09 | REVIEW | Closing finished stock valued at current year average cost plus extra amounts written into the formulas | Extra amounts: billets_g 1,890,000.00, billets_a 850,000.00, billets_m 200,000.00, tmt 5,019,339.00. Policy says finished goods in cost accounts are at current year's average cost. Reason for the additions is not in the files. | Costing!J34, J40, J42, J44; policy A3 (f) C46 |
| R-YR-01 | FAIL | Workings sheets labelled 2016-17 while the annexure and policy are for 1 Apr 2017 to 31 Mar 2018 | 21 cells say 2016-17. Qty., Control and Costing say 2017-18, and the figures agree with the 2017-18 annexure. | Reco!C5; Proforma-A!B8; B&C Ingots!C12; B&C Ingots!C99; Castings!C12; Castings!C99; C.I.Mould!C12; C.I.Mould!C99; B&C CTD Bars!C12; B&C CTD Bars!C99; Billets-G!C12; Billets-G!C99; Billets-A!C12; Billets-A!C99; Billets-M!C12; Billets-M!C99; TMT Bars-M!C12; TMT Bars-M!C99; Proforma-D!C4; Proforma-E!C4; List!B4 |
| R-POL-02 | REVIEW | Raw material purchase register / FIFO workings not supplied, so RM valuation cannot be rebuilt from inputs | Plant-wise RM consumption value is taken from Control (company workings) and the summary sheet. | Input files 04-11 |

## Missing inputs

- Raw material purchase register / FIFO valuation workings: Needed to rebuild raw material consumption value independently. Plant-wise RM value is taken from the company Control sheet and summary.
- Raw material stock quantities (opening, purchases, sales, closing) by plant, as a separate company input: Only inside the workings Qty. sheet ('As per data provided by Co.'). Summary note says purchases were entered once for all plants.
- Production and finished goods stock quantities by product, as a separate company input: Only inside the workings Qty. sheet.
- Staff and worker numbers by cost centre, stores consumption %, power units and power allocation %: Allocation bases are only in Control rows 9-11 and 120-121.
- Depreciation schedule / fixed asset register: Depreciation is not a separate account in the trial balance.
- Opening finished goods stock values (previous year cost records): Taken from Costing column H of the workings.
- Mamsa billet sales ledger named as Mamsa: The unnamed ledger (2,808.74 MT) does not match Mamsa costing sales (2,713.385 MT).
- Explanation of 61.64 MT in Godhra billet quantity and of extra amounts added to closing stock values: Needed before the CMA can accept those adjustments.
- Tax audit report (only figures quoted inside the workings and annexure are available): The 0.3 MT difference cannot be traced to the original report.

