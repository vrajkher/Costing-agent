# ARVIND LIMITED, Naroda Road, Ahmedabad — Input and Output Mapping

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Year: The annexure sheets, policy A1-A3, CRA-3 and the cost audit report say 2017-18 (01-04-2017 to 31-03-2018). The CETA wise Summary-1718 and Summary 1718 sheets carry the header 'Arvind Ltd. 2016-17', and the finance cost input has a column headed "Upto May'16". See the review list. No year conflict was resolved by the agent.

Industry: textiles. Method: `textile_division_process_costing`.

## 1. Supplied files

Copies are in `companies/arvind_limited/data/company_source/`, with `SHA256SUMS`. All 9 copies match.

| No. | File | Role | What it is |
|---|---|---|---|
| 01 | 01_input_standalone_fs_balance_sheet_sap_tb.xlsx | Input | Arvind Limited standalone financial statements: balance sheet as on 31 March 2018 (Rs crore, division-wise), Review Sheet, INDAS GROUPING, SAP TB. |
| 02 | 02_input_finance_cost_divisionwise_monthly.xlsx | Input | Finance cost, division-wise, monthly sheets April 2017 to March 2018 (Rs lakhs). |
| 03 | 03_input_reconciliation_of_indirect_taxes.xlsx | Input | Reconciliation of indirect taxes, for the company as a whole. |
| 04 | 04_input_denim_intex_ceta_quantities.xlsx | Input | Denim / Intex / Cotspin / Shirting CETA quantities merged with another CETA. |
| 05 | 05_output_annexure_a1_a2_a3_policy.xls | Output | Annexure Part A1 general information, A2 cost auditor details, A3 cost accounting policy, year 2017-18. |
| 05b | 05b_output_annexure_a1_a2_a3_policy_converted.xlsx | Output (converted copy) | The same policy workbook converted to .xlsx with LibreOffice, used for reading. |
| 06 | 06_output_cra3.docx | Output | CRA-3 by Kiran J. Mehta & Co., Textiles and Engineering Products, year 2017-18, dated 6 August 2018. |
| 07 | 07_output_workings_and_annexure.xlsx | Output | Workings and annexure, 24 sheets: B2 (hidden), CETA wise Summary-1718, A4, B1, B2-MIS, C, D1, D2, Sheet1 (hidden), D3, D4, D5, D6, Costing PNL, Summary 1718, seven division MIS sheets, Inter Trans., Captive. |
| 08 | 08_output_cost_audit_report_xbrl.pdf | Output | Cost Audit Report, 314 pages, 01/04/2017 to 31/03/2018, CIN L17119GJ1931PLC000093. |

## 2. How to fill data and get results

1. Put the source files in `companies/arvind_limited/data/company_source/` with the names above. If a file is replaced, update `SHA256SUMS` (`sha256sum * > SHA256SUMS`). The .xls policy is read through its converted .xlsx copy (LibreOffice).
2. If a sheet name or cell moves, change it in `companies/arvind_limited/mapping.json`. It holds file names, sheet names, Part D1 rows 11 to 103 and total row 104, Part D2 cells D9, D10, D39, D48, D49 and D51, and the tolerance of Rs 1.
3. Run:

```bash
cd /workspace/costing-system-general
python3 run.py --company arvind_limited
```

4. Read the results in `outputs/arvind_limited/`: rebuilt costing, comparisons, reconciliation, input checks, rule results and `08_costing_result.json`.
5. The draft report, CMA review list, mapping, flow and workflow image are written next to them, in English and Gujarati, by `/workspace/arvind-work/docs.py` and `docs2.py`.

## 3. Inputs and where they are used

| Input | Used for |
|---|---|
| 01 standalone FS, balance sheet, SAP TB | Balance sheet figures compared with Part D4; balance sheet balances; SAP TB 119000-CURRENT 'Profit & Loss for the Year' compared with Part D2 financial profit. |
| 02 finance cost, division-wise, monthly | Year total AF5 compared with Costing PNL D1230 and the sum of 12 months; AF5 x 10^5 compared with Part D3 C33. |
| 03 reconciliation of indirect taxes | Excise, service tax, VAT/CST, IGST, CGST, SGST and assessable value compared with Part D6 and Part A4. |
| 04 Denim / Intex CETA quantities | CETA quantity totals and produced quantities compared with the input totals and division MIS sheets (Denim BF1/BE1, Intex V1, Cotspin AH1, Shirting CE1). |

## 4. Workings flow inside the output workbook

| Step | Sheet | What it does |
|---|---|---|
| 1 | Ankur, Denim, Shirting, TP, Intex, BW, Cotspin -(MIS) | Division cost statements: materials, conversion, cost of production, cost of sales, net sales, margin (column C, row 91; Bottom Weight also C92). |
| 2 | Inter Trans., Captive | Inter-division transfers and captive consumption. |
| 3 | Summary 1718 | Product-wise summary; division margins in rows 118 to 124, total C125. |
| 4 | CETA wise Summary-1718 | Summary grouped by CETA; audited profit C95, unaudited C96, stock valuation C105 and C107. |
| 5 | B2-MIS, B2 (hidden) | Part B cost statements by product. |
| 6 | A4, B1 | Product details and quantitative information. |
| 7 | D1 | Product and service profitability for audited products, rows 11 to 103, total row 104. |
| 8 | Costing PNL | Costing profit and loss, in lakhs; PBT D7. |
| 9 | D2 | Profit reconciliation from cost profit to financial profit. |
| 10 | D3, D4, D5, D6 | Value addition, financial position, related party transactions, indirect taxes. |
| 11 | C | Part C, service sector; CRA-3 says the company is a manufacturing unit only. |

## 5. Output results

| Result | Rs | Source |
|---|---:|---|
| Audited cost profit | 1,85,12,06,490.14 | Part D2 D9 = Part D1 F104 |
| Unaudited cost profit | 40,14,16,311.80 | Part D2 D10 |
| Cost profit, audited + unaudited | 2,25,26,22,801.94 | D2 D9 + D10 |
| Financial profit rebuilt | 2,91,61,29,348.09 | Part D2 lines, = D48 |
| Part D2 control check | -0.03 | Part D2 D51 |
| Cost audit report PDF financial profit | 2,91,61,29,348.00 | 08 PDF page 303 |
| SAP TB profit for the year, sign reversed | 2,50,04,29,348.12 | 01 SAP TB |

## 6. Files produced by the system

| File | Content |
|---|---|
| 01_source_files.csv | Source files and checksum result. |
| 02_formula_recomputation.csv | Every formula recomputed and compared with the saved value. |
| 02b_formula_recomputation_by_sheet.csv | Formula recomputation by sheet. |
| 03_division_mis_totals.csv | Division MIS totals and Summary 1718 margins. |
| 04_product_profitability_rebuilt.csv | Part D1 rebuilt by following the formulas. |
| 04b_comparison_with_annexure_d1.csv | Rebuilt Part D1 compared with the saved annexure. |
| 04c_comparison_d1_with_b2_mis.csv | Part D1 compared with B2-MIS. |
| 05_reconciliation.csv | Cost profit to financial profit. |
| 06_input_checks.csv | Inputs compared with the annexure. |
| 06b_ceta_quantities_merged.csv | CETA quantities from the input. |
| 07_rule_results.csv | Company rule results. |
| 07b_error_cells.csv | Excel error cells. |
| 07c_year_labels.csv | Year labels found. |
| 08_costing_result.json | Full result. |
| 09_draft_report_en.md / 09_draft_report_gu.md | Draft report. |
| 10_cma_review_list_en.md / 10_cma_review_list_gu.md | CMA review list. |
| 11_input_output_mapping*.md / .txt | Mapping, short and full. |
| arvind_limited_flow_en.md / _gu.md | Flow of work. |
| arvind_limited_costing_workflow.png | Workflow image with explanation. |

## 7. Missing inputs

- Linked workbook Arvind Costing- 2016-17- (23-9-17) Final.xlsx (external link [3] used by A4!I116) and two older linked files (2011-12 raw material and ankur costing summary)
- Standalone statement of profit and loss for 2017-18 (the FS input has the balance sheet, review sheet, INDAS grouping and SAP TB, but no P&L statement)
- Annual report 2017-18
- Excise / GST returns supporting the indirect tax reconciliation
- Unit-wise and product-wise cost statements kept by the company (CRA-3 says they are kept in the company)

67 rules: PASS 50, FAIL 0, REVIEW 13, INFO 4.

- Part D2 columns D and E are both headed "2017-18 (Rs)" (D7 and E7). Column D is the current year used in this draft: audited cost profit D9 1,851,206,490.14, unaudited D10 401,416,311.80, financial profit D48 2,916,129,348.09. These match the cost audit report PDF page 303 for 01/04/2017 to 31/03/2018. Column E is different: audited E9 3,970,698,039.51 (from Part D1 I104), unaudited E10 -1,934,312,122, financial profit E48 3,826,369,017.16. The cost audit report PDF page 303 shows those column E figures under 01/04/2016 to 31/03/2017. The workbook header on E7 still says 2017-18. This year-label conflict is kept for CMA review. Column E was not used as the 2017-18 cost profit.
