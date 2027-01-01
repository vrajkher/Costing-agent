# M V OMNI PROJECTS (INDIA) LIMITED, Ahmedabad — Input and Output Mapping

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Industry: construction / infrastructure (roads and other infrastructure projects, and construction activities). Method: `construction_project_activity_costing`.

Year: **not settled**. The financial statements, WIP files, previous-year annexure page and both workings say 2016-17. The cost audit annexure, policy and CRA-3 report say 2017-18. No year was chosen (REVIEW M-YR-01).

Only the supplied files are used. No figure was invented. Scanned figures were read visually from rendered pages.

## Contents

1. Supplied files
2. How to fill data and get results
3. Input files and where they are checked
4. Control sheet allocation
5. Activity group costing
6. Reconciliation
7. Supplied output files used for comparison
8. Difference between the two workings workbooks
9. Files produced by the system
10. Year labels and open checks
11. Missing inputs

## 1. Supplied files

Copies are in `companies/mv_omni_projects/data/company_source/`, with `SHA256SUMS`.

| No. | File | Label given | What it is |
|---|---|---|---|
| 01 | `01_input_financial_statements_fy2016_17.xlsx` | input | Financial statements workbook, F.Y. 2016-17. Sheets include Ratios, BALANCE SHEET, Profit and loss, Cashflow, NOTES, fixed assets, grouping. |
| 02 | `02_input_audited_financial_statements_scan_fy2016_17.pdf` | input | Scanned audited financial statements, J. T. Shah & Co., year ended 31 March 2017. 34 pages, no text layer. |
| 03 | `03_input_wip_projectwise_16_17.xlsx` | input | Project-wise opening and closing WIP, sheet WIP16-17. |
| 04 | `04_input_wip_scan_31_03_2017_iiidem_dwarka.pdf` | input | Scanned WIP as on 31.03.2017, work no. 1, IIIDEM Campus, Sector 13, Dwarka, New Delhi. 3 pages, no text layer. |
| 05 | `05_input_previous_year_annexure_part_a4_2016_17.pdf` | input | Previous year cost audit annexure Part A4, 1 April 2016 to 31 March 2017. 1 page, text layer present. PDF title: M V OMNI CAR 1617 Part - A4 to D6.xlsx. |
| 06 | `06_input_costing_workings.xlsx` | input | Costing workings: Control Sheet, Stock-in-hand (hidden), Costing, RM & Utilities, Details Req. |
| 07 | `07_output_costing_workings.xlsx` | output | Costing workings with the same sheet names as 06, but a revised allocation. |
| 08 | `08_output_cost_audit_annexure.xlsx` | output | Cost audit annexure Part A4, C1, C2 (Civil, Roads/Rails, Gas/Water Pipelines, Tele, Canals) and D1 to D6. |
| 09 | `09_output_cost_audit_report_cra3.doc` | output | Cost audit report Form CRA-3, Kiran J. Mehta & Co., dated 1 September 2018, year 2017-18. |
| 10 | `10_output_annexure_a1_a2_a3_policy.xlsx` | output | Annexure Part A1, A2, A3, cost accounting policy, year 2017-18. |

## 2. How to fill data and get results

1. Put the source files in `companies/mv_omni_projects/data/company_source/` with the names above, and update `SHA256SUMS` only when a file is replaced on purpose.
2. The cell addresses the system reads are in `companies/mv_omni_projects/mapping.json`. If a sheet or cell moves, change the mapping, not the figures.
3. Run:

```bash
cd /workspace/costing-system-general
python3 run.py --company mv_omni_projects
```

4. Read the results in `outputs/mv_omni_projects/`. Start with `09_draft_report_gu.md` or `09_draft_report_en.md`, then `10_cma_review_list_en.md`.
5. The CMA checks every REVIEW item, decides the year and which workings workbook is final, and adds any missing input. Then run again.

The project-wise cost ledgers were not supplied. The activity group amounts are taken from the Control sheet of the workings, and the inputs are used to check them.

## 3. Input files and where they are checked

### 3.1 Financial statements workbook (01)

| Input cell | Figure | Amount ₹ | Compared with | Rule |
|---|---|---:|---|---|
| Profit and loss C7 | Revenue from operations | 4,00,28,29,467.64 | Control C21 | M-FS-01 PASS |
| Profit and loss C8 | Other income | 3,45,56,854.35 | Control C32 3,45,56,854.48 | M-FS-02 PASS (difference 0.13, within Rs. 1) |
| Profit and loss C12 | Construction and project expenses | 3,39,03,43,996.21 | Control C58 3,39,03,43,994.96 | M-FS-03 REVIEW (difference -1.25) |
| Profit and loss C13 | Changes in inventories of WIP | | Control C65 | M-FS-04 PASS |
| Profit and loss C14 | Employees benefit expenses | | Control C72 | M-FS-05 PASS |
| Profit and loss C15 | Finance costs | | Control finance | M-FS-06 PASS |
| Profit and loss C16 | Depreciation | | Control depreciation | M-FS-07 PASS |
| Profit and loss C17 | Other cost | 14,17,50,363.69 | Control C172 14,17,50,364.89 | M-FS-08 REVIEW (difference 1.20) |
| Profit and loss C19 | Total expenses | | Control C174 | M-FS-09 PASS |
| Profit and loss C21 | Profit before tax | 26,20,19,645.17 | Control C176 and the reconciliation | M-FS-10 PASS |
| NOTES F212 / E212 | Material stock opening / closing | opening 17,91,82,787 | Control C45 / C56 | M-FS-11 PASS |
| NOTES F213 / E213 | WIP opening / closing | 71,90,85,509 / 77,57,15,056.91 | Control C62 / C64 | M-FS-12, M-FS-13 PASS |
| BALANCE SHEET C7, C8 | Paid-up capital, reserves and surplus | | Annexure D4 | M-FS-14, M-FS-15 PASS |

The workbook has 64 Excel error cells (#N/A and #REF!), mostly in text areas and grouping sheets (REVIEW M-SRC-02). They are listed in `07b_error_cells.csv`.

### 3.2 Scanned audited financial statements (02)

34 pages, no text layer. All pages were rendered and looked at. Pages 9 (balance sheet), 10 (profit and loss), 25 (notes) and 26 (gratuity) were read at higher resolution. The other pages were seen on contact sheets; their note lines were **not transcribed one by one**.

| Scan | Figure read | Amount ₹ | Compared with | Rule |
|---|---|---:|---|---|
| Page 10 | Revenue from operations | 4,00,28,29,468 | Workbook C7 | M-SCAN-01 PASS |
| Page 10 | Profit before tax | 26,20,19,645 | Workbook C21 | M-SCAN-02 PASS |
| Page 9 | Inventories | 98,39,45,695 | Notes inventories | M-SCAN-03 PASS |
| Page 25 | Note 22 WIP closing | 77,57,15,057 | WIP workbook total | M-SCAN-04 PASS |

The scan is rounded to the rupee. No page of this scan was unreadable, but not every line was copied.

### 3.3 Project-wise WIP (03)

| Cell | Figure | Amount ₹ | Check |
|---|---|---:|---|
| C59 | Opening WIP total | 71,90,85,509 | Equals sum of projects and Control C62 (M-WIP-01, M-WIP-03 PASS) |
| D59 | Closing WIP total | 77,57,15,056.91 | Equals sum of projects and Control C64 (M-WIP-02, M-WIP-04 PASS) |
| D50 | CPWD closing WIP | 7,05,00,660.90 | See scan below |
| F50 | CPWD bill amount | 7,42,11,222.00 | Equals the scanned bill total (M-WIP-05 PASS) |
| G50 | Difference | 37,10,561.10 | Equals Mahipalpur F51 = F50 x 5% (REVIEW M-WIP-07) |
| D10, D38, D39, D42 | Closing WIP typed as formulas that subtract amounts | | Reason not stated (REVIEW M-WIP-08) |

### 3.4 Scanned WIP (04)

All 3 pages were read visually.

- Page 1: WIP AS ON 31.03.2017, work no. 1, Sector 13, Dwarka, New Delhi, C/o IIIDEM Campus, Election Commission of India, CPWD. Civil works items 1 to 24.
- Page 2: items 25 to 56, civil and sanitary items.
- Page 3: items 57 to 63, then totals.

| Part | Amount ₹ |
|---|---:|
| Total Civil Works Amount (A) | 2,19,27,080 |
| Total Electro-Mechanical Works Amount (B): substation 1,56,11,452; fire-fighting 7,40,610; electrical 49,38,082 | 2,12,90,144 |
| Escalation bill (C) | 1,33,36,480 |
| Service tax (D) | 1,76,57,518 |
| Total (A+B+C+D) | 7,42,11,222 |

A + B + C + D = 7,42,11,222 (M-WIP-06 PASS). The WIP workbook CPWD closing is 7,05,00,660.90, lower by 37,10,561.10 (REVIEW M-WIP-07).

### 3.5 Previous year annexure Part A4 (05)

One page only. The text layer was read in full.

| Service | 2016-17 ₹ | 2015-16 ₹ |
|---|---:|---:|
| Civil Work | 1,82,17,20,105 | 2,16,13,00,998 |
| Construction of roads, rails | 27,48,45,038 | 16,85,43,341 |
| Laying of pipelines - Gas, Water | 1,69,01,87,451 | 1,31,31,90,674 |
| Tele-Communication | 11,56,68,340 | 8,49,61,727 |
| Canals | 10,04,08,534 | 10,89,77,689 |
| Total net revenue from operations | 4,00,28,29,468 | 3,83,69,74,429 |
| Other incomes | 3,45,56,854 | 2,69,66,100 |
| Total revenue as per financial accounts | 4,03,73,86,322 | 3,86,39,40,529 |
| Turnover as per service tax records | 59,59,97,548 | 10,26,78,780 |

Tele-Communication 2016-17 is 11,56,68,340 on this page, and 11,56,68,339.50 in Control I21. The page is rounded.

### 3.6 Input workings (06)

Sheets: Control Sheet, Stock-in-hand (hidden), Costing, RM & Utilities, Details Req. Used to rebuild the input layout for comparison. See section 8.

## 4. Control sheet allocation

The Control sheet puts each profit and loss amount in column C and splits it across columns:

| Column | Meaning |
|---|---|
| C | Total as per financial |
| D | Not relating to costing |
| E | Civil Work |
| F | Construction of highways, roads, rails, bridges, etc. |
| G | Laying of pipelines - Gas |
| H | Laying of pipelines - Water |
| I | Tele-Communication |
| J | Canals |
| K | Administrative overheads |
| L | Selling overheads |
| M | Finance overheads |
| N | Check to be zero (C - sum of D to M) |

Main rows: revenue lines 12-20, revenue total 21, other income 24-32, project expenses 36-43, material opening 45, purchases 47-54, material closing 56, material consumed 57, direct total 58, WIP opening 62, WIP closing 64, WIP change 65, employees 69-72, finance 76-84, depreciation 87-99, other cost total 172, total expenses 174, profit before tax 176. Summary rows 183-195 feed the Costing sheet.

Output workings layout, overhead pools used by the Costing sheet:

| Pool | Cell | Amount ₹ |
|---|---|---:|
| Administrative overheads, direct (rows 197-205) | K205 | 3,40,90,088 |
| Administrative overheads, allocated | K177 = K176 + K205 | 9,16,18,596.60 |
| Selling overheads, direct (VAT) | row 213 | 4,67,36,920 |
| Finance overheads, direct (other borrowing cost) | K208 | 2,93,48,757 |
| Finance overheads, allocated | M177 = M176 + K208 | 12,21,56,082.28 |

Administrative and finance overheads are allocated on cost of operations, excluding pipelines. Selling overheads are allocated on sales. Pipelines receive no administrative or finance overhead (REVIEW M-POL-01).

Result: `02_control_allocation_output_workings.csv`, checks in `02b_control_checks.csv`.

## 5. Activity group costing

Output workings Costing sheet, rows 19-23, one row per activity group:

| Column | Content |
|---|---|
| C | Cost of operations |
| D | Administrative overheads, direct |
| E | Administrative overheads, allocated |
| F | Selling overheads, direct |
| G | Selling overheads, allocated |
| H | Finance overheads, direct |
| I | Finance overheads, allocated |
| J | Cost of sales = C + D + E + F + G + H + I |
| K | Net sales |
| L | Margin = K - J |

Input workings Costing sheet has a shorter layout: D administrative, E selling direct, F selling allocated, G finance, H cost of sales, I sales, J margin.

| Activity group | Output layout margin ₹ | Input layout margin ₹ |
|---|---:|---:|
| Civil Work | 23,71,74,322.65 | 35,10,96,059.52 |
| Construction of highways, roads, rails, bridges, etc. | 4,77,65,233.48 | 6,89,75,821.36 |
| Laying of pipelines - Gas, Water | 5,29,91,486.40 | -5,08,65,776.50 |
| Tele-Communication | -4,24,80,253.91 | -3,13,08,018.81 |
| Canals | -1,64,91,918.16 | -95,87,571.35 |
| Total | 27,89,58,870.46 | 32,83,10,514.23 |

Where the costing goes in the annexure (08):

| Annexure part | Filled from |
|---|---|
| Part A4 rows 10-14, revenue by service | Control E21:J21 (gas G21 + water H21) |
| Part C1, number of projects | Details Req. D9:D13: Civil 33, roads 16, pipelines 11, telecom 17, canals 3 |
| Part C2 of each service | Costing rows 7-12 (cost build-up) and rows 19-23 (overheads and margin) |
| Part D1 rows 13-17 | Margin of each service |
| Part D2 | Cost profit, items not relating to costing, financial profit |
| Part D3 to D6 | Value addition, ratios, related parties, indirect taxes, as given in the annexure and Details Req. |

Results: `03_activity_group_costing_rebuilt.csv`, `03b_activity_group_costing_input_workings_layout.csv`, comparisons `04_comparison_with_output_workings.csv`, `04b_comparison_with_input_workings.csv`, `04c_comparison_with_annexure.csv`.

## 6. Reconciliation

| Item | Amount ₹ | Source |
|---|---:|---|
| Cost profit | 27,89,58,870.46 | Output Costing L24 |
| Items not relating to costing | -1,69,39,226.00 | Output Control D216:D229, total D231 |
| Financial profit rebuilt | 26,20,19,644.46 | Cost profit + items |
| Profit before tax, financial statements | 26,20,19,645.17 | 01 Profit and loss C21 |
| Check | -0.72 | Same as company check L31 |

Items not relating to costing include dividend income 1,800, sundry balance written off 88,47,011, claim received 10,55,435, profit on sale of assets 9,026, donation -11,37,800, penalty -97,977, forward cover premium -2,32,96,721, loss on forward contract -23,20,000.

Result: `06_reconciliation.csv`.

## 7. Supplied output files used for comparison

| File | Used for |
|---|---|
| 07 output workings | Layout of the draft. Costing: 115 values compared, 0 mismatches. |
| 06 input workings | Comparison layout. Costing: 55 values compared, 0 mismatches. |
| 08 annexure | Part C2 and D1: 90 values compared, 0 mismatches. Year headings and repeated columns kept as review. |
| 09 CRA-3 | Company name, activities, year 2017-18, auditor and date (INFO M-CRA-01). |
| 10 policy | Costing method and allocation bases (REVIEW M-POL-01). |

## 8. Difference between the two workings workbooks

369 cells differ: Control Sheet 250, Costing 119. Stock-in-hand, RM & Utilities and Details Req. do not differ. Full list: `05_workings_input_vs_output_differences.csv`.

Main changes seen in the output workings compared with the input workings:

- PF and other funds, row 70: blank by activity group in the input; in the output it is split by salary ratio (`=$C$70/$C$69*E69`). Civil employees cost becomes 2,50,85,538.93 instead of 2,31,52,900.60.
- Other borrowing cost, row 82: in the input it is charged to the activity groups (E, F, I, J) and the check N82 is 2. In the output the full amount 2,93,48,759 is in finance column M, and N82 is 0.
- Vehicle depreciation row 93, vehicle repairs row 115, electricity row 128, admin vehicle fuel row 129, legal and professional fees row 132, rent row 140 and rates and taxes row 141: in the input these are spread over activity groups; in the output they are moved to administrative column K.
- Output Control adds K177 and M177, the allocated administrative and finance pools, and adds admin direct rows. The lower block (rows 197 onwards) is shifted, so selling direct, not-relating items and reconciliation items sit on different rows.
- Costing sheet: the output adds separate columns for direct and allocated administrative and finance overheads, so the margin moves from column J to column L. The reconciliation check moves from J31 (2.06) to L31 (-0.72).
- Output Costing M21 = 2.5 and M22 = -1 are typed with no label (REVIEW M-POL-02).

Neither workbook is marked final in the files. The annexure links to an external file named `Cost Audit Working 2016-17.xlsx`, and annexure C2 Civil employees 2,50,85,538.93 equals the output workings, not the input. The draft therefore follows the output layout, and the CMA decides which is final (REVIEW M-WRK-01).

## 9. Files produced by the system

In `outputs/mv_omni_projects/`:

| File | Content |
|---|---|
| 01_source_files.csv | Source files and SHA256 check |
| 02_control_allocation_output_workings.csv, 02b_control_checks.csv | Control allocation and row checks |
| 03_activity_group_costing_rebuilt.csv | Activity group costing, output layout |
| 03b_activity_group_costing_input_workings_layout.csv | Same, input layout |
| 04_comparison_with_output_workings.csv, 04b_comparison_with_input_workings.csv, 04c_comparison_with_annexure.csv | Comparisons |
| 05_workings_input_vs_output_differences.csv | 369 cell differences |
| 05b_wip_projectwise.csv | Project-wise WIP |
| 06_reconciliation.csv | Reconciliation |
| 07_rule_results.csv, 07b_error_cells.csv, 07c_year_labels.csv | Rules, error cells, year labels |
| 08_costing_result.json | Summary |
| 09_draft_report_gu.md, 09_draft_report_en.md | Draft report |
| 10_cma_review_list_gu.md, 10_cma_review_list_en.md | CMA review list |
| 11_input_output_mapping files, flow files, workflow image | Mapping, flow and workflow |

## 10. Year labels and open checks

See `07c_year_labels.csv` and the review list. Year conflicts are kept as review items and were not reconciled.

## 11. Missing inputs

- Project-wise cost records (project ledgers).
- Material-wise quantity and rate (RM & Utilities quantities are blank).
- Service tax returns and VAT returns.
- Decision on the reporting year and on which workings workbook is final.
- Previous year cost statements for the 2015-16 column.
