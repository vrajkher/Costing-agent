# Denis Chem Lab Limited, Chhatral, Kalol — Input and Output Mapping

Draft for CMA review. Confidential company data. Year: **not settled**, because the supplied files carry different year labels.

This document uses only the five supplied files and the existing Denis costing run. Missing inputs are marked **Missing**. No missing figure has been filled in.

The financial statements and trial balance (file 05) were supplied as **input**. The cost audit annexure (01), A1–A3 policy (02), workings (03) and CRA-3 report (04) were supplied as **output**.

**Quantity, rate and allocation bases were not given as separate inputs. The system took them from the workings (03).** The rebuilt calculation therefore reads file 03. File 05 is used to find amounts and to check results; the program does not automatically transfer its figures into file 03.

All source files are in `companies/denis_chem_lab/data/company_source/`. Files 01 to 05 below mean the files in section 1. `03 Control!C8` means cell C8 of the Control sheet in file 03. Rebuilt output files are in `outputs/denis_chem_lab/`. A blank cell and a recorded zero are shown separately. The program treats a blank or non-numeric amount as 0.

## Contents

1. Supplied files
2. How to fill data and get results
3. Financial statements and trial balance — file 05
4. Department allocation — file 03, Control
5. Product costing — file 03, Costing
6. CETA groups and reconciliation
7. Supplied output files used for comparison
8. Files produced by the system
9. Year labels and open checks
10. Missing inputs

## 1. Supplied files

| File | Role | Sheets | What is read | Output |
|---|---|---|---|---|
| `05_financial_statements_trial_balance.xlsx` | Input | `Ind As BL`, `P&L`, `socie`, `Cash Flow`, `Note 1 2 3`, `Note 4`, `Note 5`, `Note 6`, `Note 7`, `Note 8-14`, `Note 15-21`, `Note 22`, `MASTER`, `Note 23-29`, `Note 30`, `Note 31`, `31`, `32 `, `33`, `34 to 43`, `Sheet1`, `020618 Trial Balance` | P&L, cash flow and trial balance are read for checks. Notes 23–29 show the amounts corresponding to Control. | `06_reconciliation.csv`, `07_rule_results.csv` |
| `03_costing_workings.xlsx` | Supplied output; used for calculation | `Annx-I FG OK`, `Control`, `Costing`, `CETA Wise`, `Reco`, `CC Old`, `RM` | Control, Costing and Reco provide calculation inputs. CETA Wise, Costing, Control and Reco also provide comparison values. | Output files 01 to 11 |
| `01_cost_audit_annexure.xlsx` | Supplied output; used for comparison | `A4`, `B1`, `B2(1)`, `B2(2)`, `B2(3)`, `B2(4)`, `C`, `D1`, `D2`, `D3`, `D4`, `D5`, `D6` | A4, B1, B2(1)–B2(4), D1 and D2 are read for checks. C and D3–D6 remain reference sheets. | `06_reconciliation.csv`, `07_rule_results.csv` |
| `02_annexure_a1_a2_a3_policy.xlsx` | Supplied output; reference | `A1 `, `A2`, `A3` | A1 general information, A2 cost auditor, A3 cost accounting policy. The program reads the year labels. | `07c_year_labels.csv` |
| `04_cost_audit_report_cra3.doc` | Supplied output; reference | Word document | Form CRA-3. The program reads the year from the report text. | `07c_year_labels.csv`, `07_rule_results.csv` |

Changing only the financial statements or trial balance changes the comparison checks, not the rebuilt cost profit. To change the rebuilt cost, enter the corresponding figure in file 03 as well.

## 2. How to fill data and get results

1. Keep the five original files unchanged. For additional data, copy all five files and `SHA256SUMS` to a separate folder with the same file names. If a file is changed, R-IN-04 reports FAIL because its checksum no longer matches the original.
2. Read the financial amounts in file 05. Enter the corresponding amounts in `03 Control` column C, as shown in sections 3 and 4. Keep each existing sign.
3. In `03 Control`, put the part excluded from costing in column D and the direct part in column E. In `03 Costing`, keep one product per row and fill only the 218 product rows listed in section 5.
4. Enter amounts in rupees, product quantities in bottles, bottle volume in millilitres, and standard raw-material rates in rupees per litre. Enter 90 for 90%, not 0.90. Do not insert or delete rows. Do not replace a calculated formula with a typed figure.
5. After changing a workbook, recalculate and save it in Excel or LibreOffice. The program reads the saved result of each Excel formula; it does not recalculate Excel formulas itself.
6. Do not fill missing data with zero or with an estimate. Leave year labels as they are until the CMA decides.

Run with the given data from `/workspace/costing-system-general/`:

```bash
python3 run.py --company denis_chem_lab
```

Run a separate copy and write to a separate output folder:

```bash
python3 run.py --company denis_chem_lab --data /path/to/copied_data --out /path/to/new_outputs
```

Some settings are fixed in `companies/denis_chem_lab/mapping.json`: department salary amounts, the 100% transfer of ETP to plant overheads, product groups and rows, plant sections, and the +4 selling adjustment for job work. Changing only the corresponding Excel cells does not change these program settings. The program writes CSV, JSON and Markdown results. It does not rewrite the supplied annexure or CRA-3 report.

## 3. Financial statements and trial balance — file 05

### 3.1 Profit and loss and cash flow

Most P&L cells take their values from the financial notes. When supplying financial data, fill the corresponding notes and keep the same layout, or retain the same P&L cells. Column D is the year ended 31 March 2018; column F is the previous year.

| Item | Year ended 31 March 2018 ₹ | Previous year ₹ | Where it goes |
|---|---|---|---|
| Revenue from Operations | `P&L!D7`: 1,08,23,41,535.17 | `P&L!F7`: 1,18,12,17,098.00 | Includes product sales used in `03 Control!C8` and conversion charges in `03 Control!C12`. See 3.2. |
| Other income | `P&L!D8`: 53,39,479.50 | `P&L!F8`: 64,81,190.00 | Split into Control rows 15–20; duty drawback is added in Control C8. |
| TOTAL INCOME | `P&L!D9`: 1,08,76,81,014.67 | `P&L!F9`: 1,18,76,98,288.00 | Saved in `08_costing_result.json`. |
| Cost of Materials Consumed | `P&L!D11`: 50,47,62,231.93 | `P&L!F11`: 53,77,91,411.00 | Raw material and packing: Control C26 and C28. Stores: Control C30. |
| Changes in inventories of finished goods & work-in- progress | `P&L!D12`: -1,00,54,741.00 | `P&L!F12`: 15,38,178.00 | Control rows 35, 36, 39, 40 and the change in C43. |
| Employee Benefit Expenses | `P&L!D13`: 9,46,97,769.00 | `P&L!F13`: 12,56,27,436.00 | Control rows 46–50; the total is typed inside Control C46. |
| Finance Cost | `P&L!D14`: 4,61,32,940.90 | `P&L!F14`: 5,80,21,210.00 | Control rows 60–63, financial overheads. |
| Excise duty on sales | `P&L!D15`: 1,01,31,952.00 | `P&L!F15`: 4,75,91,866.11 | Deducted inside the Control C8 formula. |
| Depreciation and amortization expenses | `P&L!D16`: 5,92,81,435.23 | `P&L!F16`: 6,77,07,976.00 | Control depreciation rows 72–81. |
| Other Expenses | `P&L!D17`: 36,23,30,900.34 | `P&L!F17`: 32,97,44,512.00 | Individual expenses from Note 23-29 go to Control; see 4.1. |
| TOTAL EXPENSES | `P&L!D18`: 1,06,72,82,488.40 | `P&L!F18`: 1,16,80,22,589.11 | Saved in `08_costing_result.json`. |
| PROFIT BEFORE TAX | `P&L!D19`: 2,03,98,526.52 | `P&L!F19`: 1,96,75,698.89 | `06_reconciliation.csv`; checks R-FIN-02 and R-FIN-03. The amount is also typed inside Control C169. |

P&L `D19` has the formula `=D9-D18+0.25`. Previous-year `P&L!F19` is checked against annexure D2 in R-FIN-04. Cash flow `Cash Flow!B8` = ₹2,03,98,526.52 and `Cash Flow!C8` = ₹1,96,75,698.89 link to P&L D19 and F19. R-FIN-01 checks cash flow B8 against P&L D19.

### 3.2 Amounts copied from financial statements into Control formulas

The financial amounts below correspond to the workings by amount. They are typed numbers or calculated formulas in file 03; file 03 has no Excel link to file 05 for these cells.

| Read from 05 (unprefixed cells are Note 23-29) | Fill in 03 | Result |
|---|---|---|
| `B11`: 1,08,16,86,983.17 — product sales<br>`B26`: 1,203.00 — duty drawback<br>`P&L!D15`: 1,01,31,952.00 — excise duty | `Control!C8` = `=(1081686983.17+1203)-10131952`<br>**₹1,07,15,56,234.17** | `Control!E8` → `Control!E227` → `03_product_costing_rebuilt.csv` `net_sales` for own products |
| `B12`: 6,54,552.00 — conversion charges | `Control!C12`: 6,54,552.00 | `Control!E12` → `Control!E226` → job-work sales, Costing row 300 |
| `B34`: 49,90,94,089.76 — raw and packing materials | `Control!C28`: 31,54,08,188.00 (packing)<br>`Control!C26` = `=499094089.76-C28` = **₹18,36,85,901.76** (raw material) | `03_product_costing_rebuilt.csv`: `rm`, `packing` |
| `P&L!D13`: 9,46,97,769.00 — employee benefits | `Control!C46` = `=94697769-SUM(C47:C50)` = **₹8,02,07,001.00**<br>Welfare, PF, directors and bonus are in C47:C50. | `01_control_primary_allocation_rebuilt.csv` row 46, department salaries |
| `B75`: 7,34,46,938.35 — power and fuel | `Control!C67`: 5,16,16,433.00 (electricity)<br>`Control!C68` = `=73446938.35-C67` = **₹2,18,30,505.35** (fuel) | `01_control_primary_allocation_rebuilt.csv` → `02_control_secondary_allocation_rebuilt.csv` |
| `P&L!D16`: 5,92,81,435.23 — depreciation | `Control!C72:C81` sum ₹5,92,81,435.23 | `01_control_primary_allocation_rebuilt.csv` depreciation rows |
| `B49`: 3,25,59,601.00 — closing financial stock | `Control!C39` + `Control!C40` → `Control!C41` → `Reco!E40`: 3,25,59,601.00 | `06_reconciliation.csv`, stock valuation difference |

### 3.3 Trial balance

Sheet `020618 Trial Balance`. The period in `D9` is 1-Apr-2017 to 31-Mar-2018. Data starts at row 14. Columns: A serial number, B note number, C note head, D account name, E opening balance, F debit, G credit, H closing balance.

The program looks for `Grand Total` in column D. In the supplied file this is row 1902: `F1902` debit = ₹7,53,27,77,228.43 and `G1902` credit = ₹7,53,27,77,228.43. The result goes to `07_rule_results.csv`, R-IN-02: **PASS**.

No account-by-account mapping from the trial balance to Control was supplied. The program does not take individual trial-balance accounts into the costing calculation. The examples below are accounts whose transaction amount equals a Control amount, for manual tracing only.

| 05 trial balance cell | Account | Amount ₹ | 03 Control | Control ₹ |
|---|---|---|---|---|
| `G1560` | CONVERSION CHARGES | 6,54,552.00 | `Control!C12` — Conversion Charges | 6,54,552.00 |
| `G1647` | Interest Income | 40,24,442.48 | `Control!C15` — Interest | 40,24,442.48 |
| `G1650` | Godown Rent- Bombay (Income) | 6,25,285.00 | `Control!C18` — Rent Income | 6,25,285.00 |
| `F1801` | Electricity Charges | 5,16,16,433.00 | `Control!C67` — Electricity Charges | 5,16,16,433.00 |
| `F1764` | Excise Duty - Penalty | 1,000.00 | `Control!C102` — EXCISE DUTY-PENALTY | 1,000.00 |
| `H1765` | Excise Provision - Expences | 14,18,966.00 | `Control!C103` — Excise Provision - Expences | -14,18,966.00 |
| `F1724` | Annual Custody Fees | 1,43,966.00 | `Control!C105` — ANNUAL CUSTODY FEES | 1,43,966.00 |

## 4. Department allocation — file 03, Control

### 4.1 Every income and expense row

Fill `C` with the P&L amount, `D` with the amount not considered for costing, and `E` with the amount given direct treatment. Balance `F = C − D − E`. For most rows, the whole balance goes to the department in G:T whose formula is `=F` or `=C` followed by the same row number. To send such a row to another department, keep that formula in exactly one department cell.

Every row is written to `01_control_primary_allocation_rebuilt.csv`, in the line with the same `row` number. Income is added and expense is subtracted to get each department net amount, compared with Control row 166.

| Column | Department | Final cost after secondary allocation, Control row 219 ₹ |
|---|---|---|
| `G` | Glass Plant / Sterilizers | 4,25,29,908.37 |
| `H` | Plastic Plant / Sterilizers | 10,99,99,880.46 |
| `I` | Aqua Pulse / Sterilizers | 8,33,45,829.18 |
| `J` | Electricity | 0.00 |
| `K` | Borewell | 0.00 |
| `L` | R.O.Plant | 0.00 |
| `M` | D.M.Plant | 0.00 |
| `N` | WFI/Distill Plant | 0.00 |
| `O` | Boiler | 0.00 |
| `P` | ETP | 0.00 |
| `Q` | Plant Overheads | 0.00 |
| `R` | Admin. Overheads | 5,20,63,793.09 |
| `S` | S & D Overheads | 24,56,11,391.07 |
| `T` | Financial Overheads | 4,21,08,498.42 |

In the department columns of Control rows 166 and 219, and in output 02, costs are negative. The table above reverses that sign to show costs as positive amounts.

The financial column below lists cells with the same amount, or the calculation shown in 3.2. It is a manual correspondence, not an Excel link. A dash means no such corresponding cell is shown; use the Control value as given.

| Row | Control column B | C ₹ | D not considered ₹ | E direct ₹ | Corresponding cell in 05 | Allocated to, output 01 |
|---|---|---|---|---|---|---|
| 8 | Transflusion Solution in Bottles (Income) | 1,07,15,56,234.17 | Blank | 1,07,15,56,234.17 | `Note 23-29!B11`, `B26`; `P&L!D15` (see 3.2) | Direct, column E |
| 9 | Traded Goods (Income) | 0.00 | 0.00 | Blank | — | No department allocation |
| 12 | Conversion Charges (Income) | 6,54,552.00 | Blank | 6,54,552.00 | `Note 23-29!B12` | Direct, column E |
| 15 | Interest (Income) | 40,24,442.48 | Blank | Blank | `Note 23-29!B21` | `T15` |
| 16 | Dividend on Investment (Income) | 50,000.00 | 50,000.00 | Blank | `Note 23-29!B22` | Excluded, column D |
| 17 | Miscellaneous Income (Income) | 33,954.00 | Blank | Blank | `Note 23-29!B27` | `R17` |
| 18 | Rent Income (Income) | 6,25,285.00 | 6,25,285.00 | Blank | `Note 23-29!B23` | Excluded, column D |
| 19 | Foreigh Exchange Gain (Income) | 0.00 | 0.00 | Blank | — | No department allocation |
| 20 | Sundry Balances Written Off (Net) (Income) | 6,04,595.02 | 6,04,595.02 | Blank | `Note 23-29!B25` | Excluded, column D |
| 26 | Raw Materials Consumed (Expense) | 18,36,85,901.76 | Blank | 18,36,85,901.76 | `Note 23-29!B34` − `Control!C28` | Direct, column E |
| 28 | Packing Materials (Expense) | 31,54,08,188.00 | Blank | 31,54,08,188.00 | `Note 23-29!B34` (includes packing; separate financial packing total not given) | Direct, column E |
| 30 | Stores Consumption Stores & Spares (Expense) | 56,68,142.17 | Blank | Blank | `Note 23-29!B35` | `Q30` |
| 35 | Finished Goods (Expense) | 2,22,90,847.00 | 2,22,90,847.00 | Blank | `Note 23-29!B43` | Excluded, column D |
| 36 | Work In Progress (Expense) | 2,14,013.00 | 2,14,013.00 | Blank | `Note 23-29!B44` | Excluded, column D |
| 39 | Finished Goods (Expense) | 2,63,52,153.00 | 2,63,52,153.00 | Blank | `Note 23-29!B47` | Excluded, column D |
| 40 | Work In Progress (Expense) | 62,07,448.00 | 62,07,448.00 | Blank | `Note 23-29!B48` | Excluded, column D |
| 46 | Salary, Wages (Expense) | 8,02,07,001.00 | Blank | Blank | `Note 23-29!B60` − `Control!C47:C50` | Salary amounts; rest to Q (4.2) |
| 47 | Welfare Expenses (Expense) | 12,52,373.00 | Blank | 0.00 | `Note 23-29!B59` | Salary proportion (4.2) |
| 48 | P.F. & Other Contribution (Expense) | 53,08,160.00 | Blank | Blank | `Note 23-29!B58` | Salary proportion (4.2) |
| 49 | Directors Remuneration (Expense) | 61,78,852.00 | Blank | Blank | — | `R49` |
| 50 | Bonus & P.L. Encashment (Expense) | 17,51,383.00 | Blank | 0.00 | — | Salary proportion (4.2) |
| 54 | Machinery (Expense) | 74,93,263.70 | Blank | Blank | `Note 23-29!B79` | `Q54` |
| 55 | Building (Expense) | 23,95,361.73 | Blank | Blank | `Note 23-29!B80` | `Q55` |
| 56 | Others (Expense) | 4,10,792.00 | Blank | Blank | `Note 23-29!B81` | `R56` |
| 60 | Interest on Working Capital Loans from banks (Expense) | 1,83,94,992.18 | Blank | Blank | `Note 23-29!B66` | `T60` |
| 61 | Interest on Term Loan (Expense) | 1,71,11,100.00 | Blank | Blank | `Note 23-29!B65` | `T61` |
| 62 | Interest Others (Expense) | 66,00,777.49 | Blank | Blank | `Note 23-29!B67` | `T62` |
| 63 | Other Borrowing Costs (Expense) | 40,26,071.23 | Blank | Blank | `Note 23-29!B68` | `T63` |
| 67 | Electricity Charges (Expense) | 5,16,16,433.00 | Blank | Blank | — | `J67` |
| 68 | Fuel Consumption (Expense) | 2,18,30,505.35 | Blank | Blank | `Note 23-29!B75` − `Control!C67` | J68 entered; rest to O |
| 72 | Free Hold Land (Expense) | 0.00 | Blank | Blank | `P&L!D16` (combined depreciation) | No department allocation |
| 73 | Factory Building (Expense) | 1,08,51,668.46 | Blank | Blank | `P&L!D16` (combined depreciation) | `Q73` |
| 74 | Plant & Machinery (Expense) | 4,43,25,646.31 | Blank | Blank | `P&L!D16` (combined depreciation) | `Q74` |
| 75 | Laboratory Equipments (Expense) | 8,61,119.97 | Blank | Blank | `P&L!D16` (combined depreciation) | `Q75` |
| 76 | Electrical Installations (Expense) | 21,52,521.94 | Blank | Blank | `P&L!D16` (combined depreciation) | `J76` |
| 77 | Furniture & Fixtures (Expense) | 3,47,401.15 | Blank | Blank | `P&L!D16` (combined depreciation) | `R77` |
| 78 | Computers (Expense) | 0.00 | Blank | Blank | `P&L!D16` (combined depreciation) | `R78` |
| 79 | Vehicle (Expense) | 2,81,531.74 | Blank | Blank | `P&L!D16` (combined depreciation) | `R79` |
| 80 | Other Equipments (Expense) | 56,441.66 | Blank | Blank | `P&L!D16` (combined depreciation) | `R80` |
| 81 | Intangible Assets (Expense) | 4,05,103.99 | Blank | Blank | `P&L!D16` (combined depreciation) | `R81` |
| 85 | Conveyance (Expense) | 26,91,802.74 | Blank | Blank | — | `R85` |
| 86 | Travelling Director (Expense) | 30,37,376.98 | Blank | Blank | — | `R86` |
| 87 | Foreign Travelling (Expense) | 5,01,024.77 | Blank | Blank | — | `R87` |
| 88 | Travelling General (Expense) | 1,59,98,862.00 | Blank | Blank | — | `R88` |
| 92 | Packing & Freight (Expense) | 14,99,24,552.59 | Blank | Blank | `Note 23-29!B92` | `S92` |
| 93 | Commission on sales (Expense) | 2,29,56,857.37 | Blank | Blank | `Note 23-29!B93` | `S93` |
| 94 | Advertisement and Sales promotion (Expense) | 55,42,852.00 | Blank | Blank | `Note 23-29!B94` | `S94` |
| 95 | Breakages & Damages (Expense) | 16,79,803.69 | Blank | Blank | `Note 23-29!B95` | `S95` |
| 96 | Travelling Expenses (Expense) | 2,22,29,066.73 | Blank | Blank | `Note 23-29!B87` | `S96` |
| 97 | Rate Difference and Discounts (Expense) | 31,63,020.26 | Blank | Blank | `Note 23-29!B96` | `S97` |
| 98 | Depot Maintenance Expenses (Expense) | 0.00 | Blank | Blank | — | `S98` |
| 102 | EXCISE DUTY-PENALTY (Expense) | 1,000.00 | 1,000.00 | Blank | — | `R102` |
| 103 | Excise Provision - Expences (Expense) | -14,18,966.00 | -14,18,966.00 | Blank | — | `R103` |
| 104 | Short /(Excess) Provision W/ff (Expense) | 790.00 | 790.00 | Blank | — | `S104` |
| 105 | ANNUAL CUSTODY FEES (Expense) | 1,43,966.00 | Blank | Blank | — | `R105` |
| 106 | ANNUAL LISTING FEES (Expense) | 6,62,500.00 | Blank | Blank | — | `R106` |
| 107 | DIRECTOR SITTING FEES (Expense) | 1,04,434.00 | Blank | Blank | `Note 23-29!B85` | `R107` |
| 108 | DRUG LICENSE FEE (Expense) | 1,94,450.00 | Blank | Blank | — | `Q108` |
| 109 | FORM FILING FEE (Expense) | 96,450.00 | Blank | Blank | — | `R109` |
| 110 | INSPECTION FEES (Expense) | 30,559.58 | Blank | Blank | — | `Q110` |
| 111 | MEMBERSHIP FEE (Expense) | 31,225.00 | Blank | Blank | — | `R111` |
| 112 | REGISTRATION FEE (Expense) | 25,772.00 | Blank | Blank | — | `R112` |
| 113 | ROC FORM FILING FEES (Expense) | 2,25,000.00 | Blank | Blank | — | `R113` |
| 114 | TENDER FEES (Expense) | 1,23,489.00 | Blank | Blank | — | `R114` |
| 115 | FACTORY EXPENSES (Expense) | 0.00 | Blank | Blank | — | `Q115` |
| 116 | MISC EXP (Expense) | 3,37,207.84 | Blank | Blank | — | `R116` |
| 117 | OFFICE EXP (Expense) | 2,24,523.00 | Blank | Blank | — | `R117` |
| 118 | SALES TAX EXP (Expense) | 44,47,041.86 | Blank | Blank | — | `S118` |
| 119 | BOILER EXP (Expense) | 53,310.00 | Blank | Blank | — | `O119` |
| 120 | BOOKS & PERIODICALS (Expense) | 2,300.00 | Blank | Blank | — | `R120` |
| 121 | ELECTRICITY CHARGES-OFFICE (Expense) | 36,954.00 | Blank | Blank | — | `R121` |
| 122 | SECURITY SERVICE (Expense) | 4,45,266.84 | Blank | Blank | — | `Q122` |
| 123 | GARDEN EXP (Expense) | 7,580.00 | Blank | Blank | — | `R123` |
| 124 | INCOME-TAX EXPS (Expense) | 2,60,989.00 | Blank | Blank | — | `R124` |
| 125 | KEYMEN POLICY PREMIUM (Expense) | 17,34,000.00 | Blank | Blank | — | `R125` |
| 126 | LEGAL & PROFESSIONAL CHARGES (Expense) | 98,89,666.32 | Blank | Blank | `Note 23-29!B83` | `R126` |
| 127 | POLUTION EXPENSES (Expense) | Blank | Blank | Blank | — | `Q127` |
| 128 | RABBIT FOOD EXP (Expense) | Blank | Blank | Blank | — | `Q128` |
| 129 | F.D.A EXPS (Expense) | 2,71,150.00 | Blank | Blank | — | `Q129` |
| 130 | I/D of excise duty on change in inventory (Expense) | 0.00 | 0.00 | Blank | — | No department allocation |
| 131 | STAFF RECRUITMENT EXP (Expense) | Blank | Blank | Blank | — | `R131` |
| 132 | PROFESSIONAL TAX EXP (Expense) | 2,400.00 | Blank | Blank | — | `R132` |
| 133 | License fees (Expense) | Blank | Blank | Blank | — | `Q133` |
| 134 | Annual Maintenance Charges (Expense) | Blank | Blank | Blank | — | `R134` |
| 135 | Others General exps. (Expense) | 1,10,000.00 | Blank | Blank | — | `R135` |
| 136 | Telephone exps. (Expense) | 2,46,435.00 | Blank | Blank | — | `R136` |
| 137 | Internet exps. (Expense) | 2,11,319.00 | Blank | Blank | — | `R137` |
| 138 | Penalty - GST (Expense) | 8,350.00 | 8,350.00 | Blank | — | Excluded, column D |
| 139 | Computer exps. (Expense) | 2,68,364.75 | Blank | Blank | — | `R139` |
| 140 | KASAR & VATAV (Expense) | -1,71,880.49 | Blank | Blank | — | `S140` |
| 141 | Insurance Premium - Factory Equipment (Expense) | Blank | Blank | Blank | — | `Q141` |
| 142 | Godown Rent (Expense) | 13,44,741.00 | Blank | Blank | — | `Q142` |
| 143 | ROUND OFF (Expense) | -3,115.65 | Blank | Blank | — | `R143` |
| 144 | Rent - Jaipur (Expense) | Blank | Blank | Blank | — | `S144` |
| 148 | Laboratory Chemicals (Expense) | 26,59,680.39 | Blank | Blank | `Note 23-29!B74` | `Q148` |
| 149 | Rent (Expense) | 8,55,326.00 | Blank | Blank | — | `R149` |
| 150 | Rates & Taxes (Expense) | 2,41,610.68 | Blank | Blank | — | `R150` |
| 151 | Insurance - Other than factory (Expense) | 35,330.04 | Blank | Blank | — | `R151` |
| 152 | Loading Unloading Exp. (Expense) | 3,45,13,284.96 | Blank | Blank | `Note 23-29!B84` | `Q152` |
| 153 | Freight Inward (Expense) | 0.00 | Blank | Blank | — | `Q153` |
| 154 | Excise Duty and Service Tax Exp (Expense) | 15,23,626.00 | Blank | Blank | `Note 23-29!B88` | `R154` |
| 155 | Printing & Stationery Exp. (Expense) | 8,84,192.33 | Blank | Blank | — | `R155` |
| 156 | Vehicle Exp (Expense) | 3,96,686.41 | Blank | Blank | — | `R156` |
| 157 | Bad Debts written off (Expense) | 6,71,598.36 | 6,71,598.36 | Blank | `Note 23-29!B89` | Excluded, column D |
| 158 | Provision for doubtfull debts (Expense) | 6,07,736.00 | 6,07,736.00 | Blank | `Note 23-29!B90` | `R158` |
| 159 | Foreign Exchange Gain/Loss (Expense) | 19,59,548.60 | 19,59,548.60 | Blank | `Note 23-29!B91` | Excluded, column D |
| 160 | Donation (Expense) | 10,000.00 | 10,000.00 | Blank | — | `R160` |

Do not fill subtotal rows. Keep negative amounts negative: for example, `Control!C103` is -14,18,966.00.

### 4.2 Salary and fuel

Separate department salary records: **Missing**. The salary bases below were taken from the workings. The program uses the same amounts stored in `mapping.json` under `control.salary_bases`. If salary bases change, update both the workbook and that mapping setting.

| Control cell and department | Given formula | Salary row 46 ₹ | Welfare row 47 ₹ | PF row 48 ₹ | Bonus row 50 ₹ |
|---|---|---|---|---|---|
| `G46` — Glass Plant / Sterilizers | `=1164000*1.05` | 12,22,200.00 | 19,083.75 | 80,886.12 | 26,687.70 |
| `H46` — Plastic Plant / Sterilizers | `=3861492*1.05` | 40,54,566.60 | 63,309.06 | 2,68,334.28 | 88,534.65 |
| `I46` — Aqua Pulse / Sterilizers | `=2556240*1.05` | 26,84,052.00 | 41,909.49 | 1,77,632.59 | 58,608.39 |
| `J46` — Electricity | `=532800*1.05` | 5,59,440.00 | 8,735.24 | 37,024.16 | 12,215.81 |
| `M46` — D.M.Plant | `=787200*1.05` | 8,26,560.00 | 12,906.12 | 54,702.37 | 18,048.59 |
| `O46` — Boiler | `=615600*1.05` | 6,46,380.00 | 10,092.75 | 42,777.92 | 14,114.22 |
| `P46` — ETP | `=504000*1.05` | 5,29,200.00 | 8,263.07 | 35,022.86 | 11,555.50 |
| `Q46` — Plant Overheads | `=+F46-SUM(G46:P46)-S46-R46-T46` | 3,40,29,196.40 | 5,31,340.73 | 22,52,077.96 | 7,43,054.29 |
| `R46` — Admin. Overheads | `=265059*12` | 31,80,708.00 | 49,664.40 | 2,10,501.66 | 69,453.26 |
| `S46` — S & D Overheads | `=32474698` | 3,24,74,698.00 | 5,07,068.39 | 21,49,200.08 | 7,09,110.59 |

Q46, Plant Overheads, receives the salary balance left after the other departments. Departments K, L, N and T have no separate salary base. Rows 47, 48 and 50 = department salary ÷ total salary balance F46 × the balance of that row. These amounts go to `01_control_primary_allocation_rebuilt.csv`.

| Fill in 03 | Given data | Calculation and output |
|---|---|---|
| `Control!J68` | ₹25,38,225.00 | Fuel allocated to Electricity (J) |
| `Control!O68` | ₹1,92,92,280.35 | Calculated: fuel F68 − J68, allocated to Boiler (O) |

### 4.3 Service department allocation

The service departments are allocated in the order below. Each service department also passes on the cost it received from earlier service departments. The bases were not supplied separately; they come from the workings.

| Department | Connected load, Control row 175 | Working days, Control row 176 | Electricity allocated, output 02 row 178 |
|---|---|---|---|
| Glass Plant / Sterilizers | `G175`: 976 | `G176`: 305 | ₹67,56,464.17 |
| Plastic Plant / Sterilizers | `H175`: 2,184 | `H176`: 305 | ₹1,51,18,973.10 |
| Aqua Pulse / Sterilizers | `I175`: 2,730 | `I176`: 305 | ₹1,88,98,716.38 |
| Borewell | `K175`: 382 | `K176`: 305 | ₹26,44,435.77 |
| R.O.Plant | `L175`: 314 | `L176`: 305 | ₹21,73,698.51 |
| D.M.Plant | `M175`: 95 | `M176`: 305 | ₹6,57,647.64 |
| WFI/Distill Plant | `N175`: 415 | `N176`: 305 | ₹28,72,881.79 |
| Boiler | `O175`: 428 | `O176`: 305 | ₹29,62,875.68 |
| ETP | `P175`: 224 | `P176`: 305 | ₹15,50,663.91 |
| Plant Overheads | `Q175`: 475 | `Q176`: 305 | ₹32,88,238.20 |

Electricity ₹5,69,24,595.16 is divided by connected load × working days. `Control!I175` = `=+H175*1.25`. The source label in B175 is “Connected Load (90 % Factor)”; the program uses the values already in row 175 and does not apply another 90%.

| Service department | Cost to divide ₹ | Basis in 03 Control | Result |
|---|---|---|---|
| Borewell (K) | ₹26,44,435.77 | `L182`: 90%<br>`Q182`: 10% | Output 02, row 183:<br>L ₹23,79,992.19<br>Q ₹2,64,443.58 |
| R.O.Plant (L) | ₹45,53,690.71 | `M186`: 80%<br>`O186`: 20% | Output 02, row 187:<br>M ₹36,42,952.57<br>O ₹9,10,738.14 |
| D.M.Plant (M) | ₹52,12,817.28 | `G190`: 30%<br>`H190`: 10%<br>`I190`: 10%<br>`N190`: 50% | Output 02, row 191:<br>G ₹15,63,845.19<br>H ₹5,21,281.73<br>I ₹5,21,281.73<br>N ₹26,06,408.64 |
| Boiler (O) | ₹2,39,32,569.05 | `G194`: 25%<br>`H194`: 25%<br>`I194`: 20%<br>`N194`: 30% | Output 02, row 195:<br>G ₹59,83,142.26<br>H ₹59,83,142.26<br>I ₹47,86,513.81<br>N ₹71,79,770.72 |
| WFI/Distill Plant (N) | ₹1,26,59,061.15 | `G198`: 75,61,762.45 (`=+Costing!M344`)<br>`H198`: 1,26,05,451.40 (`=+Costing!M324`)<br>`I198`: 98,51,903.00 (`=+Costing!M333`) | Output 02, row 199:<br>G ₹31,88,795.12<br>H ₹53,15,718.68<br>I ₹41,54,547.36 |
| ETP (P) | ₹21,34,705.33 | Q: 100% fixed in mapping.json; workbook B202 says 100% to plant overheads | Output 02, row 202:<br>Q ₹21,34,705.33 |
| Plant Overheads (Q) | ₹15,42,97,391.60 | `G205`: 13,48,857.57 (from G166)<br>`H205`: 44,74,744.60 (from H166)<br>`I205`: 29,62,202.47 (from I166) | Output 02, row 206:<br>G ₹2,36,88,804.06<br>H ₹7,85,86,020.09<br>I ₹5,20,22,567.44 |

The WFI basis is read from `Control!G198:I198`. In Excel these cells link to `Costing!M344` (Glass), `Costing!M324` (Plastic) and `Costing!M333` (Aqua Pulse). Factory overheads are divided between the three plants by each plant’s own net amount before service allocations. The final result is in `02_control_secondary_allocation_rebuilt.csv`, row 219.

### 4.4 Summary cells that the product calculation reads directly

These cells are formulas in file 03. Do not type over them. Keep their formulas and save the recalculated workbook, because the program reads their saved values. The sign of overhead pools is reversed by the program to make the cost positive.

| Cell in 03 | Amount used ₹ | Excel formula | Output |
|---|---|---|---|
| `Control!C26` | ₹18,36,85,901.76 | `=499094089.76-C28` | Raw material by product, output 03 `rm` |
| `Control!C28` | ₹31,54,08,188.00 | Entered packing total | Check against packing cost of all products, R-PRD-04 |
| `Control!E227` | ₹1,07,15,56,234.17 | `=+E8` | Own-product net sales, output 03 `net_sales` |
| `Control!E226` | ₹6,54,552.00 | `=+E12` | Job-work net sales, output 03 row 300 |
| `Control!F253` | ₹5,20,63,793.09 | `=R219` | Administrative overhead by sold quantity, output 03 `admin` |
| `Control!F254` | ₹24,56,11,391.07 | `=S219` | Selling overhead by net sales, output 03 `selling` |
| `Control!C255` | ₹4,21,08,498.42 | `=SUM(D255:I255)` | Financial overhead by cost of goods sold, output 03 `finance` |
| `Control!C166` | ₹69,51,959.88 | `=C22-C164` | Control net profit; compared with annexure D2 D37 in R-REC-06. Also feeds `Reco!D33`. |

## 5. Product costing — file 03, Costing

### 5.1 Product rows and groups

The program calculates 218 product rows: 217 own-product rows and one job-work row, 300. The groups are fixed in `mapping.json`. Changing a CETA code in `Costing` column C does not move a product to another group.

| Group | Count | 03 Costing rows to fill | 03 CETA Wise comparison | 01 annexure cost statement | 01 annexure margin |
|---|---|---|---|---|---|
| Formulation - IV Fluids (Own) (3003 1000) | 37 | 27, 39, 56, 63, 68, 71, 86, 110–125, 127, 167–168, 196–197, 204–205, 207, 239–240, 249, 253, 255–256 | `CETA Wise!C14:P14` | `B2(1)` | `D1!C13:E13` |
| Formulation - IV Fluids (Own) (3003 2000) | 163 | 21–26, 28–36, 40–55, 57–62, 64–67, 69–70, 72–75, 79, 81–85, 88–109, 126, 128, 131, 152–166, 169–193, 195, 198–203, 206, 208–214, 231–238, 241–248, 250–252, 254, 257–266 | `CETA Wise!C15:P15` | `B2(2)` | `D1!C14:E14` |
| Formulation - IV Fluids (Own) (3004 9085) | 17 | 37, 87, 130, 136–143, 194, 215–216, 220, 271–272 | `CETA Wise!C16:P16` | `B2(3)` | `D1!C15:E15` |
| Formulation - IV Fluids (Job Work) (3004 9085) | 1 | 300 | `CETA Wise!C17:P17` | `B2(4)` | `D1!C16:E16` |

Plant is determined by row: 21–150 Glass; 151–228 Plastic; 229–282 Aqua Pulse; 283–310 Glass. Job work row 300 is therefore in Glass. Rows between these product rows are headings, subtotals or unused rows; do not add products there unless `mapping.json` is also changed.

### 5.2 Columns to fill for each product

Quantities and rates were taken from file 03 because separate production, sales, stock and rate inputs were not supplied. In the examples below, row 21 is 0.9% SODIUM CHLORIDEM INJ. Each output field is in `03_product_costing_rebuilt.csv`, on the line with the same row.

| 03 Costing column | What to fill | Given example | Output produced |
|---|---|---|---|
| `B` | Product name | `B21`: 0.9% SODIUM CHLORIDEM INJ | `name` |
| `D` | Bottle volume in ml | `D21`: 1,000 | Raw material `rm` |
| `E` | Opening work-in-progress quantity, bottles | `E21`: 0 | `opening_qty` |
| `F` | Opening work-in-progress value, ₹ | `F21`: 0.00 | `opening_value` and average cost |
| `G` | Opening finished-goods quantity, bottles | `G21`: 0 | `opening_qty` |
| `H` | Opening finished-goods value, ₹ | `H21`: 0.00 | `opening_value` and average cost |
| `K` | Production quantity, bottles | `K21`: 252 | `production_qty`, raw material, packing and hours |
| `N` | Keep the formula pointing to the packing-rate table | `N21`: 15.23 | `packing_rate`, `packing` |
| `P` | Output per hour, bottles | `P21`: 1,125 | `hours` and `conversion` |
| `V` | Closing work-in-progress quantity, bottles | `V21`: 0 | `closing_value` and CETA stock change |
| `AB` | Free goods and similar quantity, bottles | `AB21`: 0 | Final finished stock and `cogs` |
| `AD` | Quantity sold, net of returns, bottles | `AD21`: 252 | `sold_qty`, sales, closing stock and administrative overhead |
| `AS` | Standard raw-material rate, ₹ per litre | `AS21`: 29.76 | `rm`, scaled to Control C26 |
| `AX` | Sale price per bottle, ₹ | `AX21`: 40.50 | `net_sales`, scaled to Control E227 for own products |

Row 21 packing rate `N21` = `=+$N$11` and output per hour `P21` = `=$Q$11`. All 218 output-per-hour cells and all 218 packing-rate cells are formulas pointing to the rate table. The packing cost reads the saved value of the referenced rate-table cell. Job-work row 300 has its own treatment, described below.

### 5.3 Packing rates and output per hour

The packing build-up inputs for bottles, hangers and packing weights were not supplied separately. The system uses `03 Costing` rows 4–12.

| Volume ml | Glass packing ₹/bottle | Plastic packing ₹/bottle | Aqua Pulse packing ₹/bottle | Standard output/hour |
|---|---|---|---|---|
| `M4`: 100 | `N4`: 2.16 | `O4`: 0.94 | `P4`: 0.00 | `Q4`: 5,000 |
| `M5`: 200 | `N5`: 5.06 | `O5`: 3.89 | `P5`: 3.15 | `Q5`: 4,000 |
| `M6`: 250 | `N6`: 5.06 | `O6`: 3.89 | `P6`: 3.15 | `Q6`: 4,000 |
| `M7`: 350 | `N7`: 5.06 | `O7`: 3.89 | `P7`: 3.15 | `Q7`: 4,000 |
| `M8`: 450 | `N8`: 6.16 | `O8`: 3.91 | `P8`: 5.53 | `Q8`: 4,000 |
| `M9`: 500 | `N9`: 6.16 | `O9`: 3.91 | `P9`: 5.53 | `Q9`: 4,000 |
| `M10`: 540 | `N10`: 6.16 | `O10`: 3.91 | `P10`: 5.53 | `Q10`: 4,000 |
| `M11`: 1,000 | `N11`: 15.23 | `O11`: 7.17 | `P11`: 0.00 | `Q11`: 1,125 |
| `M12`: 3,000 | `N12`: 0.00 | `O12`: 26.71 | `P12`: 0.00 | `Q12`: 500 |

In Excel, the top packing rates link to details lower down: N4:N12 to `Costing` row 360 (Glass), O4:O12 to row 331 (Plastic), and P4:P12 to row 342 (Aqua Pulse). The packing build-up is in rows 324–360. Examples of values written there are plastic weights in row 326, Aqua Pulse weights in row 335 and stopper rates in row 339, and glass bottle and hanger rates embedded in D347, I347, J347 and K347 (3.24, 6.14, 7.24 and 16.31 rupees). The program does not read rows 324–360 for packing; it reads the saved rates in the top table.

### 5.4 Calculation for each product

| Step | Calculation (columns of the same 03 Costing row) | Output 03 field | Compare with 03 Costing |
|---|---|---|---|
| Raw material | Standard cost = AS × D ÷ 1,000 × K. Actual = standard cost of the row ÷ standard cost of all rows × Control C26. | `rm` | `M` |
| Packing | Packing rate × K. Job-work row 300: no packing cost. | `packing` | `O` |
| Hours | K ÷ P. If P is zero, the program uses zero hours. | `hours` | `Q` |
| Conversion | Hours × plant cost ÷ total hours of that plant. Plant costs come from the rebuilt Control row 219. | `conversion` | `R` |
| Cost of production | Raw material + packing + conversion. | `cost_of_production` | `S` |
| Stock | Available quantity = E + G + K. Available value = F + H + cost of production. Average = available value ÷ available quantity. Closing finished goods = available quantity − V − AB − AD. Closing work in progress and finished goods are valued at this average. | `closing_value` | `W + Y` |
| Cost of goods sold | Available value − closing stock value − value of free goods. | `cogs` | `AE` |
| Net sales | Own products: (AX × AD) ÷ sum of (AX × AD) for all product rows × Control E227. Job work: Control E226. | `net_sales` | `AK` |
| Administrative overhead | Control F253 pool × row sold quantity ÷ total sold quantity. | `admin` | `AF` |
| Financial overhead | Control C255 pool × row cost of goods sold ÷ total cost of goods sold. | `finance` | `AG` |
| Selling overhead | Control F254 pool × row net sales ÷ total net sales. Job-work row 300 adds +4. Row 21 uses (selling pool − job-work selling overhead) × its share of net sales. | `selling` | `AH` |
| Cost of sales | Cost of goods sold + administrative + financial + selling overhead. | `cost_of_sales` | `AI` |
| Margin | Net sales − cost of sales. | `margin` | `AL` |

### 5.5 Example results for two product rows

| Output 03 | `Costing` 21 — 0.9% SODIUM CHLORIDEM INJ | `Costing` 300 — Hermin (job work) |
|---|---|---|
| Production, bottles | 252.00 | 3,82,118.00 |
| Raw material ₹ | 3,754.74 | 0.00 |
| Packing ₹ | 3,837.59 | 0.00 |
| Conversion ₹ | 1,638.02 | 6,98,568.91 |
| Cost of production ₹ | 9,230.36 | 6,98,568.91 |
| Cost of goods sold ₹ | 9,230.36 | 6,98,568.91 |
| Cost of sales ₹ | 11,592.67 | 11,56,851.66 |
| Net sales ₹ | 7,264.26 | 6,54,552.00 |
| Margin ₹ | -4,328.42 | -5,02,299.66 |

Job-work inputs in row 300: production `K300` = 3,82,118, sold `AD300` = 3,82,118, output per hour `P300` = 4,000. `AS300` is Blank, and no raw material is assigned to this row. `N300` refers to a packing rate, but the program assigns no packing cost to row 300. The job-work margin above is the individual Costing-row result; the CETA group result differs because conversion cost is spread differently (section 6).

## 6. CETA groups and reconciliation

### 6.1 CETA groups

Output `04_ceta_group_costing_rebuilt.csv` combines the product rows by the groups in 5.1.

| Figure | Calculation | 03 CETA Wise columns |
|---|---|---|
| Work-in-progress change | Quantity: opening E − closing V. Value: opening F − closing W. | `D`, `E` |
| Finished-goods change | Quantity: opening G − rebuilt closing finished goods. Value: opening H − closing Y. | `G`, `H` |
| Production shown in CETA | Sum of production K + work-in-progress quantity change. | `C` |
| Conversion cost | Cost of all three plants × group hours ÷ hours of all groups. | — |
| Cost of goods sold | Raw material + conversion + work-in-progress value change + packing + finished-goods value change. | `J` |
| Cost of sales | Cost of goods sold + sum of administrative, financial and selling overheads. | `K`:`N` |
| Net sales and margin | Sum of net sales; margin = net sales − cost of sales. | `O`, `P` |

For CETA groups, the program reads the saved closing-stock values directly from `03 Costing!W` and `Costing!Y`. Keep the formulas in those columns and recalculate the workbook after any change.

| Group | CETA production | Sold | Cost of sales ₹ | Net sales ₹ | CETA margin ₹ | Sum of Costing-row margins ₹ |
|---|---|---|---|---|---|---|
| CETA Wise row 14<br>Formulation - IV Fluids (Own) (3003 1000) | 11,17,136 | 11,12,997 | 1,86,96,142.06 | 1,84,40,421.00 | -2,55,721.06 | -3,23,741.86 |
| CETA Wise row 15<br>Formulation - IV Fluids (Own) (3003 2000) | 6,66,44,562 | 6,64,48,380 | 93,00,49,465.11 | 91,85,83,947.12 | -1,14,65,517.99 | -1,30,34,301.44 |
| CETA Wise row 16<br>Formulation - IV Fluids (Own) (3004 9085) | 61,06,827 | 60,59,658 | 13,39,44,438.53 | 13,45,31,866.06 | 5,87,427.53 | 17,21,638.54 |
| CETA Wise row 17<br>Formulation - IV Fluids (Job Work) (3004 9085) | 3,82,118 | 3,82,118 | 16,59,444.90 | 6,54,552.00 | -10,04,892.90 | -5,02,299.66 |
| **Total** | 7,42,50,643 | 7,40,03,153 | 1,08,43,49,490.60 | 1,07,22,10,786.17 | -1,21,38,704.43 | -1,21,38,704.43 |

Actual production entered in `Costing!K` totals 7,41,16,689 bottles (`Costing!K312`). CETA production adds the work-in-progress change and totals 7,42,50,643 bottles. Each CETA group margin differs from the sum of its product rows, but the total margin is the same.

### 6.2 Reconciliation — file 03, Reco

| Cell in 03 | Item | Given ₹ | Source in workbook | Output |
|---|---|---|---|---|
| `Reco!D8` | Cost profit, own products | -1,11,33,811.53 | `='CETA Wise'!P14+'CETA Wise'!P15+'CETA Wise'!P16` | Output 04: sum of three own-product groups |
| `Reco!D9` | Cost profit, job work | -10,04,892.90 | `='CETA Wise'!P17` | Output 04: job-work group |
| `Reco!D13` | Income not in cost accounts: Foreign Exchange Gain/(Loss) | 0.00 | `Control!D19` → `Control!D230` | `06_reconciliation.csv`, incomes |
| `Reco!D14` | Income not in cost accounts: Sundry Balance Written off | 6,04,595.02 | `Control!D20` → `Control!D231` | `06_reconciliation.csv`, incomes |
| `Reco!D15` | Income not in cost accounts: Rent Income | 6,25,285.00 | `Control!D18` → `Control!D229` | `06_reconciliation.csv`, incomes |
| `Reco!D16` | Income not in cost accounts: Dividend on Investment | 50,000.00 | `Control!D16` → `Control!D228` | `06_reconciliation.csv`, incomes |
| `Reco!D19` | Expense not in cost accounts; enter as negative: I/D of excise duty on change in inventory | 0.00 | `Control!D130` → `Control!D232` | `06_reconciliation.csv`, expenses |
| `Reco!D20` | Expense not in cost accounts; enter as negative: Penalty - GST | -8,350.00 | `Control!D138` → `Control!D233` | `06_reconciliation.csv`, expenses |
| `Reco!D21` | Expense not in cost accounts; enter as negative: Bad Debts written off | -6,71,598.36 | `Control!D157` → `Control!D240` | `06_reconciliation.csv`, expenses |
| `Reco!D40` | Opening stock, financial accounts | 2,40,43,038.00 | Entered in this cell | Stock valuation difference |
| `Reco!E40` | Closing stock, financial accounts | 3,25,59,601.00 | `=Control!C41` | Stock valuation difference |
| `Reco!D41` | Opening stock, cost accounts | 2,65,13,503.64 | Entered in this cell | Stock valuation difference |
| `Reco!E41` | Closing stock, cost accounts | 1,69,17,406.37 | `=Costing!AA312` | Stock valuation difference |
| `Reco!D33` | Revised margin as per Control | 69,51,959.88 | `=Control!C166` | Check difference |

Enter excluded expenses with a negative sign, as the program adds D19:D21 to the profit. `Reco!D10` (unaudited products, 0.00) and `Reco!D30` (other adjustments, 0.00) are zero in the supplied file. The rebuilding program does not read these two cells, so any nonzero amount there would not be included automatically.

Stock valuation difference = (Reco E40 − E41) − (Reco D40 − D41).<br>Financial profit = own cost profit + job-work cost profit + incomes + signed expenses + stock valuation difference.<br>Check = financial profit − `Reco!D33`.

| Item | Rebuilt ₹ | 03 workings Reco ₹ | 01 annexure ₹ | 03 cells | 01 cells |
|---|---|---|---|---|---|
| Cost profit, own products | -1,11,33,811.53 | -1,11,33,811.53 | 89,71,967.90 | `Reco!D8` | `D2!D9:D11` |
| Cost profit, job work | -10,04,892.90 | -10,04,892.90 | 9,11,915.62 | `Reco!D9` | `D2!D12` |
| **Total cost profit** | -1,21,38,704.43 | -1,21,38,704.43 | 98,83,883.53 | D8 + D9 | `D1!E18` |
| Add: incomes not in cost accounts | 12,79,880.02 | 12,79,880.02 | 37,09,391.00 | `Reco!D13:D16` | `D2!D17:D20` |
| Less: expenses not in cost accounts (shown negative) | -6,79,948.36 | -6,79,948.36 | -9,32,902.58 | `Reco!D19:D21` | `D2!D23:D25` |
| Stock valuation difference | 1,81,12,660.26 | 1,81,12,660.26 | 72,15,327.01 | `Reco!D23` | `D2!D27` |
| **Financial profit** | 65,73,887.50 | 65,73,887.50 | 1,98,75,698.96 | `Reco!D32` | `D2!D36` |
| Revised margin as per Control | 69,51,959.88 | 69,51,959.88 | 1,98,75,698.55 | `Reco!D33` | `D2!D37` |
| **Check: financial profit − revised margin** | -3,78,072.38 | -3,78,072.38 | 0.41 | `Reco!D34` | `D2!D38` |

The rebuilt result matches the workings Reco. Neither reconciliation equals the profit before tax in file 05: `P&L!D19` = ₹2,03,98,526.52 for the year ended 31 March 2018, and `P&L!F19` = ₹1,96,75,698.89 for the previous year. The annexure financial profit differs from that previous-year profit by ₹2,00,000.07.

Stock observation, without choosing a year: `03 Reco!D40` opening financial stock ₹2,40,43,038.00 equals `05 Note 23-29!C45`, the previous-year opening stock. `05 Note 23-29!B45`, opening stock for the year ended 31 March 2018, is ₹2,25,04,860.00. `03 Reco!E40` closing stock ₹3,25,59,601.00 equals `05 Note 23-29!B49`. These values have been left as given.

`03 Control!C169` = ₹1,34,46,566.64, formula `=20398526.5216415-C166`. This is the difference between the typed 2018 profit before tax and Control net profit. No explanation was supplied. The reconciliation check -₹3,78,072.38 remains unresolved.

Note on output `06_reconciliation.csv`: its `Cost profit, own products` line repeats the annexure total ₹98,83,883.53 in the annexure column. For annexure own-product profit, use `01 D2!D9:D11`, as shown above.

## 7. Supplied output files used for comparison

The system does not generate or overwrite the supplied cost audit annexure. The annexure keeps cached values from external workbooks. In the formulas below, [1] is `Denis Costing 16-17 KJM.xlsx`, [2] is `Denis Costing 15-16 KJM.xlsx`, and [3] is `Excise Return Summary 1617.xlsx`. **None of these three linked workbooks was supplied.** Therefore the annexure cannot be traced cell by cell to the supplied workings, even where the quantities agree.

### 7.1 Annexure quantities and margins — file 01

| Group | B1 production | B1 sold | D1 sales ₹ | D1 cost of sales ₹ | D1 margin ₹ | Rebuilt CETA margin ₹ |
|---|---|---|---|---|---|---|
| Formulation - IV Fluids (Own) (3003 1000) | `C22`: 11,17,136<br>`='[1]CETA Wise'!$C$14` | `C49`: 11,12,997 | `C13`: 1,94,58,447.60 | `D13`: 1,93,80,980.76 | `E13`: 77,466.84 | -2,55,721.06 |
| Formulation - IV Fluids (Own) (3003 2000) | `D22`: 6,66,44,562<br>`='[1]CETA Wise'!$C$15` | `D49`: 6,64,48,380 | `C14`: 96,92,95,527.70 | `D14`: 96,05,19,274.76 | `E14`: 87,76,252.94 | -1,14,65,517.99 |
| Formulation - IV Fluids (Own) (3004 9085) | `E22`: 61,06,827<br>`='[1]CETA Wise'!$C$16` | `E49`: 60,59,658 | `C15`: 14,19,58,866.70 | `D15`: 14,18,40,618.58 | `E15`: 1,18,248.13 | 5,87,427.53 |
| Formulation - IV Fluids (Job Work) (3004 9085) | `F22`: 3,82,118<br>`='[1]CETA Wise'!$C$17` | `F49`: 3,82,118 | `C16`: 30,81,367.00 | `D16`: 21,69,451.38 | `E16`: 9,11,915.62 | -10,04,892.90 |
| **Total** | — | — | `C18`: 1,13,37,94,209.00 | `D18`: 1,12,39,10,325.47 | `E18`: 98,83,883.53 | -1,21,38,704.43 |

All four production quantities in `B1!C22:F22` and sold quantities in `B1!C49:F49` agree with the rebuilt CETA groups. The rupee margins do not agree. The previous-year columns `D1!F13:H18` repeat the figures in `D1!C13:E18` (R-ANN-05).

### 7.2 Where each annexure statement gets its figures

| Annexure cells in 01 | Given content or formula | System output or check |
|---|---|---|
| A4 `G13:G16`, `G18` | Net revenue by group from [1] CETA Wise O14:O17. Total G18 = ₹1,13,37,94,209.00 | R-ANN-06: A4 G18 = D1 C18, PASS. |
| A4 `G20`, `G22` | Other income ₹63,12,213.00 from [1] Control C21. Total revenue ₹1,14,01,06,422.00 | `08_costing_result.json` |
| B1 `C15`, `C19` | Installed capacity = 7,60,00,000 bottles. | R-QTY-03 |
| B1 `C22:F22` | Production from [1] CETA Wise C14:C17. | R-QTY-01; `04_ceta_group_costing_rebuilt.csv` `production_qty` |
| B1 `D47` | Export sales = 44,84,369 bottles. Formula `=[3]Sheet1!$G$155+[3]Sheet1!$G$149`. Excise return summary: **Missing** | R-IN-05; D-MISS-02 |
| B1 `C49:F49` | Domestic and export sales added together. | R-QTY-02; `04_ceta_group_costing_rebuilt.csv` `sold_qty` |
| B2(1)–B2(4) `E12`, `G12`, `J12` | Production and finished-stock adjustment from B1; quantity sold is calculated. | `04_ceta_group_costing_rebuilt.csv` for corresponding rebuilt quantities |
| B2(1)–B2(4) `G17` | Materials consumed: B2(1) ₹40,59,248.01; B2(2) ₹16,74,20,312.86; B2(3) ₹4,57,07,307.13; B2(4) ₹0.00 | `08_costing_result.json` |
| B2(1)–B2(4) `G19:G45` | Utilities, employees, stores, repairs, depreciation, overheads, packing, stock changes and interest, mostly from [1] CETA Wise. See the detail below. | The system does not rebuild this annexure breakdown. |
| B2(1)–B2(4) `G46:G48` | Cost of sales, net sales, and margin = G47 − G46. | R-ANN-02; `D1!C13:E16` |
| D1 `C13:E16` | D1 C = B2 G47; D1 D = B2 G46; D1 E = C − D. D1 rows 13, 14, 15 and 16 use B2(1), B2(2), B2(3) and B2(4). | R-ANN-01, R-ANN-03 |
| D2 `D9:D12` | Group margins from D1 E13:E16. | `06_reconciliation.csv` |
| D2 `D17:D20`, `D23:D25` | Foreign Exchange Gain/(Loss) `D17`: 16,04,781.00; Sundry Balance Written off `D18`: 12,80,667.00; Rent Income `D19`: 7,73,943.00; Dividend on Investment `D20`: 50,000.00; I/D of excise duty on change in inventory `D23`: -2,71,676.00; Penalty - TDS `D24`: -85,600.00; Bad Debts written off `D25`: -5,75,626.58. From [1] Reco. | `06_reconciliation.csv` |
| D2 `D27`, `D29:D32` | Stock valuation difference D27 = sum of D29:D32 = ₹72,15,327.01. `D29`: 47,44,861.37; `D30`: 24,70,465.64; `D31`: 0.00; `D32`: 0.00 | `06_reconciliation.csv` |
| D2 `D36:D38` | D36 financial profit; D37 from [1] Control C166; D38 = D36 − D37. | R-REC-05, R-REC-06, R-ANN-04, R-FIN-03, R-FIN-04 |
| C | No details: the company is a manufacturing unit only. | Reference only; not rebuilt. |
| D3 | Value addition and distribution of earnings. D3 C11 net sales = ₹1,13,37,94,209.00 | Reference only; not rebuilt. |
| D4 | Financial position and ratios. D4 D9 paid-up capital = ₹11,74,17,960.00 | Not rebuilt. D-YR-02 notes that paid-up capital agrees with the previous-year financial statements. |
| D5 | Related party transactions. Columns B–K, from row 10: name, PAN, product, nature, unit, quantity, transfer price, amount, normal price and method. | Reference only; not rebuilt. |
| D6 | Reconciliation of indirect taxes. D6 C14 supplies A4 G28 = ₹2,24,60,07,977.00 | Reference only; not rebuilt. |

Detail of the annexure cost statement, shown for B2(1). The other three B2 sheets follow the same statement layout.

| 01 B2(1) cell | Item | Amount ₹ | Source or formula |
|---|---|---|---|
| `G17` | Materials Consumed (specify details as per Part B-2A) | 40,59,248.01 | `='[1]CETA Wise'!$D$4` |
| `G18` | Process Materials/Chemicals | 0.00 | Entered value |
| `G19` | Utilities (specify details as per Part B-2B ) | 10,25,978.50 | `='[1]CETA Wise'!$E$4+'[1]CETA Wise'!$F$4+'[1]CETA Wise'!$G$4+'[1]CETA Wise'!$H$4` |
| `G20` | Direct Employees Cost | 1,21,399.08 | `='[1]CETA Wise'!$I$4` |
| `G21` | Direct Expenses | 0.00 | Entered value |
| `G22` | Consumable Stores and Spares | 74,426.83 | `='[1]CETA Wise'!$J$4` |
| `G23` | Repairs and Maintenance | 1,05,107.57 | `='[1]CETA Wise'!$K$4` |
| `G24` | Quality Control Expenses | 0.00 | Entered value |
| `G25` | Research and Development Expenses | 0.00 | Entered value |
| `G26` | Technical know-how Fee / Royalty | 0.00 | Entered value |
| `G27` | Depreciation/Amortization | 9,09,285.31 | `='[1]CETA Wise'!$M$4` |
| `G28` | Other Production Overheads | 13,62,702.21 | `='[1]CETA Wise'!$L$4` |
| `G29` | Industry Specific Operating Expenses (specify details as per Part B-2C) | 0.00 | Entered value |
| `G30` | Total (1 to 13) | 76,58,147.52 | `=SUM(G17:G29)` |
| `G31` | (Increase)/Decrease in Work-in-Progress | 3,04,427.61 | `='[1]CETA Wise'!$E$14` |
| `G32` | Less: Credits for Recoveries, if any | 0.00 | Entered value |
| `G33` | Primary Packing Cost | 58,30,224.05 | `='[1]CETA Wise'!$F$14` |
| `G34` | Cost of Production/Operations (14 + 15 to 17) | 1,37,92,799.18 | `=SUM(G30:G33)` |
| `G35` | Cost of Finished Goods Purchased | 0.00 | Entered value |
| `G36` | Total Cost of Production and Purchases (18 + 19) | 1,37,92,799.18 | `=G34+G35` |
| `G37` | (Increase)/Decrease in Stock of Finished Goods | -35,777.50 | `='[1]CETA Wise'!$H$14` |
| `G38` | Less: Self/Captive Consumption | 0.00 | `=+[2]Costing!AB278` |
| `G39` | Other Adjustments (if any) | 0.00 | Entered value |
| `G40` | Cost of Production/Operation of Product Sold (20 + 21 to 23) | 1,37,57,021.68 | `=SUM(G36:G39)` |
| `G41` | Administrative Overheads | 5,42,913.56 | `='[1]CETA Wise'!$K$14` |
| `G42` | Secondary Packing Cost | 0.00 | Entered value |
| `G43` | Selling and Distribution Overheads | 41,18,423.90 | `='[1]CETA Wise'!$M$14` |
| `G44` | Cost of Sales before Interest (24 to 27) | 1,84,18,359.14 | `=SUM(G40:G43)` |
| `G45` | Interest and Financing Charges | 9,62,621.62 | `='[1]CETA Wise'!$L$14` |
| `G46` | Cost of Sales (28 + 29) | 1,93,80,980.76 | `=SUM(G44:G45)` |
| `G47` | Net Sales Realisation (Net of Taxes and Duties) | 1,94,58,447.60 | `='[1]CETA Wise'!$O$14` |
| `G48` | Margin [Profit/Loss) as per Cost Accounts] (31 - 30) | 77,466.84 | `=G47-G46` |

Annexure B2(1) also contains material details in rows 63–72: B material name, F quantity, G rate, H amount. For example, F63 = 15,000.87, G63 = 56.84, H63 = ₹8,52,649.38 for DEXTROSE ANYHYD. These are existing annexure figures. No separate raw-material input was supplied, and the system does not use this detail to calculate product cost.

### 7.3 Other reference sheets and documents

| File and cells | Given content | Output |
|---|---|---|
| 03 `Annx-I FG OK!D17:G17` | Opening stock 14,36,770, production 7,41,16,689, sales 7,40,03,153, closing stock 15,50,306. D17 and E17 feed Costing comparison cells I313 and K313. | Reference quantities and year labels in `07c_year_labels.csv`. The program uses Costing rows for quantities. |
| 03 `RM!F15:H24`, `F42:H51`, `F68:H77` | Quantity, rate and amount for each listed material: **Missing**. Material names are in column B. CETA-wise totals are in I26, I53 and I79. H26, H53 and H79 show the sum of blank amount cells as zero; this is not a supplied consumption figure. | D-MISS-03. The current product calculation distributes Control C26 by standard rates and does not read these RM cells. |
| 03 `CC Old` | Old cost-centre sheet with error cells. | Not used to calculate cost. Errors are recorded in `07b_error_cells.csv`. |
| 03 `Control!AB:AE` | Side block with broken references. | Not rebuilt. R-CTL-06. |
| 02 `A1 ` | General company information. B2 = For the Year 2016-17. C29 and C33 contain the reporting start and end dates. The sheet name has a trailing space. | `07c_year_labels.csv` |
| 02 `A2` | Cost auditor details. | Reference only. |
| 02 `A3` | Cost accounting policy. C19 separates raw material and packing cost from conversion cost. C42 says finished goods in cost accounts are valued at yearly average cost. | Reference only; changing policy text does not change the calculation. |
| 04 `04_cost_audit_report_cra3.doc` | The report says the company does not have a system of internal audit of cost records, and contains “IND AS NOTES PENDING”. | Year label only. The system creates a separate draft in `09_draft_report_gu.md` and `09_draft_report_en.md`. |

## 8. Files produced by the system

Location: `/workspace/costing-system-general/outputs/denis_chem_lab/`.

| Output file | Built from | Current result |
|---|---|---|
| `01_control_primary_allocation_rebuilt.csv` | 03 Control C, D, E and allocation columns; salary settings | First allocation to 14 departments |
| `02_control_secondary_allocation_rebuilt.csv` | Output 01 and Control service-allocation bases | Plant costs: Glass ₹4,25,29,908.37; Plastic ₹10,99,99,880.46; Aqua Pulse ₹8,33,45,829.18 |
| `03_product_costing_rebuilt.csv` | 03 Costing product rows, rate table and Control pools | 218 product rows |
| `04_ceta_group_costing_rebuilt.csv` | Product results and Costing W and Y | Four CETA groups and total; cost profit -₹1,21,38,704.43 |
| `05_comparison_with_company_costing.csv` | Output 03 and 03 Costing | 2,616 values compared; none differs by more than ₹1 |
| `05b_comparison_with_ceta_wise.csv` | Output 04 and 03 CETA Wise | 56 values compared; 0 mismatches |
| `05c_control_allocation_differences.csv` | Output 01 and 02 and 03 Control | No differences |
| `06_reconciliation.csv` | Output 04, 03 Reco, 01 annexure and 05 financials | Financial profit ₹65,73,887.50; check -₹3,78,072.38 |
| `07_rule_results.csv` | All rebuilt results and checking files | 62 rules: 28 PASS, 14 FAIL, 10 REVIEW, 10 INFO |
| `07b_error_cells.csv` | 03 Control, Costing and CC Old | 40 error cells, including 19 #REF! |
| `07c_year_labels.csv` | Year labels in all five files | Conflicting years; no year chosen |
| `08_costing_result.json` | Combined results | Combined result and source checksums |
| `09_draft_report_gu.md / 09_draft_report_en.md` | Combined results | Draft report for CMA review |
| `10_cma_review_list_gu.md / 10_cma_review_list_en.md` | Rule results and missing inputs | List for the CMA to check |
| `11_input_output_mapping_gu.md / _en.md / 11_input_output_mapping.csv` | System mapping | Short summary of the input-to-output mapping |

## 9. Year labels and open checks

### 9.1 Year labels

| Place | Label given |
|---|---|
| 01 `A4!A4` | For the Year : 1st April, 2017 to 31st March, 2018 |
| 01 `D1!C10` / `D1!F10` | 2017-18 / 2016-17 |
| 02 `A1!B2` | For the Year 2016-17 |
| 02 A1 `C29` / `C33` | 01-04-2016 – 31-03-2017 |
| 03 `Control!F1` | Year 2017-18 |
| 03 `Costing!I1` | Year 2016-17 |
| 03 `Reco!A3` | For the Year : 1st April, 2016 to 31st March, 2017 |
| 03 `Annx-I FG OK!A3` / `G3` | AY 2017-18 / FY 2016-17 |
| 04 CRA-3 | 2017-18 |
| 05 `Ind As BL!B2` | BALANCE SHEET AS AT 31ST MARCH, 2018 |
| 05 `020618 Trial Balance!D9` | 1-Apr-2017 to 31-Mar-2018 |

No year has been chosen. The CMA must decide the reporting year of each file (D-YR-01, D-YR-02).

### 9.2 FAIL and REVIEW findings

| Rule | Status | Check | Expected | Actual | Source |
|---|---|---|---|---|---|
| `R-REC-04` | FAIL | Workings Reco: financial profit (D32) = revised margin as per Control (D33); check D34 should be zero | 0.00 | -3,78,072.38 | Reco!D32:D34 |
| `R-REC-06` | FAIL | Annexure D2 revised margin = current Control revised margin (C166) | 69,51,959.88 | 1,98,75,698.55 | Annexure D2 D37; Control!C166 |
| `R-ANN-01-own_30031000` | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure D1 margin = workings CETA Wise margin | -2,55,721.06 | 77,466.84 | Annexure D1; CETA Wise column P |
| `R-ANN-02-own_30031000` | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure B2 cost of sales = workings CETA Wise cost of sales | 1,86,96,142.06 | 1,93,80,980.76 | Annexure B2 G46; CETA Wise column N |
| `R-ANN-01-own_30032000` | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure D1 margin = workings CETA Wise margin | -1,14,65,517.99 | 87,76,252.94 | Annexure D1; CETA Wise column P |
| `R-ANN-02-own_30032000` | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure B2 cost of sales = workings CETA Wise cost of sales | 93,00,49,465.11 | 96,05,19,274.76 | Annexure B2 G46; CETA Wise column N |
| `R-ANN-01-own_30049085` | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure D1 margin = workings CETA Wise margin | 5,87,427.53 | 1,18,248.13 | Annexure D1; CETA Wise column P |
| `R-ANN-02-own_30049085` | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | 13,39,44,438.53 | 14,18,40,618.58 | Annexure B2 G46; CETA Wise column N |
| `R-ANN-01-job_30049085` | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure D1 margin = workings CETA Wise margin | -10,04,892.90 | 9,11,915.62 | Annexure D1; CETA Wise column P |
| `R-ANN-02-job_30049085` | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | 16,59,444.90 | 21,69,451.38 | Annexure B2 G46; CETA Wise column N |
| `R-ANN-03` | FAIL | Annexure D1 total margin = rebuilt total margin from the workings | -1,21,38,704.43 | 98,83,883.53 | Annexure D1 E18 |
| `R-ANN-04` | FAIL | Annexure D2 financial profit = workings Reco financial profit | 65,73,887.50 | 1,98,75,698.96 | Annexure D2 D36; Reco D32 |
| `R-FIN-02` | FAIL | Workings Reco financial profit = P&L profit before tax, year ended 31 March 2018 | 2,03,98,526.52 | 65,73,887.50 | Reco D32; P&L D19 |
| `R-FIN-03` | FAIL | Annexure D2 financial profit = P&L profit before tax, year ended 31 March 2018 | 2,03,98,526.52 | 1,98,75,698.96 | Annexure D2 D36; P&L D19 |
| `R-IN-05` | REVIEW | The annexure links to external workbooks that were not supplied | — | — | 01_cost_audit_annexure.xlsx external links |
| `R-CTL-05` | REVIEW | Error cells in the workings (#REF!, #DIV/0!, #VALUE!) | 0.00 | 40.00 | Workings Control, Costing, CC Old |
| `R-CTL-06` | REVIEW | The side block AB:AE of the Control sheet shows #REF! on the total rows | 0.00 | 16.00 | Control AB8:AE8, AB22:AE22, AB164:AE164, AB166:AE166 |
| `R-PRD-08` | REVIEW | Selling overhead of all product rows = selling pool (F254) | 24,56,11,391.07 | 24,56,11,394.06 | Control!F254; Costing AH300 adds +4 |
| `R-REC-05` | REVIEW | Annexure D2: financial profit = revised margin; check should be zero | 0.00 | 0.41 | Annexure D2 D36:D38 |
| `R-ANN-05` | REVIEW | Annexure D1: the 2017-18 and 2016-17 columns hold different figures | different | same figures | Annexure D1 columns C:E and F:H |
| `R-FIN-04` | REVIEW | Annexure D2 financial profit = previous-year P&L profit before tax | 1,96,75,698.89 | 1,98,75,698.96 | Annexure D2 D36; P&L F19 |
| `R-FIN-05` | REVIEW | Control C169 shows the difference between profit before tax and Control net profit C166 | 0.00 | 1,34,46,566.64 | Control!C169 |
| `D-YR-01` | REVIEW | Year labels of the supplied files agree with each other | one year | conflicting labels | Annexure, A1-A3, workings, CRA-3, financial statements |
| `D-YR-02` | REVIEW | Annexure figures belong to the year in its header (1 April 2017 to 31 March 2018) | — | — | Annexure external links; D3, D4; financial notes |

The 40 error cells counted above are in the workings. File 05 also contains #REF! cells: P&L 7, sheet 31 29, and sheet 32 2. None of the errors was overwritten.

## 10. Missing inputs

| Status | Input | Related place | Effect on the result |
|---|---|---|---|
| **Missing** | The workings workbook that the annexure links to ('Denis Costing 16-17 KJM.xlsx', folder 'Denis Cost Audit 1617') | Missing workbook. Annexure links [1], for example `B1!C22` and `D2!D37`. | The annexure figures are cached values of links to that workbook. The supplied workings give different CETA Wise values, so the annexure cannot be rebuilt from the supplied workings. |
| **Missing** | Excise return summary 2016-17 ('Excise Return Summary 1617.xlsx'), linked from annexure B1 export sales | Missing workbook. `01 B1!D47`. | Needed to trace export quantity 4,484,369 bottles. |
| **Missing** | Raw material consumption by material with quantity and rate, as used in annexure B2 (materials consumed) | 03 `RM!F15:H24`, `F42:H51`, `F68:H77`. | Workings RM sheet lists material names but no quantities or amounts. Only CETA-wise totals are available. |
| **Missing** | Department-wise salary bases (the amounts typed in Control row 46) as a separate company input | Currently taken from 03 `Control!G46:S46` and stored in `mapping.json`. | Salary allocation bases exist only inside the Control sheet formulas. |
| **Missing** | Packing material cost build-up inputs (bottle and hanger rates, packing weights) as separate company inputs | Currently taken from 03 `Costing!M4:Q12`; build-up details in rows 324–360. | Packing rates per bottle by volume are taken from the Costing rate table (rows 4-12), which is calculated inside the workings. |
| **Missing** | Standard raw material rates per litre by product, as a separate company input | Currently taken from 03 `Costing` column AS. | Standard rates are typed in Costing column AS and scaled to actual RM consumption. |
| **Missing** | Explanation of the difference of Rs. 13,446,566.64 between Control net profit (C166) and profit before tax in the financial statements | 03 `Control!C169`. | Control C169 itself shows this difference. The workings Reco does not explain it. |
| **Missing** | Decision on the reporting year of each file | Year cells in section 9.1. | Year labels conflict across the files. No year was chosen by the agent. |
| **Missing** | Annexure link [2]: `Denis Costing 15-16 KJM.xlsx` | 01 `B1!C38`, `B1!E38`; `B2(1)!G38`, `B2(2)!G38` | Linked workbook not supplied. |
| **Missing** | Separate production, sales, stock and sale-price inputs | 03 `Costing` E, F, G, H, K, P, V, AB, AD, AX | Taken from the workings. Sales ledgers were not supplied (R-IN-03). |
| **Missing** | Separate service-department allocation bases | 03 `Control` 175, 176, 182, 186, 190, 194, 198 | Taken from the workings. |
| **Missing** | Account-by-account mapping from trial balance to Control | 05 `020618 Trial Balance` → 03 `Control` | Only the grand total and the period are checked automatically from the trial balance. |
| **Missing** | Original values behind broken references | 03 `Control!AB:AE` and other error cells | Errors remain as recorded. |

Final step: the CMA checks every FAIL and REVIEW item, obtains the missing data, and decides the year and the treatment. All results remain a draft. Nothing is signed, filed or sent.
