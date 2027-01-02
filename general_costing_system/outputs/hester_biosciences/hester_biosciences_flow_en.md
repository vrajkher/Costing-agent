# HESTER BIOSCIENCES LIMITED — flow of work from input to final output

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

## Step 1. Receive the files
Six inputs (LAH, Backyard and Poultry division statements, the whole-company statement with no division name, the 31st Annual Report 2017-18, and the income reconciliation for 17-18) and three outputs (annexure A1 to A3 policy, CRA-3, and the workings and annexure workbook with 28 sheets).

## Step 2. Store and check the sources
Copies are in companies/hester_biosciences/data/company_source/ with SHA256SUMS. All 9 match.

## Step 3. Identify the company, industry and year
The files name HESTER BIOSCIENCES LIMITED, Ahmedabad. Industry: animal vaccines and biologicals. The outputs say 2017-18, but the CRA-3, Part A1, A2 and D6 are dated 28 July 2017. The date conflict is kept for CMA review.

## Step 4. Read the inputs
Division PDFs give revenue, expenses and profit before tax. The PDF with no division name equals the three divisions, so it is the whole company. The annual report and the income reconciliation give the financial totals.

## Step 5. Read the Control Sheet and workings
The Control Sheet allocates each GL to Poultry, LAH, Backyard, not considered, trading and products. Division trial balance sheets are checked against the New Master File.

## Step 6. Rebuild the product cost statements
Part B2 for Antigen, Inactivated Vaccines, Live Vaccines and Feed Additives is rebuilt by following the formulas back to Working and Cost-Sheet. Compared with the saved annexure: 152 values, 0 mismatches.

## Step 7. Product margins and cost profit
Cost profit (audited + unaudited margins) Rs 35,44,97,963.62. Audited Rs 35,46,10,867.00. Feed Additives Rs -1,12,903.38.

## Step 8. Reconcile cost profit with financial profit
Financial profit rebuilt Rs 43,70,73,045.10. Part D2 Rs 43,70,73,045.26. Annual report Rs 43,70,73,045.00. The checks are small but not zero and are kept for review.

## Step 9. Compare with the supplied outputs
Part D1, D2, A4 and B1: 211 formulas recomputed, 0 mismatches. Differences in dates, Poultry profit, membership, CETA and error cells are listed for review.

## Step 10. Run the company rules
53 rules: PASS 33, FAIL 0, REVIEW 14, INFO 6.

## Step 11. Produce the draft report and CMA review list
09_draft_report_en.md, 09_draft_report_gu.md, 10_cma_review_list_en.md, 10_cma_review_list_gu.md and 08_costing_result.json.

## Step 12. CMA review — final output
The CMA checks the dates, the Poultry difference of 998, the missing 2016-17 workbook and the other review items. If data is added, the calculation is run again. This draft is not signed, filed or sent.
