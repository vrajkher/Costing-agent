# M V OMNI PROJECTS (INDIA) LIMITED, Ahmedabad — Flow from input to final output

Draft for CMA review. The year is not settled because the supplied files have different year labels. No year was chosen. Detailed cells are in `mv_omni_input_output_mapping_en.md`.

![M V Omni costing workflow](mv_omni_costing_workflow.png)

## Step 1. Collect the supplied files

Six files were supplied as input: `01_input_financial_statements_fy2016_17.xlsx`, `02_input_audited_financial_statements_scan_fy2016_17.pdf`, `03_input_wip_projectwise_16_17.xlsx`, `04_input_wip_scan_31_03_2017_iiidem_dwarka.pdf`, `05_input_previous_year_annexure_part_a4_2016_17.pdf` and `06_input_costing_workings.xlsx`.

Four files were supplied as output: `07_output_costing_workings.xlsx`, `08_output_cost_audit_annexure.xlsx`, `09_output_cost_audit_report_cra3.doc` and `10_output_annexure_a1_a2_a3_policy.xlsx`.

All files are kept unchanged in `companies/mv_omni_projects/data/company_source/`, with `SHA256SUMS`.

## Step 2. Read the input files

- Financial statements (01): revenue from operations Rs. 4,00,28,29,467.64, profit before tax Rs. 26,20,19,645.17, year ended 31 March 2017.
- Scanned audited statements (02): 34 pages, no text layer. Pages were rendered and read visually. Page 10 shows the same revenue and profit before tax, rounded to the rupee.
- Project-wise WIP (03): opening Rs. 71,90,85,509, closing Rs. 77,57,15,056.91.
- Scanned WIP (04): 3 pages, IIIDEM Campus, Dwarka. Total Rs. 7,42,11,222.
- Previous year annexure (05): 1 page, 1 April 2016 to 31 March 2017. Civil Work 2016-17 Rs. 1,82,17,20,105.
- Input workings (06): Control Sheet, Costing and other sheets, year ending 31 March 2017.

Project-wise cost ledgers were not supplied, so the activity group amounts come from the Control sheet of the workings. The inputs check those amounts.

## Step 3. Run the specialist costing agent

```bash
cd /workspace/costing-system-general
python3 run.py --company mv_omni_projects
```

The agent reads `companies/mv_omni_projects/company_profile.json`. The profile names the construction / infrastructure industry knowledge base, the mapping, the company knowledge base, the company rules and the new method `construction_project_activity_costing`. The shared specialist costing agent and the general costing knowledge base are reused. The new method runs the company flow itself, as the HK method does.

## Step 4. Compare the two workings and choose the layout for the draft

The input workings (06) and the output workings (07) differ in 369 cells: Control Sheet 250, Costing 119. The annexure links to a file named Cost Audit Working 2016-17.xlsx, and its C2 figures equal the output workings. So the draft is rebuilt on the output workings layout. The input layout is rebuilt separately for comparison. Neither workbook is marked final. The CMA decides.

## Step 5. Check the Control sheet allocation

Column C is the total. It is split into D (not relating to costing), E to J (activity groups, with gas and water separate), K administrative, L selling and M finance. Column N must be zero.

In the output workings, PF is split by salary, other borrowing cost goes to finance, and vehicle depreciation, vehicle repairs, electricity, admin fuel, legal fees, rent and rates go to administrative overheads.

Result: `02_control_allocation_output_workings.csv`.

## Step 6. Calculate the cost of each activity group

For each of the five groups: materials, utilities, employees, direct expenses, repairs, depreciation, other overheads and WIP change give the cost of operations. Administrative, selling and finance overheads, direct and allocated, give the cost of sales. Net sales less cost of sales is the margin.

| Activity group | Net sales ₹ | Cost of sales ₹ | Margin ₹ |
|---|---:|---:|---:|
| Civil Work | 1,82,17,20,105.00 | 1,58,45,45,782.35 | 23,71,74,322.65 |
| Construction of highways, roads, rails, bridges, etc. | 27,48,45,038.00 | 22,70,79,804.52 | 4,77,65,233.48 |
| Laying of pipelines - Gas, Water | 1,69,01,87,451.00 | 1,63,71,95,964.60 | 5,29,91,486.40 |
| Tele-Communication | 11,56,68,339.50 | 15,81,48,593.41 | -4,24,80,253.91 |
| Canals | 10,04,08,534.00 | 11,69,00,452.16 | -1,64,91,918.16 |
| Total | 4,00,28,29,467.50 | 3,72,38,70,597.04 | 27,89,58,870.46 |

Result: `03_activity_group_costing_rebuilt.csv`. Compared with the output Costing sheet: 115 values, 0 mismatches. Input layout: 55 values, 0 mismatches. Annexure C2 and D1: 90 values, 0 mismatches.

## Step 7. Reconcile cost profit with financial profit

| Item | Amount ₹ |
|---|---:|
| Cost profit | 27,89,58,870.46 |
| Items not relating to costing | -1,69,39,226.00 |
| Financial profit rebuilt | 26,20,19,644.46 |
| Profit before tax, financial statements | 26,20,19,645.17 |
| Check | -0.72 |

Result: `06_reconciliation.csv`.

## Step 8. Compare with the supplied outputs

The rebuilt figures agree with the output workings and the annexure. Differences kept for review include the year labels, the repeated annexure year columns, the CPWD WIP difference, small differences against the financial statements, and the two workings versions.

## Step 9. Run the company rules

70 rules: PASS 44, FAIL 0, REVIEW 16, INFO 10. Result: `07_rule_results.csv`.

## Step 10. Produce the draft report and CMA review list

`09_draft_report_gu.md`, `09_draft_report_en.md`, `10_cma_review_list_gu.md`, `10_cma_review_list_en.md` and `08_costing_result.json`.

## Step 11. CMA review — final output

The CMA obtains the missing inputs, decides the year and which workings workbook is final, and checks the differences. If data is added, the calculation is run again. This draft is not signed, filed or sent.
