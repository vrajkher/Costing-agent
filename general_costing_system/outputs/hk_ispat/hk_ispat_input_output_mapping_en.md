# HK Ispat Private Limited, Godhra — Input and Output Mapping

Draft for CMA review. Confidential company data. Year: **not settled**, because the supplied files carry different year labels. No year was chosen.

This document uses only the 12 supplied files and the HK Ispat costing run. Missing inputs are marked **Missing**. No missing figure has been filled in.

**Eight files were supplied as input and four as output.** **Size-wise quantities, MT per hour, opening finished goods values at cost, typed Control amounts and allocation bases were not given as separate inputs. The system took them from the workings (03).** The input files are used to check purchases, sales and stock; the program does not copy their figures into the workings.

All source files are in `companies/hk_ispat/data/company_source/`. Files 01 to 12 below mean the files in section 1. `03 Control!C11` means cell C11 of the Control sheet in file 03. Files produced by the system are in `outputs/hk_ispat/`.

## Contents

1. Supplied files
2. How to fill data and get results
3. Input files — 05 to 12
4. Quantities — file 03, Qty
5. Control allocation — file 03, Control
6. Size-wise product costing — file 03, Costing
7. Reconciliation — file 03, Reco
8. Supplied output files used for comparison
9. Files produced by the system
10. Year labels and open checks
11. Missing inputs

## 1. Supplied files

| File | Role | Sheets | What is read | Output |
|---|---|---|---|---|
| `01_cost_audit_annexure.xlsx` | Supplied output; comparison | A4, B1, B2 TMT, B2 Round, Part-C NA, C1, Part C (2), Part C (2A,B,C), D1, D2, D3, D4, D5, D6 | A4, B1, B2 TMT, B2 Round, D1, D2 and D5 are read for checks. The Part C sheets contain #REF!. | 06, 07, 07b, 07c |
| `02_annexure_a1_a2_a3_policy.xls` | Supplied output; reference | A1, A2, A3 | Old Excel file. Its converted copy is below. | - |
| `02_annexure_a1_a2_a3_policy_converted.xlsx` | Supplied output; reference | A1, A2, A3 | A1 general information, A2 cost auditor, A3 cost accounting policy. Year labels are read. | 07c, 07 |
| `03_costing_workings.xlsx` | Supplied output; used for calculation | Qty, Control, Costing, Reco, Proforma-A, Proforma-B,C | Qty, Control, Costing and Reco give the calculation inputs and the comparison values. | 01 to 11 |
| `04_cost_audit_report_cra3.doc` | Supplied output; reference | Word | Form CRA-3. The year is read from the report text. | 07c, 07 |
| `05_input_sales_gst_register.xlsx` | input | Sales -GST Register | GST sales register, local and inter-state | 01, 07 |
| `06_input_raw_material_purchase_gst_18.xlsx` | input | Sheet1 | Raw material GST purchases | 01, 07 |
| `07_input_sales_gst_18_ledger.xlsx` | input | Sales - GST - 18% | GST sales ledger, including trading sales | 01, 07 |
| `08_input_stock_summary.xlsx` | input | Stock Summary | Stock summary, size-wise | 01, 07 |
| `09_input_sales_inter_state_18.xlsx` | input | Sales ( Inter State ) - 18% | Inter-state sales | 01, 07 |
| `10_input_purchase_register.xlsx` | input | Purchase Register | Purchase register, full year | 01, 07 |
| `11_input_sales_4pct.xlsx` | input | Sales @ 4% | Excise period sales, April-June | 01, 07 |
| `12_input_raw_material_purchase_apr_jun.xlsx` | input | RAW MATERAIL (Purchase) | Raw material purchases, April-June | 01, 07 |

SHA256SUMS checks that the file copies are unchanged (rule R-IN-04).

## 2. How to fill data and get results

1. Keep the original files unchanged. To fill new data, copy all files and `SHA256SUMS` to a separate folder with the same names. If a file is changed, R-IN-04 reports FAIL because its checksum no longer matches the original.
2. Read the purchase, sales and stock figures in the input files (05 to 12). If the same figures have to be entered in the workings, enter them in the cells shown in section 3.
3. Enter the profit and loss amounts in column C of `03 Control`. Section 5 shows which column each row goes to. Keep the typed splits (D26, E26, F26, G30, J49, D59, I84, J102) in the same cells.
4. In `03 Qty`, enter raw material, finished goods and scrap quantities (C6 to D33) and, for each size, opening, production, closing, sales, sales amount and MT per hour (rows 41 to 50).
5. In `03 Costing`, keep the opening finished goods values at cost in column G (rows 26 to 35) and the closing stock adjustment in I22.
6. In `03 Reco`, keep the incomes and expenses of the financial account (D18 to D31) and the stock values (D35, D36).
7. Run: `cd /workspace/costing-system-general` and `python3 run.py --company hk_ispat`. For a separate folder, give `--data` and `--out`.
8. Results appear in `outputs/hk_ispat/`: 08 costing result, 09 draft report, 10 CMA review list. 07 holds the rule results.
9. The CMA checks the open REVIEW items, the year and the missing inputs. The draft is not signed, filed or sent.

## 3. Input files — 05 to 12

Each ledger has dated lines. Columns: A date, B party, C voucher type, D quantity, E rate, F gross total, then account and tax columns.

| Ledger | File | Period label | Lines | Qty MT | From | To |
|---|---|---|---:|---:|---|---|
| sales_gst_register | `05_input_sales_gst_register.xlsx` | 1-Apr-2017 to 31-Mar-2018 | 4233 | 52,724.955 | 2017-07-01 | 2018-03-31 |
| rm_purchase_gst | `06_input_raw_material_purchase_gst_18.xlsx` | 1-Apr-2017 to 31-Mar-2018 | 1919 | 52,324.445 | 2017-07-01 | 2018-03-31 |
| sales_gst_ledger | `07_input_sales_gst_18_ledger.xlsx` | 1-Apr-2017 to 31-Mar-2018 | 4424 | 57,494.945 | 2017-07-01 | 2018-03-31 |
| sales_interstate | `09_input_sales_inter_state_18.xlsx` | 1-Apr-2017 to 31-Mar-2018 | 7 | 138.410 | 2017-07-09 | 2017-09-28 |
| purchase_register | `10_input_purchase_register.xlsx` | 1-Apr-2017 to 31-Mar-2018 | 3300 | 75,920.130 | 2017-04-01 | 2018-03-31 |
| sales_4pct | `11_input_sales_4pct.xlsx` | 1-Apr-2017 to 31-Mar-2018 | 1503 | 19,135.805 | 2017-04-01 | 2017-06-30 |
| rm_purchase_apr_jun | `12_input_raw_material_purchase_apr_jun.xlsx` | 1-Apr-2017 to 30-Jun-2017 | 686 | 18,103.900 | 2017-04-01 | 2017-06-30 |

### 3.1 Where the inputs are checked

| Input | Figure | Compared with | Rule |
|---|---|---|---|
| 12 + 06 | Raw material purchases 18,103.9 + 52,324.445 = 70,428.345 MT; value Rs. 2,09,05,97,077.60 | Qty C8; Control C11; Purchase Register H3314 | 07_rule_results.csv |
| 10 | Purchase register notes: March month ingots average rate I3311 34,700; average rate H3315 27,536.7953 | Costing I22 = 34,700 - 27,536.7953 | R-PRD-05 |
| 11 + 05 | Net sales: Sales @ 4% Excise-Sales + GST register local + inter-state | Qty J61 | R-SAL-04 |
| 11 + 05 | Sales quantity: Sales @ 4% Excise-Sales + Sales GST Register | Qty C33 + D33 | R-SAL-01-QTY |
| 11 + 07 | Trading sales | Control C116 - C29 | R-SAL-03-TRADING |
| 09 | Inter-state sales ledger | inter-state column of 05 | R-SAL-03-INTERSTATE |
| 07 | Sales GST 18% ledger, 'Sales -GST' voucher | local sales column of 05 | R-SAL-03-GSTLEDGER |
| 08 | Finished goods opening B13 + Kay 2 B25 | Qty C27 | R-STK-FG-OPEN |
| 08 | Finished goods inward E13 | Qty C25 | R-STK-FG-PROD |
| 08 | Size-wise opening B, inward E, outward H, closing K (rows 14, 15, 17-24) | Qty D, E, G, F rows 41-50 | R-STK-tmt_*, R-STK-round |
| 08 | Raw material B32, E32, H32, K32 | Qty C6, C8, C16, C14 | 07_rule_results.csv |

The sales ledgers have no product or size column, so size-wise sales cannot be checked from the inputs.

## 4. Quantities — file 03, Qty

| Item | Cell | Qty MT |
|---|---|---:|
| Raw material opening | Qty!C6 | 98.525 |
| Raw material purchase | Qty!C8 | 70,428.345 |
| Returns | Qty!C9 | 0.000 |
| Raw material closing (less) | Qty!C14 | -515.670 |
| Raw material consumption | Qty!C16 | 70,011.200 |
| Net production | Qty!C18 | 69,680.263 |
| Burning loss | Qty!C20 | 330.937 |
| Finished goods production | Qty!C25 | 67,929.918 |
| Scrap production | Qty!D25 | 1,750.345 |
| Finished goods opening | Qty!C27 | 5,017.852 |
| Finished goods closing (less) | Qty!C31 | -3,465.040 |
| Finished goods sales | Qty!C33 | 69,482.730 |
| Scrap sales | Qty!D33 | 1,762.935 |
| Check to be zero | Qty!C34 | 0.335 |

### 4.1 Size-wise

Columns: D opening, E production, F closing, G sales, H sales amount as per stock summary, I allocated sales amount, J MT per hour, K hours.

| Product | Row | Opening | Production | Closing | Sales | Allocated sales ₹ | MT/hour | Hours |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TMT Bars 6 MM | 41 | 18.325 | 326.715 | 2.475 | 342.565 | 1,06,69,169.50 | 5.5 | 59.403 |
| TMT Bars 8 MM | 42 | 801.638 | 18,555.865 | 643.578 | 18,713.925 | 63,76,12,510.01 | 6.0 | 3,092.644 |
| TMT Bars 10 MM | 43 | 826.480 | 16,505.465 | 483.655 | 16,848.290 | 55,34,22,392.10 | 6.5 | 2,539.302 |
| TMT Bars 12 MM | 44 | 928.390 | 12,726.375 | 670.743 | 12,984.022 | 41,72,43,697.72 | 7.0 | 1,818.054 |
| TMT Bars 16 MM | 45 | 862.358 | 11,164.535 | 469.808 | 11,557.085 | 37,12,84,069.76 | 8.0 | 1,395.567 |
| TMT Bars 20 MM | 46 | 766.573 | 4,803.800 | 672.728 | 4,897.645 | 15,64,10,228.95 | 9.0 | 533.756 |
| TMT Bars 25 MM | 47 | 711.275 | 2,176.620 | 495.915 | 2,391.980 | 7,80,49,412.09 | 10.0 | 217.662 |
| TMT Bars 28 MM | 48 | 5.248 | 0.000 | 0.000 | 5.248 | 1,41,315.96 | 10.0 | 0.000 |
| TMT Bars 32 MM | 49 | 96.653 | 531.665 | 26.138 | 602.180 | 2,01,00,466.49 | 10.0 | 53.166 |
| Round Bar | 50 | 0.912 | 1,138.878 | 0.000 | 1,139.790 | 3,46,58,672.41 | 5.0 | 227.776 |

TMT 8 MM production E42 = 18536.415+19.45. This 19.45 MT is not in the Stock Summary (R-STK-tmt_8, R-STK-FG-PROD).

## 5. Control allocation — file 03, Control

Columns: C profit and loss, D items not relating to costing, E direct, F manufacturing, G plant overheads, H power, I administrative, J selling and distribution, K financial, L check.

| Row | Item | C amount ₹ | Allocation basis |
|---:|---|---:|---|
| 10 | Add:Opennig | 32,24,596.00 | E = balance |
| 11 | Add:Purchase | 2,09,05,97,077.00 | E = balance |
| 12 | Less:Closing | -1,76,03,141.00 | E = balance |
| 13 | Raw Materials Consumption | 2,07,62,18,532.00 | subtotal |
| 16 | Add:Opennig | 1,19,73,883.00 | F = balance |
| 17 | Add:Purchase | 3,97,77,305.00 | F = balance |
| 18 | Less:Closing | -1,12,60,605.00 | F = balance |
| 19 | Consumable Stores & Spares Consumption | 4,04,90,583.00 | subtotal |
| 21 | (c) Trading Purchase | 10,75,87,335.00 | D = balance |
| 24 | - Power & Fuel | 7,33,94,135.00 | H = balance |
| 25 | - Labour Charges | 18,58,248.00 | F = balance |
| 26 | - Freight Inward | 40,65,146.00 | D typed in D26; E typed in E26; F typed in F26 |
| 27 | - Diesel Expenses | 12,03,258.00 | G = balance |
| 28 | - Excise duty on finished goods | 6,88,58,894.00 | E = balance |
| 29 | - Excise duty on Trading | 17,83,789.00 | D = balance |
| 30 | - Repairs to Plant & Machinery | 0.00 | G typed in G30; F = balance |
| 31 | Sub total | 15,11,63,470.00 | subtotal |
| 39 | Sub Total | 18,02,95,938.27 | D = balance |
| 45 | Sub Total | -15,57,07,594.19 | D = balance |
| 46 | Sub total | 2,45,88,344.08 | subtotal |
| 49 | - Salary & Wages | 37,64,327.00 | F = 82% of amount; G = 12% of amount; I = 6% of amount; J typed in J49 |
| 50 | - Director Salary | 3,60,000.00 | I = balance |
| 51 | - Contribution to PF | 4,06,187.00 | in proportion to row 49 |
| 52 | - Contribution to ESIC | 1,44,426.00 | in proportion to row 49 |
| 53 | Sub total | 46,74,940.00 | subtotal |
| 56 | - Interest On Term Loan | 35,92,196.00 | K = balance |
| 57 | - Interest On CC Account | 1,04,72,456.00 | K = balance |
| 58 | - Interest On Vehicle | 2,78,766.00 | K = balance |
| 59 | - Interest On Income Tax | 99,815.00 | D typed in D59; K = balance |
| 60 | - Interest On Loan | 3,26,959.00 | K = balance |
| 61 | - Interest Others | 2,523.00 | K = balance |
| 62 | - Bank Charges | 23,10,532.00 | K = balance |
| 63 | Sub total | 1,70,83,247.00 | subtotal |
| 66 | - Building | 9,51,292.00 | G = balance |
| 67 | - Computer | 2,513.00 | I = balance |
| 68 | - Electrical Installation | 21,95,120.00 | H = balance |
| 69 | - Laboratory Equipments | 1,05,476.00 | G = balance |
| 70 | - Office Equipments | 76,119.00 | I = balance |
| 71 | - Plant & Machinery | 59,24,490.00 | F = balance |
| 72 | - Vehicle No GJ 17 AH 5007 | 5,71,887.00 | I = balance |
| 73 | - Vechicle No GJ 17 Ak 0094 | 0.00 | I = balance |
| 74 | - Mobile Crane | 3,05,625.00 | G = balance |
| 75 | - Weighing Scale | 49,887.00 | G = balance |
| 76 | Sub total | 1,01,82,409.00 | subtotal |
| 79 | - Auditor's remmuneration | 29,500.00 | I = balance |
| 80 | - Discount | 0.00 | J = balance |
| 81 | - Gift & Donation | 0.00 | D = balance |
| 82 | - Membership fees | 4,000.00 | I = balance |
| 83 | - Misc. exps | 3,136.00 | I = balance |
| 84 | - Insurance | 2,73,173.00 | I typed in I84; G = balance |
| 85 | - Legal & Professional fees | 6,94,725.00 | I = balance |
| 86 | - Postage & Courier | 17,470.00 | I = balance |
| 87 | - Previous Year Preliminary Exps. | 0.00 | D = balance |
| 88 | - Rate & Taxes | 2,46,249.00 | I = balance |
| 89 | - Professional Taxe | 2,500.00 | I = balance |
| 90 | - Rent of Land | 50,000.00 | G = balance |
| 91 | - Repairs to Others | 82,500.00 | I = balance |
| 92 | - Penalty | 500.00 | I = balance |
| 93 | - Printing & Stationery | 700.00 | I = balance |
| 94 | - Telephone exps. | 0.00 | I = balance |
| 95 | - Donation | 21,000.00 | D = balance |
| 96 | - Loss on Sale of Vehicle | 43,613.00 | D = balance |
| 97 | - Amt Written Off | 252.00 | D = balance |
| 98 | - Security Expenses | 6,85,356.00 | G = balance |
| 99 | Sub total | 21,54,674.00 | subtotal |
| 102 | - Royalty Exp. | 0.00 | J typed in J102; F = balance |
| 103 | - Freight outward on sales | 3,27,76,530.00 | J = balance |
| 104 | - Advertisement Exps. | 62,133.00 | J = balance |
| 105 | - Shortage of finished goods | 62,760.00 | D = balance |
| 106 | - Sales Promotion Exps. | 0.00 | J = balance |
| 107 | - Vat (Expenses) | 0.00 | J = balance |
| 108 | - Service tax on freight outward | 37,580.00 | J = balance |
| 109 | Sub total | 3,29,39,003.00 | subtotal |
| 111 | Total Exps. | 2,46,70,82,537.08 | total |
| 115 | TMT Bars | 2,37,30,58,139.00 | E = balance |
| 116 | Trading Sales | 11,72,83,835.00 | D = balance |
| 119 | - Interest received on Fixed Deposits | 3,99,757.00 | K = balance |
| 120 | - ISO Subsidy | 26,59,890.00 | D = balance |
| 121 | - Service Tax (Previous Year) | 0.00 | D = balance |
| 122 | - Sundry bal. Written off | 0.00 | D = balance |
| 124 | Total Income | 2,49,34,01,621.00 | total |
| 126 | Profit Before Tax (B-A) | 2,63,19,083.92 | income - expenses |

Inventory detail rows 35-38 and 41-44 do not carry column D; the allocation is on subtotals 39 and 45, and 46 = 39 + 45.

Power: total units C131, 95% F, 4% G, 1% I (row 132). Then row 135.

### 5.1 Summary cells read by the product calculation

| Item | Cell | Amount ₹ |
|---|---|---:|
| rm_consumed | Control!C154 | 2,07,62,18,532.00 |
| rm_purchase_expenses | Control!C155 | 0.00 |
| sales_realisation | Control!C156 | -2,30,41,99,245.00 |
| power | Control!C160 | 7,18,09,792.25 |
| employees | Control!C161 | 35,38,250.80 |
| direct_expenses | Control!C162 | 18,58,248.00 |
| stores | Control!C163 | 4,17,62,845.00 |
| repairs | Control!C164 | 0.00 |
| royalty | Control!C167 | 0.00 |
| depreciation | Control!C168 | 59,24,490.00 |
| other_production_oh | Control!C169 | 71,17,990.00 |
| mfg_subtotal | Control!C170 | 13,20,11,616.05 |
| admin | Control!C172 | 31,54,027.95 |
| selling | Control!C173 | 3,28,76,243.00 |
| finance | Control!C174 | 1,66,83,490.00 |
| scrap_sales | Control!C181 | 2,46,07,310.01 |
| scrap_closing | Control!C182 | 12,77,316.69 |
| scrap_opening | Control!C183 | -11,70,502.28 |
| scrap_production_value | Control!C184 | 2,47,14,124.42 |
| trading_margin | Control!C195 | 51,19,827.00 |
| not_considered_subtotal | Control!C152 | 1,69,36,252.08 |
| grand_total | Control!C176 | -2,63,19,083.92 |
| pbt_typed_difference | Control!C128 | 1.08 |

## 6. Size-wise product costing — file 03, Costing

| Product | Top row | Bottom row | I22 adjustment in closing stock |
|---|---:|---:|---|
| TMT Bars 6 MM | 7 | 26 | yes |
| TMT Bars 8 MM | 8 | 27 | yes |
| TMT Bars 10 MM | 9 | 28 | yes |
| TMT Bars 12 MM | 10 | 29 | yes |
| TMT Bars 16 MM | 11 | 30 | yes |
| TMT Bars 20 MM | 12 | 31 | yes |
| TMT Bars 25 MM | 13 | 32 | yes |
| TMT Bars 28 MM | 14 | 33 | no |
| TMT Bars 32 MM | 15 | 34 | yes |
| Round Bar | 16 | 35 | no |

### 6.1 Calculation for each size

| Item | Cell | Formula in the workings |
|---|---|---|
| Production | Costing!D7 | `=Qty!E41` |
| Hours | Costing!E7 | `=Qty!K41` |
| Raw material quantity | Costing!F7 | `=$F$19/$D$18*D7` |
| Power units | Costing!I7 | `=$I$19/$E$18*E7` |
| Power | Costing!J7 | `=+$J$19/$I$19*I7` |
| Production overheads | Costing!Q7 | `=($Q$19/(SUM($J$19:$P$19)+$H$19+$G$19))*(SUM(J7:P7)+H7+G7)` |
| Scrap credit | Costing!R7 | `=$R$19/$D$18*D7` |
| Cost of production | Costing!T7 | `=SUM(J7:R7)+H7+G7` |
| Closing stock adjustment | Costing!I22 | `=34700-27536.7952820945` |
| Closing stock value | Costing!I26 | `=((E26+G26)/(D26+F26)*H26)+(I22*H26)` |
| Sold quantity | Costing!J26 | `=D26+F26-H26` |
| Cost of goods sold | Costing!K26 | `=E26+G26-I26` |
| Administrative | Costing!L26 | `=$L$39/$D$38*D26` |
| Selling and distribution | Costing!M26 | `=$M$39/$J$38*J26` |
| Financial | Costing!N26 | `=$N$39/$K$38*K26` |
| Cost of sales | Costing!P26 | `=SUM(K26:N26)` |
| Net sales | Costing!R26 | `=Qty!I41` |
| Margin | Costing!S26 | `=R26-P26` |

Opening finished goods values are typed in G26 to G35. I22 is not added to the closing stock of TMT 28 MM and Round Bar.

### 6.2 Rebuilt result

| Product | Production MT | Cost of production ₹ | Sold MT | Cost of sales ₹ | Net sales ₹ | Margin ₹ |
|---|---:|---:|---:|---:|---:|---:|
| TMT Bars 6 MM | 326.715 | 1,06,48,180.92 | 342.565 | 1,13,62,390.59 | 1,06,69,169.50 | -6,93,221.09 |
| TMT Bars 8 MM | 18,555.865 | 60,12,21,307.81 | 18,713.925 | 61,40,95,382.67 | 63,76,12,510.01 | 2,35,17,127.34 |
| TMT Bars 10 MM | 16,505.465 | 53,21,18,977.76 | 16,848.290 | 55,05,84,880.23 | 55,34,22,392.10 | 28,37,511.87 |
| TMT Bars 12 MM | 12,726.375 | 40,85,21,717.36 | 12,984.022 | 41,97,39,557.54 | 41,72,43,697.72 | -24,95,859.82 |
| TMT Bars 16 MM | 11,164.535 | 35,58,72,260.92 | 11,557.085 | 37,18,36,616.93 | 37,12,84,069.76 | -5,52,547.17 |
| TMT Bars 20 MM | 4,803.800 | 15,22,81,039.90 | 4,897.645 | 15,30,35,369.97 | 15,64,10,228.95 | 33,74,858.98 |
| TMT Bars 25 MM | 2,176.620 | 6,86,94,177.83 | 2,391.980 | 7,24,30,082.70 | 7,80,49,412.09 | 56,19,329.39 |
| TMT Bars 28 MM | 0.000 | 0.00 | 5.248 | 3,45,031.15 | 1,41,315.96 | -2,03,715.20 |
| TMT Bars 32 MM | 531.665 | 1,67,79,359.77 | 602.180 | 1,92,33,045.20 | 2,01,00,466.49 | 8,67,421.30 |
| Round Bar | 1,138.878 | 3,73,79,001.36 | 1,139.790 | 3,82,80,425.89 | 3,46,58,672.41 | -36,21,753.47 |
| TMT Bars total | 66,791.040 | 2,14,61,37,022.27 | 68,342.940 | 2,21,26,62,356.97 | 2,24,49,33,262.57 | 3,22,70,905.60 |
| Round Bar total | 1,138.878 | 3,73,79,001.36 | 1,139.790 | 3,82,80,425.89 | 3,46,58,672.41 | -36,21,753.47 |
| TOTAL | 67,929.918 | 2,18,35,16,023.63 | 69,482.730 | 2,25,09,42,782.86 | 2,27,95,91,934.99 | 2,86,49,152.13 |

## 7. Reconciliation — file 03, Reco

| Item | Rebuilt ₹ | Workings Reco ₹ | Annexure ₹ |
|---|---:|---:|---:|
| Cost profit, TMT Bars | 3,22,70,905.60 | 3,22,70,905.60 | 3,22,70,905.60 |
| Cost profit, Round Bar | -36,21,753.47 | -36,21,753.47 | -36,21,753.47 |
| Cost profit, total | 2,86,49,152.13 | 2,86,49,152.13 | 2,86,49,152.13 |
| Incomes of financial account not included in cost accounts | -1,12,99,469.00 | -1,12,99,469.00 | -1,12,99,469.00 |
| Expenses of financial account not included in cost accounts | -1,27,373.00 | -1,27,373.00 | -1,27,373.00 |
| Stock valuation difference | 90,96,773.79 | 90,96,773.79 | 90,96,773.79 |
| Financial profit | 2,63,19,083.92 | 2,63,19,083.92 | 2,63,19,083.92 |
| Profit before tax as per Control C126 | 2,63,19,083.92 | 2,63,19,083.92 | 2,63,19,083.92 |
| Check (Control profit - rebuilt financial profit) | 0.00 | 0.00 | 0.00 |

Reco cells: D12 TMT margin, D13 Round Bar margin, E13 total cost profit, D18 to D21 incomes, D26 to D31 expenses, D35 and D36 stock values, E37 difference, E40 financial profit, E43 and F43 check.

## 8. Supplied output files used for comparison

- 01 annexure: A4 revenue, B1 quantities and capacity, B2 TMT and B2 Round cost, D1 profit by product, D2 profit reconciliation, D5 related party. Part C does not apply.
- 02 policy: A1 general information, A2 cost auditor, A3 cost accounting policy.
- 03 workings: Proforma-A not applicable; Proforma-B,C for reference.
- 04 CRA-3: year 2017-18, dated 17 October 2018.

## 9. Files produced by the system

| File | What it is |
|---|---|
| `01_inputs_ledgers_summary.csv` | Summary of input ledgers |
| `02_control_allocation_rebuilt.csv` | Rebuilt Control allocation |
| `03_product_costing_rebuilt.csv` | Rebuilt size-wise costing |
| `04_comparison_with_company_costing.csv` | Comparison with company Costing |
| `04b_control_allocation_differences.csv` | Control allocation differences |
| `06_reconciliation.csv` | Reconciliation |
| `07_rule_results.csv` | Rule results |
| `07b_error_cells.csv` | Error cells |
| `07c_year_labels.csv` | Year labels |
| `08_costing_result.json` | Costing result |
| `09_draft_report_gu.md / 09_draft_report_en.md` | Draft report |
| `10_cma_review_list_gu.md / 10_cma_review_list_en.md` | CMA review list |
| `11_input_output_mapping*` | Short mapping |

## 10. Year labels and open checks

| Where | File | Label |
|---|---|---|
| Workings Qty!A2 | 03_costing_workings.xlsx | For the year 2017-18 |
| Workings Control!D1 | 03_costing_workings.xlsx | For the year 2017-18 |
| Workings Reco!C5 | 03_costing_workings.xlsx | Cost and Financial Accounts for the year :- 2017-18 |
| Workings Proforma-A!B8 | 03_costing_workings.xlsx | of the TMT Bars products for the year: 2017-18 |
| Workings Proforma-B,C!C14 | 03_costing_workings.xlsx | Statement Showing Cost of Production and  Cost of Sales for the year :-2017-18 |
| Workings Proforma-B,C!C99 | 03_costing_workings.xlsx | Statement Showing Cost of Sales, Sales Realisation and Margin for the year :- 2015-16 |
| Annexure A4!A3 | 01_cost_audit_annexure.xlsx | For the Year : 1st April, 2017  to  31st March, 2018 |
| Annexure B1!A6 | 01_cost_audit_annexure.xlsx | For the Year : 1st April, 2017  to  31st March, 2018 |
| Annexure B2 TMT!A6 | 01_cost_audit_annexure.xlsx | For the Year : 1st April, 2017  to  31st March, 2018 |
| Annexure B2 Round!A6 | 01_cost_audit_annexure.xlsx | For the Year : 1st April, 2017  to  31st March, 2018 |
| Annexure Part-C NA!A6 | 01_cost_audit_annexure.xlsx | For the Year : 1st April, 2017  to  31st March, 2018 |
| Annexure D1!A5 | 01_cost_audit_annexure.xlsx | For the Year : 1st April, 2017  to  31st March, 2018 |
| Annexure D2!A4 | 01_cost_audit_annexure.xlsx | For the Year : 1st April, 2017  to  31st March, 2018 |
| Annexure C1 (column headings) | 01_cost_audit_annexure.xlsx | 2013-14, 2014-15 |
| Annexure Part C (2) (column headings) | 01_cost_audit_annexure.xlsx | 2013-14, 2014-15 |
| Annexure Part C (2A,B,C) (column headings) | 01_cost_audit_annexure.xlsx | 2013-14, 2014-15 |
| Policy A1!B2 | 02_annexure_a1_a2_a3_policy_converted.xlsx | For the Year 2017-18 |
| Policy A2!B2 | 02_annexure_a1_a2_a3_policy_converted.xlsx | For the Year 2017-18 |
| Policy A3!B2 | 02_annexure_a1_a2_a3_policy_converted.xlsx | For the Year 2017-18 |
| Form CRA-3 report | 04_cost_audit_report_cra3.doc | year 2017-18 |
| Input Sales -GST Register!A6 | 05_input_sales_gst_register.xlsx | 1-Apr-2017 to 31-Mar-2018 |
| Input Sheet1!A9 | 06_input_raw_material_purchase_gst_18.xlsx | 1-Apr-2017 to 31-Mar-2018 |
| Input Sales - GST - 18%!A9 | 07_input_sales_gst_18_ledger.xlsx | 1-Apr-2017 to 31-Mar-2018 |
| Input Sales ( Inter State ) - 18%!A9 | 09_input_sales_inter_state_18.xlsx | 1-Apr-2017 to 31-Mar-2018 |
| Input Purchase Register!A6 | 10_input_purchase_register.xlsx | 1-Apr-2017 to 31-Mar-2018 |
| Input Sales @ 4%!A9 | 11_input_sales_4pct.xlsx | 1-Apr-2017 to 31-Mar-2018 |
| Input RAW MATERAIL (Purchase)!A9 | 12_input_raw_material_purchase_apr_jun.xlsx | 1-Apr-2017 to 30-Jun-2017 |
| Input Stock Summary!A6 | 08_input_stock_summary.xlsx | 1-Apr-2017 to 31-Mar-2018 |

Rules: 56 PASS, 0 FAIL, 17 REVIEW, 5 INFO.

| Rule | Status | Check | Note |
|---|---|---|---|
| R-QTY-07 | REVIEW | Qty C34 'Check to be zero' (71,246 - scrap sales - finished goods sales) is zero | Finished goods sales 69482.73 + scrap sales 1762.935 = 71245.665 MT, against 71,246 MT typed in the check. Annexure B1 N43 shows the same 0.335. |
| R-STK-tmt_8 | REVIEW | TMT Bars 8 MM: Stock Summary quantities agree with Qty sheet | production: stock summary 18536.415 vs Qty 18555.865; sales: stock summary 18694.475 vs Qty 18713.925 |
| R-STK-tmt_12 | REVIEW | TMT Bars 12 MM: Stock Summary quantities agree with Qty sheet | opening: stock summary 927.913 vs Qty 928.39; sales: stock summary 12983.545 vs Qty 12984.022 |
| R-STK-tmt_25 | REVIEW | TMT Bars 25 MM: Stock Summary quantities agree with Qty sheet | opening: stock summary 711.24 vs Qty 711.275; sales: stock summary 2391.945 vs Qty 2391.98 |
| R-STK-tmt_28 | REVIEW | TMT Bars 28 MM: Stock Summary quantities agree with Qty sheet | closing: stock summary -0.002 vs Qty 0.0; sales: stock summary 5.25 vs Qty 5.248 |
| R-STK-FG-PROD | REVIEW | Stock Summary finished goods inward quantity = Qty C25 finished goods production | Stock summary inward 67,910.468 MT; Qty production 67,929.918 MT, which includes 19.45 MT added to TMT 8 MM production (Qty E42 = 18536.415+19.45). |
| R-SAL-04 | REVIEW | Net sales in input ledgers (Sales @ 4% Excise-Sales + GST register local + inter-state) = net sales of finished goods and scrap (Qty J61) |  |
| R-SAL-03-TRADING | REVIEW | Trading sales in input ledgers (net of excise) = Control trading sales C116 less trading excise C29 |  |
| R-SAL-01-QTY | REVIEW | Sales quantity in input ledgers (Sales @ 4% Excise-Sales + Sales GST Register) = finished goods + scrap sales quantity | Ledgers have no product or size column, so size-wise sales cannot be checked from the inputs. |
| R-ALC-07 | REVIEW | Interest on income tax is excluded from costing | Control D59 is typed 0 and K59 = C59, so interest on income tax of Rs. 99,815.00 is charged to financial overheads and reaches product cost. Reco D26 shows 0 for this item. |
| R-PRD-05 | REVIEW | Closing stock adjustment in Costing I22 is explained | I22 = 34,700 - 27,536.7953 = 7,163.2047 per MT, added to closing stock of the TMT sizes except 28 MM and Round Bar (their closing quantity is nil). Purchase Register notes: 'March Month Ingots Avg rate' 34,700 and 'Avg Rate' 27,536.7953. Policy A3 says cost accounts value finished goods at closing RM rate and current year conversion cost. |
| R-PRD-06 | REVIEW | Selling and distribution overhead basis agrees with the cost accounting policy | Policy A3: selling and distribution overheads are charged to products sold on the basis of sales realisation. Costing formula M26 = $M$39/$J$38*J26 uses quantity sold, and Control C173 says '(Qty. Sold)'. Admin (production quantity) and financial overheads (cost of sales) agree with the policy. |
| R-REC-05 | REVIEW | Control C128 (typed 26,319,085 - C126) is zero | Control C126 is 26,319,083.92; the typed figure 26,319,085 differs by 1.08. The reconciliation itself uses C126. |
| R-ANX-B1-EXCISE | REVIEW | B1 production as per excise records agrees with actual production | TMT: excise records 16,429.775 MT vs actual 66,791.040 MT. Round Bar: excise records 1,071.918 MT vs actual 1,138.878 MT. Annexure A4 notes that excise records cover April-June 2017 only, which may explain the gap; the CMA should confirm. |
| R-ANX-B1-AR | REVIEW | B1 quantities as per annual report agree with cost audit report quantities | Annual report vs CAR (FG + scrap), difference: opening 5096 vs 5095.442 (check 0.558); production 69680 vs 69680.263 (check -0.263); sales 71246 vs 71245.665 (check 0.335); closing 3530 vs 3530.04 (check -0.04) |
| R-ANX-PROFORMA | REVIEW | Proforma B/C labelled 'TMT Bars' covers TMT Bars only | Proforma B names the product TMT Bars, but production E26 = Costing D18 = 67,929.918 MT includes Round Bar 1,138.878 MT. Annexure B2 TMT shows 66,791.040 MT. |
| H-YR-01 | REVIEW | Year labels agree across the supplied files | Most sheets and all input files say 2017-18 (1-Apr-2017 to 31-Mar-2018). Different labels: Workings Proforma-B,C!C99: Statement Showing Cost of Sales, Sales Realisation and Margin for the year :- 2015-16; Annexure C1 (column headings): 2013-14, 2014-15; Annexure Part C (2) (column headings): 2013-14, 2014-15; Annexure Part C (2A,B,C) (column headings): 2013-14, 2014-15. No year was chosen by the agent. |

## 11. Missing inputs

- **Trial balance and financial statements / profit and loss account** — The Control P&L column and the financial profit of Rs. 2,63,19,083.92 cannot be checked against the books.
- **Size-wise sales and production records (production register, size-wise sales summary)** — The sales ledgers have no product or size column. Size-wise production, opening and closing quantities are taken from the Qty sheet of the workings and compared with the Stock Summary.
- **Previous year cost records for opening finished goods values at cost** — Opening finished goods values are typed in Costing column G (total Rs. 14,96,44,990.20).
- **Power units record and the basis of MT per hour by size** — Total units 1,03,45,260 and the 95% / 4% / 1% split, and MT per hour by size, are typed in the workings.
- **Depreciation schedule** — Depreciation by asset is typed in Control rows 66-75.
- **Excise records and GST returns** — B1 production as per excise records (TMT 16,429.775 MT, Round Bar 1,071.918 MT) cannot be traced to a source record.
- **Annual report quantities** — B1 quotes annual report quantities (opening 5,096, production 69,680, sales 71,246, closing 3,530 MT). The annual report was not supplied.
- **Decision on the reporting year of each file** — Year labels conflict across the files. No year was chosen by the agent.

The CMA decides each item.
