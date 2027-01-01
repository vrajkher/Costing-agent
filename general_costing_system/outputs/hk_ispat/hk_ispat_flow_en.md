# HK Ispat Private Limited, Godhra — Flow from input to final output

Draft for CMA review. The year is not settled because the supplied files have different year labels. No year was chosen. Detailed cells are in `hk_ispat_input_output_mapping_en.md`.

![HK Ispat costing workflow](hk_ispat_costing_workflow.png)

## Step 1. Collect the supplied files

Eight files were supplied as input: `05_input_sales_gst_register.xlsx`, `06_input_raw_material_purchase_gst_18.xlsx`, `07_input_sales_gst_18_ledger.xlsx`, `08_input_stock_summary.xlsx`, `09_input_sales_inter_state_18.xlsx`, `10_input_purchase_register.xlsx`, `11_input_sales_4pct.xlsx` and `12_input_raw_material_purchase_apr_jun.xlsx`.

Four files were supplied as output: `01_cost_audit_annexure.xlsx`, `02_annexure_a1_a2_a3_policy.xls` (with a converted copy), `03_costing_workings.xlsx` and `04_cost_audit_report_cra3.doc`.

All files are kept unchanged in `companies/hk_ispat/data/company_source/`, with `SHA256SUMS`.

**Size-wise quantities, MT per hour, opening finished goods values at cost, typed Control amounts and allocation bases were not given as separate inputs, so the system took them from the workings (03).** The input files check purchases, sales and stock. Missing data remains marked as missing.

## Step 2. Read the input files

- Raw material purchases: April-June (12) 18,103.9 MT, Rs. 49,85,01,914, plus GST purchases (06) 52,324.445 MT, Rs. 1,59,20,95,163.60 = 70,428.345 MT, Rs. 2,09,05,97,077.60. This equals Qty C8 and Control C11, and Purchase Register H3314.
- Sales ledgers (11, 05, 07, 09) give sales totals and quantities. They have no product or size column.
- Stock Summary (08): finished goods opening 5,017.34 + Kay 2 0.512 = 5,017.852 MT = Qty C27. Finished goods inward 67,910.468 MT differs from Qty production 67,929.918 MT by 19.45 MT.

## Step 3. Run the specialist costing agent

```bash
cd /workspace/costing-system-general
python3 run.py --company hk_ispat
```

The agent reads `companies/hk_ispat/company_profile.json`. The profile names the steel industry knowledge base, the mapping, the company knowledge base, the company rules and the method `hk_sizewise_control_costing`. The shared specialist costing agent, the general costing knowledge base and the steel industry knowledge base are reused. The HK method runs the company flow itself, as the Denis method does.

## Step 4. Allocate the Control sheet

Column C holds the profit and loss amounts. Each row goes to D (not for costing), E (direct), F (manufacturing), G (plant overheads), H (power), I (administrative), J (selling and distribution) or K (financial), as listed in the mapping. Salary and wages (row 49) are split 82% F, 12% G, 6% I, and PF and ESIC follow row 49. Power of 1,03,45,260 units is split 95% manufacturing, 4% plant overheads, 1% administrative.

Result: `02_control_allocation_rebuilt.csv`. Differences against the company Control sheet: 0.

## Step 5. Read quantities

Qty gives raw material consumption 70,011.2 MT, finished goods production 67,929.918 MT, scrap production 1,750.345 MT, and size-wise opening, production, closing, sales, allocated sales and hours for nine TMT sizes and Round Bar.

Result feeds `03_product_costing_rebuilt.csv`.

## Step 6. Calculate the cost of each size

For each size: raw material and scrap credit by production quantity; power, salaries, direct expenses, stores, repairs, royalty and depreciation by hours; production overheads by the cost already charged. Cost of production, opening stock, closing stock, cost of goods sold, administrative overheads (production), selling overheads (quantity sold) and financial overheads (cost of goods sold) give the cost of sales. Net sales less cost of sales is the margin.

Result: `03_product_costing_rebuilt.csv`. Compared with the company Costing sheet: 319 values, 0 mismatches (`04_comparison_with_company_costing.csv`).

## Step 7. Reconcile cost profit with financial profit

| Item | Rebuilt |
|---|---:|
| Cost profit, TMT Bars | Rs. 3,22,70,905.60 |
| Cost profit, Round Bar | -Rs. 36,21,753.47 |
| Cost profit, total | Rs. 2,86,49,152.13 |
| Financial profit | Rs. 2,63,19,083.92 |
| Check | Rs. 0.00 |

Result: `06_reconciliation.csv`.

## Step 8. Compare with the supplied outputs

The rebuilt figures agree with the workings Reco and with annexure D1 (total margin Rs. 2,86,49,152.13) and D2 (financial profit Rs. 2,63,19,083.92). Differences found elsewhere stay as review items: Qty C34 check 0.335, stock summary size differences, B1 excise production, B1 annual report checks, Proforma B label, interest on income tax, closing stock adjustment, selling overhead basis, and sales ledger totals.

## Step 9. Run the company rules

HK Ispat rules: 56 PASS, 0 FAIL, 17 REVIEW, 5 INFO. Result: `07_rule_results.csv`.

- R-QTY-07 (REVIEW): Qty C34 'Check to be zero' (71,246 - scrap sales - finished goods sales) is zero
- R-STK-tmt_8 (REVIEW): TMT Bars 8 MM: Stock Summary quantities agree with Qty sheet
- R-STK-tmt_12 (REVIEW): TMT Bars 12 MM: Stock Summary quantities agree with Qty sheet
- R-STK-tmt_25 (REVIEW): TMT Bars 25 MM: Stock Summary quantities agree with Qty sheet
- R-STK-tmt_28 (REVIEW): TMT Bars 28 MM: Stock Summary quantities agree with Qty sheet
- R-STK-FG-PROD (REVIEW): Stock Summary finished goods inward quantity = Qty C25 finished goods production
- R-SAL-04 (REVIEW): Net sales in input ledgers (Sales @ 4% Excise-Sales + GST register local + inter-state) = net sales of finished goods and scrap (Qty J61)
- R-SAL-03-TRADING (REVIEW): Trading sales in input ledgers (net of excise) = Control trading sales C116 less trading excise C29
- R-SAL-01-QTY (REVIEW): Sales quantity in input ledgers (Sales @ 4% Excise-Sales + Sales GST Register) = finished goods + scrap sales quantity
- R-ALC-07 (REVIEW): Interest on income tax is excluded from costing
- R-PRD-05 (REVIEW): Closing stock adjustment in Costing I22 is explained
- R-PRD-06 (REVIEW): Selling and distribution overhead basis agrees with the cost accounting policy
- R-REC-05 (REVIEW): Control C128 (typed 26,319,085 - C126) is zero
- R-ANX-B1-EXCISE (REVIEW): B1 production as per excise records agrees with actual production
- R-ANX-B1-AR (REVIEW): B1 quantities as per annual report agree with cost audit report quantities
- R-ANX-PROFORMA (REVIEW): Proforma B/C labelled 'TMT Bars' covers TMT Bars only
- H-YR-01 (REVIEW): Year labels agree across the supplied files

## Step 10. Produce the draft report and CMA review list

`09_draft_report_gu.md`, `09_draft_report_en.md`, `10_cma_review_list_gu.md`, `10_cma_review_list_en.md` and `08_costing_result.json`.

## Step 11. CMA review — final output

The CMA obtains the missing inputs, decides the year and checks the differences. If data is added, the calculation is run again. This draft is not signed, filed or sent.

Missing inputs:

- Trial balance and financial statements / profit and loss account — The Control P&L column and the financial profit of Rs. 2,63,19,083.92 cannot be checked against the books.
- Size-wise sales and production records (production register, size-wise sales summary) — The sales ledgers have no product or size column. Size-wise production, opening and closing quantities are taken from the Qty sheet of the workings and compared with the Stock Summary.
- Previous year cost records for opening finished goods values at cost — Opening finished goods values are typed in Costing column G (total Rs. 14,96,44,990.20).
- Power units record and the basis of MT per hour by size — Total units 1,03,45,260 and the 95% / 4% / 1% split, and MT per hour by size, are typed in the workings.
- Depreciation schedule — Depreciation by asset is typed in Control rows 66-75.
- Excise records and GST returns — B1 production as per excise records (TMT 16,429.775 MT, Round Bar 1,071.918 MT) cannot be traced to a source record.
- Annual report quantities — B1 quotes annual report quantities (opening 5,096, production 69,680, sales 71,246, closing 3,530 MT). The annual report was not supplied.
- Decision on the reporting year of each file — Year labels conflict across the files. No year was chosen by the agent.
