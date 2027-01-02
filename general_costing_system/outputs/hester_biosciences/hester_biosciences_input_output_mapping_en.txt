# HESTER BIOSCIENCES LIMITED, Ahmedabad — Input and Output Mapping

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Year and dates: The annexure, policy, CRA-3, workings annexure sheets and the annual report say 2017-18, and the divisional statements cover 01-04-17 to 31-03-18. But the CRA-3 is dated 28th day of July, 2017, and Part A1 board approval, Part A2 signing and Part D6 are dated 28-07-2017, before that year ended on 31 March 2018. The annual report is signed 14 May 2018. PART-B2- Live also shows 2014-15 and 2015-16 on its linked antigen section, and the workbook links to a 2016-17 folder. Previous-year columns labelled 2016-17 are comparative. No date was changed. See REVIEW H-YR-01 and H-YR-02.

Industry: animal vaccines and biologicals. Method: `animal_vaccine_process_costing`.

## 1. Supplied files

Copies are in `companies/hester_biosciences/data/company_source/`, with `SHA256SUMS`. All 9 copies match.

| No. | File | Role | What it is |
|---|---|---|---|
| 01 | 01_input_division_financials_lah.pdf | Input | LAH division financial statements, period 01-04-17 to 31-03-18, 10 pages. Business Division: LAH. |
| 02 | 02_input_division_financials_backyard.pdf | Input | BACKYARD division financial statements, period 01-04-17 to 31-03-18, 10 pages. Business Division: BACKYARD. |
| 03 | 03_input_annual_report_2017_18.pdf | Input | 31st Annual Report 2017-18, 172 pages. Standalone total revenue 1,371,297,931; profit before tax 437,073,045. Signed 14 May 2018. |
| 04 | 04_input_income_reconciliation_17_18.xlsx | Input | Working, Income Reconciliation for 17-18. Control Sheet income 1,369,298,977.38486; annual report income 1,371,297,931. |
| 05 | 05_input_company_financials_all_divisions.pdf | Input | Whole-company financial statements, period 01-04-17 to 31-03-18, 10 pages. No division is named on page 1. Its totals equal Poultry + LAH + Backyard, so it is the company as a whole. |
| 06 | 06_input_division_financials_poultry.pdf | Input | POULTRY division financial statements, period 01-04-17 to 31-03-18, 10 pages. Business Division: POULTRY. |
| 07 | 07_output_annexure_a1_a2_a3_policy.xlsx | Output | Annexure Part A1, A2, A3 cost accounting policy. HESTER BIOSCIENCES LIMITED, For the Year 2017-18. |
| 08 | 08_output_cra3.doc | Output | CRA-3 cost audit report, pharmaceutical products, year 2017-18, Kiran J. Mehta & Co. Dated 28th day of July, 2017. |
| 09 | 09_output_workings_and_annexure.xlsx | Output | Workings and annexure, 28 sheets: Sales, New Master File, Poultry, LAH, Backyard, Total Stock & Sales of Hester, Transfer In-Out & Damages, Stock of FG Product Wise, Not Considered GL, Salary & Wage LAH GL, Salary & Wage Poultry GL 410500, Control Sheet, Cost-Sheet, Working, Part A4, Part B1, Part B2-Antigen, Part B2-Inactivated Vaccine, PART-B2- Live, Part B2-Feed Add., Part C, Part D1 to D6, Utility Working. |

## 2. How to fill data and get results

1. Put the source files in `companies/hester_biosciences/data/company_source/` with the names above. If a file is replaced, update `SHA256SUMS` (`sha256sum *.xlsx *.pdf *.doc > SHA256SUMS`).
2. If a sheet name or cell moves, change it in `companies/hester_biosciences/mapping.json`. It holds file names, sheet names, product sheets, Control columns and rows, Cost-Sheet reconciliation cells, Part D1 and D2 cells and income reconciliation cells.
3. Run:

```bash
cd /workspace/costing-system-general
python3 run.py --company hester_biosciences
```

4. Read the results in `outputs/hester_biosciences/`. The draft report, review list, mapping, flow and workflow image are written there.

## 3. Inputs and where they are used

| Input | Used for |
|---|---|
| 01 LAH, 02 Backyard, 06 Poultry | Division revenue, expenses and profit before tax, compared with the Control Sheet division columns |
| 05 whole company | Checks that the three divisions add to the company |
| 03 annual report | Profit before tax and total revenue, compared with the Control Sheet, Part A4 and the income reconciliation |
| 04 income reconciliation | Control Sheet income against annual report income |
| 09 workings (inside the output workbook) | Control Sheet, Working, Cost-Sheet and division sheets are the source of the product cost statements |

## 4. Sheets in the workings and annexure workbook (09)

| Sheet | Use |
|---|---|
| Sales | Sales register used by the stock and sales workings. |
| New Master File | GL master used to group division trial balances. |
| Poultry / LAH / Backyard | Division trial balance sheets. Each has a control column that matches the New Master File. |
| Total Stock & Sales of Hester | Stock and sales summary of the company. |
| Transfer In-Out & Damages | Transfers and damaged or expired stock. |
| Stock of FG Product Wise | Finished goods stock by product. |
| Not Considered GL | Items kept out of costing (not considered). |
| Salary & Wage LAH GL / Salary & Wage Poultry GL 410500 | Salary and wage detail for LAH and Poultry. |
| Control Sheet | Division allocation of every GL: Poultry, LAH, Backyard, not considered, trading, and product columns. Profit before tax row 398. |
| Cost-Sheet | Cost sheet and reconciliation from costing profit to financial profit (N76). |
| Working | Working for quantities, utilities, damages and product costs. |
| Utility Working | Power, diesel, boiler and water split between finished and semi-finished Inactivated, Live and lact FD. |
| Part A4 | Quantitative and value details of products; total revenue as per financial accounts. |
| Part B1 | Quantitative information, capacity in doses. |
| Part B2-Antigen | Cost statement of Antigen for Inactivated Vaccines. |
| Part B2-Inactivated Vaccine | Cost statement of Inactivated Vaccines. |
| PART-B2- Live | Cost statement of Live Vaccines. 40 formulas point to the 2016-17 linked workbook. |
| Part B2-Feed Add. | Cost statement of Feed Additives (Poultry Nutrition), not covered under cost audit. |
| Part C | Service sector. Nil: the company is a manufacturing unit only. |
| Part D1 | Product and service profitability, audited products. |
| Part D2 | Profit reconciliation between cost and financial accounts. |
| Part D3 | Value addition and distribution of earnings. |
| Part D4 | Financial position and ratio analysis. |
| Part D5 | Related party transactions. |
| Part D6 | Reconciliation of indirect taxes. |

## 5. Outputs and the result

| Product | Audited | Quantity sold | Net sales (Rs) | Cost of sales (Rs) | Margin (Rs) | Margin % of sales |
|---|---|---:|---:|---:|---:|---:|
| Antigen for Inactivated Vaccines | Yes | 200.00 | 17,31,110.00 | 13,80,795.33 | 3,50,314.67 | 20.24 |
| Inactivated Vaccines | Yes | 5,69,293.00 | 75,98,44,246.18 | 48,41,65,278.29 | 27,56,78,967.89 | 36.28 |
| Live Vaccines | Yes | 32,43,450.00 | 36,79,78,665.86 | 28,93,97,081.43 | 7,85,81,584.43 | 21.35 |
| Feed Additives (Poultry Nutrition) | No | 1,000.00 | 21,200.00 | 1,34,103.38 | -1,12,903.38 | -532.56 |

| Item | Rs | Source |
|---|---:|---|
| Cost profit: audited products (Antigen + Inactivated + Live) | 35,46,10,867.00 | Part D2 D9 |
| Unaudited product (Feed Additives) | -1,12,903.38 | Part D2 D10 |
| Cost profit, audited + unaudited | 35,44,97,963.62 | Cost-Sheet M45 |
| Financial profit rebuilt on the Cost-Sheet | 43,70,73,045.10 | Cost-Sheet N76 |
| Financial profit, Part D2 | 43,70,73,045.26 | Part D2 D37 |
| Part D2 control check | -0.15 | Part D2 D38 |
| Control Sheet profit before tax | 43,70,73,045.13 | Control Sheet H398 |
| Control Sheet profit as per P&L | 43,70,73,045.13 | Control Sheet H399 |
| Cost-Sheet control check against Control P&L | 0.03 | Cost-Sheet N77 |
| Annual report profit before tax | 43,70,73,045.00 | 03 annual report |
| Whole-company divisional statement profit before tax | 43,70,72,047.14 | 05 company PDF |

## 6. Files produced by the system

| File | Content |
|---|---|
| 01_source_files.csv | Source files and checksum result. |
| 02_control_sheet_division_allocation.csv | Control Sheet allocation read from the workbook. |
| 02b_control_checks.csv | Control Sheet split and allocation checks. |
| 03_division_financials_from_pdfs.csv | Figures read from the four division/company PDFs. |
| 04_product_cost_statements_rebuilt.csv | Product cost statements rebuilt by following the formulas. |
| 04b_comparison_with_annexure_b2.csv | Rebuilt Part B2 compared with the saved annexure. |
| 04c_comparison_annexure_d1_d2_a4_b1.csv | Part D1, D2, A4 and B1 formulas recomputed. |
| 05_product_margins.csv | Product margins. |
| 06_reconciliation.csv | Cost profit to financial profit. |
| 06b_cost_sheet_reconciliation_items.csv | Cost-Sheet reconciliation items. |
| 07_rule_results.csv | Company rule results. |
| 07b_error_cells.csv | Excel error cells. |
| 07c_year_labels.csv | Year and date labels found. |
| 08_costing_result.json | Full result. |
| 09_draft_report_en.md / 09_draft_report_gu.md | Draft report. |
| 10_cma_review_list_en.md / 10_cma_review_list_gu.md | CMA review list. |
| 11_input_output_mapping*.md / .txt | Mapping, short and full, English and Gujarati. |
| hester_biosciences_flow_en.md / _gu.md | Flow of work. |
| hester_biosciences_costing_workflow.png | Workflow image with explanation. |

## 7. Missing inputs

- Linked workbook Hester Cost Control Sheet 2016-17.xlsx. 40 formula cells on PART-B2- Live point to it.
- Separate trial balance or ledger exports. The division sheets Poultry, LAH and Backyard are inside the workings workbook.
- Excise / GST returns.
- Production and batch records, and lot-wise egg records.

53 rules: PASS 33, FAIL 0, REVIEW 14, INFO 6.
