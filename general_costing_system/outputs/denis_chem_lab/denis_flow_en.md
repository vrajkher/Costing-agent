# Denis Chem Lab Limited, Chhatral, Kalol — Flow from input to final output

Draft for CMA review. The year is not settled because the supplied files have different year labels. No year was chosen. Detailed cells are in `denis_input_output_mapping_en.md`.

![Denis Chem Lab costing workflow](denis_costing_workflow.png)

## Step 1. Collect the supplied files

The input supplied by the user is `05_financial_statements_trial_balance.xlsx`, containing the financial statements and trial balance. The user supplied four files as output: `01_cost_audit_annexure.xlsx`, `02_annexure_a1_a2_a3_policy.xlsx`, `03_costing_workings.xlsx` and `04_cost_audit_report_cra3.doc`. All five are kept unchanged in `companies/denis_chem_lab/data/company_source/`.

**Quantities, rates and allocation bases were not given as separate inputs, so the system took them from the workings (03).** The workings were labelled as output by the user, but the system uses them to rebuild the costing. Missing data remains marked as missing.

## Step 2. Read financial amounts and check the Control entries

Read the P&L and notes from file 05. Find the corresponding amounts in `03 Control` column C. For example, product sales of ₹1,08,16,86,983.17 (`Note 23-29!B11`), plus duty drawback of ₹1,203.00 (`Note 23-29!B26`), less excise duty of ₹1,01,31,952.00 (`P&L!D15`), give `Control!C8` = ₹1,07,15,56,234.17.

Raw material and packing together are ₹49,90,94,089.76 in `Note 23-29!B34`. Control packing `C28` is ₹31,54,08,188.00, leaving raw material `C26` of ₹18,36,85,901.76. The program does not copy financial figures into the workings automatically. It reads the existing Control entries and uses the financial statements for comparison. The trial balance debit and credit totals, `F1902` and `G1902`, are both ₹7,53,27,77,228.43.

## Step 3. Run the specialist costing agent

```bash
cd /workspace/costing-system-general
python3 run.py --company denis_chem_lab
```

The specialist costing agent reads Denis Chem Lab’s profile and `mapping.json`. It uses the common costing knowledge base, the separate knowledge base for pharmaceutical formulations and IV fluids, and Denis Chem Lab’s own knowledge base. The calculation method for this company is `department_allocation_formulation_costing`. The program reads all five source files and does not change them.

## Step 4. Allocate income and expenses to 14 departments

For each Control row, balance F = P&L amount C − amount not considered D − direct amount E. The balance goes to departments G to T. Salary follows the department amounts in row 46, with the remainder going to plant overheads. Welfare, PF and bonus follow the salary proportion. Fuel has an entered amount for Electricity, and the rest goes to Boiler. **Output:** `01_control_primary_allocation_rebuilt.csv`.

## Step 5. Pass service department costs to the plants

Service departments are allocated in this order: Electricity, Borewell, RO plant, D.M. plant, Boiler, WFI/Distill plant, ETP, and Factory Overheads. Electricity uses connected load × working days. Several services use fixed percentages. WFI uses the basis in Control row 198. **Output:** `02_control_secondary_allocation_rebuilt.csv`.

| Plant | Conversion cost |
|---|---|
| Glass | ₹4,25,29,908.37 |
| Plastic | ₹10,99,99,880.46 |
| Aqua Pulse | ₹8,33,45,829.18 |
| Total | ₹23,58,75,618.01 |

## Step 6. Calculate the cost of each product

The system calculates 218 rows in `03 Costing`: 217 rows for own products and row 300 for job work.

- **Raw material:** standard rate per litre (AS) × bottle volume in ml (D) ÷ 1,000 × production (K). These standard amounts divide the actual raw material in Control C26.
- **Packing:** packing rate (N) × production (K). Job work has no packing cost.
- **Conversion:** production (K) ÷ output per hour (P) = hours. Hours × the plant’s cost per hour = conversion cost.
- **Stock and cost of goods sold:** add opening stock to production cost and calculate the average cost. Value closing stock at that average, and remove closing stock and free goods.
- **Sales and overheads:** divide own-product sales by sale price × quantity sold. Add administrative overhead by quantity sold, financial overhead by cost of goods sold, and selling overhead by net sales. The existing selling adjustments for rows 300 and 21 are retained.
- **Margin:** net sales − cost of sales. **Output:** `03_product_costing_rebuilt.csv`.

## Step 7. Combine products into CETA groups

The products form three own-product groups and one job-work group. At this level, the total conversion cost of all three plants is divided by the hours of each group. Therefore group margins differ from the sum of individual product-row margins, while the total margin is the same. **Output:** `04_ceta_group_costing_rebuilt.csv`.

| Group | Net sales | Cost of sales | Cost profit |
|---|---|---|---|
| Formulation - IV Fluids (Own) (3003 1000) | ₹1,84,40,421.00 | ₹1,86,96,142.06 | -₹2,55,721.06 |
| Formulation - IV Fluids (Own) (3003 2000) | ₹91,85,83,947.12 | ₹93,00,49,465.11 | -₹1,14,65,517.99 |
| Formulation - IV Fluids (Own) (3004 9085) | ₹13,45,31,866.06 | ₹13,39,44,438.53 | ₹5,87,427.53 |
| Formulation - IV Fluids (Job Work) (3004 9085) | ₹6,54,552.00 | ₹16,59,444.90 | -₹10,04,892.90 |
| Total | ₹1,07,22,10,786.17 | ₹1,08,43,49,490.60 | -₹1,21,38,704.43 |

## Step 8. Reconcile cost profit with financial profit

| Item | Rebuilt amount |
|---|---|
| Own products | -₹1,11,33,811.53 |
| Job work | -₹10,04,892.90 |
| Total cost profit | -₹1,21,38,704.43 |
| Add incomes not in cost accounts, Reco D13:D16 | ₹12,79,880.02 |
| Expenses not in cost accounts, Reco D19:D21 | -₹6,79,948.36 |
| Stock valuation difference, from Reco D40:E41 | ₹1,81,12,660.26 |
| Financial profit | ₹65,73,887.50 |
| Revised margin as per Control, Reco D33 | ₹69,51,959.88 |
| Check difference | -₹3,78,072.38 |

This result matches the workings Reco sheet. The reconciliation does not close: the difference of -₹3,78,072.38 is left unchanged. **Output:** `06_reconciliation.csv`.

## Step 9. Compare with the supplied outputs and financial statements

The rebuilt Control allocation has 0 differences. Of 2,616 values compared with the Costing sheet, none differs by more than ₹1. All 56 CETA Wise values agree. **Output:** `05_comparison_with_company_costing.csv`, `05b_comparison_with_ceta_wise.csv` and `05c_control_allocation_differences.csv`.

The supplied cost audit annexure is a separate branch. Within it, B1 quantities and B2 cost statements lead to D1 group margins, and D1 margins lead to the D2 reconciliation. Its figures were saved from external workbooks. `Denis Costing 16-17 KJM.xlsx` and `Excise Return Summary 1617.xlsx` were not supplied. A further link to `Denis Costing 15-16 KJM.xlsx` also refers to a file that was not supplied. The system only reads and compares the annexure; it does not rebuild or overwrite it.

| Figure | Rebuilt and workings Reco | Supplied annexure |
|---|---|---|
| Cost profit | -₹1,21,38,704.43 | ₹98,83,883.53 (D1 E18) |
| Financial profit | ₹65,73,887.50 | ₹1,98,75,698.96 (D2 D36) |
| Check difference | -₹3,78,072.38 | ₹0.41 (D2 D38) |

In file 05, profit before tax is ₹2,03,98,526.52 for the year ended 31 March 2018 (P&L D19), and ₹1,96,75,698.89 for the previous year (P&L F19). Neither equals the rebuilt or the annexure financial profit. Control C169 shows an unexplained difference of ₹1,34,46,566.64 between the profit before tax for the year ended 31 March 2018 and Control C166.

## Step 10. Run the company rules

The rule engine runs 62 checks: 12 general checks and 50 checks for Denis Chem Lab. **28 PASS, 14 FAIL, 10 REVIEW and 10 INFO.** PASS means the check agreed. FAIL means the figures did not agree. REVIEW means the CMA must look at it. INFO records information or a missing input. The workings contain 40 error cells, including 19 #REF!. Year labels remain conflicting. **Output:** `07_rule_results.csv`, `07b_error_cells.csv` and `07c_year_labels.csv`.

## Step 11. Produce the draft report and CMA review list

All results are written to `outputs/denis_chem_lab/`. `08_costing_result.json` holds the combined result. The draft reports are `09_draft_report_gu.md` and `09_draft_report_en.md`. The final review lists are `10_cma_review_list_gu.md` and `10_cma_review_list_en.md`. The 11 mapping files give a short summary of the mapping.

## Step 12. CMA review — final output

- Obtain the missing linked workbooks and supporting inputs.
- Decide the reporting year of each file. Until then, leave all year labels unchanged.
- Review all failed and review items, the error cells, and the unexplained differences.
- If data is added, put it in a separate copy, recalculate and save the workbook, and rerun from step 3.

The final result of this flow is a draft for CMA review. The system does not approve, sign, file or send any report.
