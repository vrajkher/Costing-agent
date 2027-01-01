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
