# Rule catalogue and results (draft) - M V OMNI PROJECTS (INDIA) LIMITED, Ahmedabad

Draft for CMA review. Year not settled (REVIEW M-YR-01). Rules: 70. PASS 44, FAIL 0, REVIEW 16, INFO 10.

| Rule | Scope | Group | Status | Check | Source |
|---|---|---|---|---|---|
| M-SRC-01 | company | Source files | PASS | All source files match SHA256SUMS | data/company_source/SHA256SUMS |
| M-SRC-02 | company | Source files | REVIEW | No Excel error cells (#REF!, #VALUE! ...) in the workbooks | 01, 03, 06, 07, 08, 10 |
| M-FS-01 | company | Financial statements | PASS | Revenue from operations: financial statements = Control column C (output workings) | FS Profit and loss C7; Control C21 |
| M-FS-02 | company | Financial statements | PASS | Other income: financial statements = Control column C (output workings) | FS Profit and loss C8; Control C32 |
| M-FS-03 | company | Financial statements | REVIEW | Construction and project expenses: financial statements = Control column C (output workings) | FS Profit and loss C12; Control C58 |
| M-FS-04 | company | Financial statements | PASS | Changes in inventories of WIP: financial statements = Control column C (output workings) | FS Profit and loss C13; Control C65 |
| M-FS-05 | company | Financial statements | PASS | Employees benefit expenses: financial statements = Control column C (output workings) | FS Profit and loss C14; Control C72 |
| M-FS-06 | company | Financial statements | PASS | Finance costs: financial statements = Control column C (output workings) | FS Profit and loss C15; Control C84 |
| M-FS-07 | company | Financial statements | PASS | Depreciation: financial statements = Control column C (output workings) | FS Profit and loss C16; Control C99 |
| M-FS-08 | company | Financial statements | REVIEW | Other cost: financial statements = Control column C (output workings) | FS Profit and loss C17; Control C172 |
| M-FS-09 | company | Financial statements | PASS | Total expenses: financial statements = Control column C (output workings) | FS Profit and loss C19; Control C174 |
| M-FS-10 | company | Financial statements | PASS | Profit before tax: financial statements = Control column C (output workings) | FS Profit and loss C21; Control C176 |
| M-FS-11 | company | Financial statements | PASS | Material stock closing: notes = Control C56 (sign ignored) | FS NOTES E212; Control C56 |
| M-FS-12 | company | Financial statements | PASS | WIP closing: notes = Control C64 (sign ignored) | FS NOTES E213; Control C64 |
| M-FS-13 | company | Financial statements | PASS | WIP opening: notes = Control C62 | FS NOTES F213; Control C62 |
| M-FS-14 | company | Financial statements | PASS | Paid-up capital: balance sheet = annexure D4 | FS BALANCE SHEET C7; annexure Part D4 D9 |
| M-FS-15 | company | Financial statements | PASS | Reserves and surplus: balance sheet = annexure D4 | FS BALANCE SHEET C8; annexure Part D4 D10 |
| M-SCAN-01 | company | Scanned statements | PASS | Scanned P&L revenue (page 10, rounded) = financial statements workbook | 02 scan page 10; 01 Profit and loss C7 |
| M-SCAN-02 | company | Scanned statements | PASS | Scanned P&L profit before tax (page 10, rounded) = financial statements workbook | 02 scan page 10; 01 Profit and loss C21 |
| M-SCAN-03 | company | Scanned statements | PASS | Scanned balance sheet inventories (page 9) = notes inventories | 02 scan page 9; 01 NOTES E212+E213 |
| M-SCAN-04 | company | Scanned statements | PASS | Scanned note 22 WIP closing (page 25) = WIP workbook total | 02 scan page 25; 03 WIP16-17 D59 |
| M-SCAN-05 | company | Scanned statements | INFO | Scanned PDFs: page counts and text layer | 02, 04, 05 |
| M-WIP-01 | company | WIP | PASS | WIP workbook opening total = sum of projects | 03 WIP16-17 C59 |
| M-WIP-02 | company | WIP | PASS | WIP workbook closing total = sum of projects | 03 WIP16-17 D59 |
| M-WIP-03 | company | WIP | PASS | WIP opening total = Control C62 | 03 C59; 07 Control C62 |
| M-WIP-04 | company | WIP | PASS | WIP closing total = Control C64 (sign ignored) | 03 D59; 07 Control C64 |
| M-WIP-05 | company | WIP | PASS | WIP scan total (A+B+C+D) = CPWD bill amount in WIP workbook F50 | 04 scan page 3; 03 F50 |
| M-WIP-06 | company | WIP | PASS | WIP scan parts A + B + C + D = total | 04 scan page 3 |
| M-WIP-07 | company | WIP | REVIEW | CPWD closing WIP differs from the scanned bill total | 03 D50, F50, G50, F51 |
| M-WIP-08 | company | WIP | REVIEW | Some closing WIP cells are typed as formulas that subtract amounts | 03 D10, D38, D39, D42 |
| M-CTL-01 | company | Control allocation | PASS | Output workings: every Control row C = D to M (check column N is zero, tolerance Rs. 1) | 07 Control Sheet N |
| M-CTL-02 | company | Control allocation | PASS | Output workings: Control subtotals, materials consumed, WIP change, total expenses and profit before tax rebuild | 07 Control Sheet |
| M-CTL-03 | company | Control allocation | REVIEW | Input workings: every Control row C = D to M (check column N is zero, tolerance Rs. 1) | 06 Control Sheet N |
| M-CTL-04 | company | Control allocation | PASS | Input workings: Control subtotals, materials consumed, WIP change, total expenses and profit before tax rebuild | 06 Control Sheet |
| M-CST-01 | company | Costing | PASS | Output workings Costing rebuilt from its Control sheet | 07 Control Sheet; 07 Costing |
| M-CST-02 | company | Costing | PASS | Input workings Costing rebuilt from its Control sheet (its own layout) | 06 Control Sheet; 06 Costing |
| M-CST-03 | company | Annexure | PASS | Annexure Part C2 and D1 = rebuilt activity group costing | 08 Para C2 sheets, Part D1 |
| M-CST-civil | company | Costing | INFO | Margin of Civil Work | 07 Costing row 19; annexure Para C2-Civil |
| M-CST-roads | company | Costing | INFO | Margin of Construction of highways, roads, rails, bridges, etc. | 07 Costing row 20; annexure Para C2-Roads,Rails |
| M-CST-pipelines | company | Costing | INFO | Margin of Laying of pipelines - Gas, Water | 07 Costing row 21; annexure Para C2-Gas,Water Pipelines |
| M-CST-tele | company | Costing | INFO | Margin of Tele-Communication | 07 Costing row 22; annexure Para C2-Tele |
| M-CST-canals | company | Costing | INFO | Margin of Canals | 07 Costing row 23; annexure Para C2-Canals |
| M-REC-01 | company | Reconciliation | PASS | Cost profit + items not relating to costing = profit before tax of financial statements | 07 Costing L24, L27; 01 Profit and loss C21 |
| M-REC-02 | company | Reconciliation | PASS | Reconciliation items listed = Control D231 total | 07 Control D216:D229, D231 |
| M-REC-03 | company | Reconciliation | PASS | Company reconciliation check in the output workings (Costing L31) | 07 Costing L28, L30, L31 |
| M-REC-04 | company | Reconciliation | REVIEW | Company reconciliation check in the input workings (Costing J31) | 06 Costing J28, J30, J31 |
| M-REC-05 | company | Reconciliation | PASS | Annexure D2 check (D35): D2 financial profit - Control C178 | 08 Part D2 D32, D34, D35 |
| M-REC-06 | company | Reconciliation | PASS | Annexure D2 lines add up to D2 financial profit | 08 Part D2 D9:D32 |
| M-REC-07 | company | Reconciliation | PASS | Annexure D1 total margin = D2 cost profit | 08 Part D1 E19; Part D2 D9 |
| M-REC-08 | company | Reconciliation | PASS | Annexure D1 total margin = rebuilt cost profit | 08 Part D1 E19 |
| M-WRK-01 | company | Workings versions | REVIEW | Input workings (06) and output workings (07) differ | 06 and 07, all sheets |
| M-WRK-02 | company | Workings versions | INFO | Annexure external link names the workings file | 08 externalLinks |
| M-WRK-03 | company | Workings versions | REVIEW | Workings workbooks keep old external links, some to another company | 06, 07 externalLinks |
| M-YR-01 | company | Year | REVIEW | Year labels conflict between the financial statements / workings (2016-17) and the annexure / policy / CRA-3 (2017-18) | 07c_year_labels.csv |
| M-YR-02 | company | Year | REVIEW | Annexure Part A4 shows the same revenue in the 2017-18 and 2016-17 columns | 08 Part A 4 G10:H14 |
| M-YR-03 | company | Year | PASS | Annexure Part A4 previous-year column (H) = previous-year annexure page 2016-17 column | 08 Part A 4 H10:H14; 05 page 1 |
| M-YR-04 | company | Year | PASS | Annexure Part A4 current column (G, headed 2017-18) = previous-year annexure page 2016-17 column | 08 Part A 4 G10:G14; 05 page 1 |
| M-YR-05 | company | Year | REVIEW | Service tax turnover is the same in both annexure columns, and the heading says Apr to June 17 for 2017-18 | 08 Part A 4 C26, G26, H26, A28; 05 page 1 |
| M-YR-06 | company | Year | REVIEW | Hidden Stock-in-hand sheet is headed 1-Apr-2014 to 31-Mar-2015 | 06 and 07 Stock-in-hand B3, C38, D38 |
| M-YR-07 | company | Year | REVIEW | Details Req. sheet is headed 1st April 2015 to 31st March 2017 and has 2015-16 and 2016-17 columns | 07 ' Details Req.' A3, C8, D8 |
| M-QTY-civil | company | Project counts | PASS | Number of projects, Civil Work: Details Req. 2016-17 = annexure C1 both columns | 07 ' Details Req.' D9; 08 Part C1 |
| M-QTY-roads | company | Project counts | PASS | Number of projects, Construction of highways, roads, rails, bridges, etc.: Details Req. 2016-17 = annexure C1 both columns | 07 ' Details Req.' D10; 08 Part C1 |
| M-QTY-pipelines | company | Project counts | PASS | Number of projects, Laying of pipelines - Gas, Water: Details Req. 2016-17 = annexure C1 both columns | 07 ' Details Req.' D11; 08 Part C1 |
| M-QTY-tele | company | Project counts | PASS | Number of projects, Tele-Communication: Details Req. 2016-17 = annexure C1 both columns | 07 ' Details Req.' D12; 08 Part C1 |
| M-QTY-canals | company | Project counts | PASS | Number of projects, Canals: Details Req. 2016-17 = annexure C1 both columns | 07 ' Details Req.' D13; 08 Part C1 |
| M-POL-01 | company | Policy | REVIEW | Gas and water pipelines get no allocated administrative or finance overhead, and no direct administrative overhead | 07 Costing D21, E21, H21, I21; policy A3 C29 |
| M-POL-02 | company | Policy | REVIEW | Typed numbers beside the margin rows of the output workings | 07 Costing M21, M22 |
| M-POL-03 | company | Materials | INFO | Material-wise quantities are blank in RM & Utilities | 07 RM & Utilities E10:G14 |
| M-TAX-01 | company | Indirect taxes | INFO | Part D6 indirect tax figures and Details Req. D6 figures | 08 Part D6; 07 ' Details Req.' E31:G45 |
| M-CRA-01 | company | Report | INFO | CRA-3 report names the company and the activities | 09 CRA-3 |
