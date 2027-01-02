# ARVIND LIMITED — flow of work from input to final output

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

## Step 1. Receive the files

Four inputs (standalone FS with balance sheet and SAP TB, finance cost division-wise monthly, reconciliation of indirect taxes, Denim / Intex CETA quantities) and four outputs (A1 to A3 policy, CRA-3, workings and annexure with 24 sheets, cost audit report PDF of 314 pages).

## Step 2. Store and check the sources

Copies are in companies/arvind_limited/data/company_source/ with SHA256SUMS. The .xls policy is converted to .xlsx for reading. All 9 match.

## Step 3. Identify the company, industry and year

The files name ARVIND LIMITED, Naroda Road, Ahmedabad, CIN L17119GJ1931PLC000093. Industry: textiles. The annexure, policy, CRA-3 and cost audit report say 2017-18, but CETA wise Summary-1718 and Summary 1718 headers say 'Arvind Ltd. 2016-17'. Kept for CMA review.

## Step 4. Read the inputs

Balance sheet compared with Part D4; finance cost compared with Costing PNL and Part D3; indirect taxes compared with Part D6; CETA quantities compared with the division MIS sheets.

## Step 5. Read the division MIS sheets

Ankur, Denim, Shirting, Textile Park, Intex, Bottom Weight and Cotspin. Column C is the division total; margin is row 91 (Bottom Weight Summary uses C92).

## Step 6. Follow Summary 1718 and CETA wise Summary-1718

Summary 1718 rows 118 to 124 take the division margins, total C125 4,792,383,376.87. CETA wise Summary-1718 groups the cost by CETA.

## Step 7. Rebuild Part D1

Product profitability for audited products rebuilt by following formulas. 267 values compared, 0 mismatches. Margin 1,851,206,490.14.

## Step 8. Cost profit

Audited 1,851,206,490.14 (D2 D9) + unaudited 401,416,311.80 (D2 D10) = 2,252,622,801.94.

## Step 9. Reconcile with financial profit

Add incomes not considered 1,931,130,233.35, expenses not considered -230,109,943.84, stock valuation difference -1,037,513,743.36. Financial profit rebuilt 2,916,129,348.09 = D2 D48. Control check -0.03. SAP TB differs by -415,699,999.97.

## Step 10. Compare with the supplied outputs

83,773 formulas recomputed, 0 numeric mismatches. Cost audit report PDF agrees to the rupee. Differences are listed for review.

## Step 11. Run the company rules

67 rules: PASS 50, FAIL 0, REVIEW 13, INFO 4.

## Step 12. Produce the draft report and CMA review list

09_draft_report_en.md, 09_draft_report_gu.md, 10_cma_review_list_en.md, 10_cma_review_list_gu.md and 08_costing_result.json.

## Step 13. CMA review — final output

The CMA checks the year labels, D1 rows 14 and 15, the SAP TB difference, excise recovered, error cells and missing files. If data is added, the calculation is run again. This draft is not signed, filed or sent.
