# ARVIND LIMITED, Naroda Road, Ahmedabad — costing draft

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Year: The annexure sheets, policy A1-A3, CRA-3 and the cost audit report say 2017-18 (01-04-2017 to 31-03-2018). The CETA wise Summary-1718 and Summary 1718 sheets carry the header 'Arvind Ltd. 2016-17', and the finance cost input has a column headed "Upto May'16". See the review list. No year conflict was resolved by the agent.

Industry: textiles. Method: `textile_division_process_costing`, added for this company. Industry knowledge base: `industry_knowledge_base/textiles`, added for this company.

Only the supplied files are used. No figure was invented.

## Division MIS margins

Column C of each division MIS sheet is the division total. Summary 1718 rows 118 to 124 take these margins; Bottom Weight is taken from BW-(MIS) C92.

| Division | Sheet | Cost of sales (Rs) | Net sales domestic (Rs) | Net sales export (Rs) | Margin, column C (Rs) | Summary 1718 | Summary margin (Rs) |
|---|---|---:|---:|---:|---:|---|---:|
| ANKUR   512 | Ankur-(MIS) | 3,37,58,43,920.48 | 3,66,05,29,122.99 | 10,34,53,692.79 | 38,81,38,895.30 | C118 | 38,81,38,895.30 |
| Denim | Denim-(MIS) | 11,56,40,10,826.25 | 6,55,11,52,170.57 | 9,25,04,27,127.75 | 4,23,73,82,549.07 | C119 | 4,23,73,82,549.07 |
| Shirtings | Shirting-(MIS) | 9,60,12,97,476.46 | 6,46,75,53,807.34 | 3,29,44,40,740.20 | 16,38,64,536.11 | C123 | 16,38,64,536.11 |
| Textile Park | TP-(MIS) | 2,90,62,88,451.47 | 5,50,65,012.40 | 96,95,84,771.40 | -1,88,16,38,667.67 | C120 | -1,88,16,38,667.67 |
| Intex | Intex-(MIS) | 51,82,38,749.94 |  |  | -51,82,38,749.94 | C121 | -51,82,38,749.94 |
| Bottom Weight | BW-(MIS) | 5,27,31,10,575.98 | 4,17,42,21,304.42 | 3,61,38,08,055.55 | 2,51,49,18,783.99 | C122 | 2,51,49,18,783.04 |
| Cotspin | Cotspin-(MIS) | 13,57,58,338.23 | 1,42,34,453.00 | 94,79,916.19 | -11,20,43,969.04 | C124 | -11,20,43,969.04 |
| Total | | | | | | C125 | 4,79,23,83,376.87 |

The division margin total is not the cost profit. Cost profit comes from Part D1 and Part D2, below.

## Product profitability, Part D1 (audited products)

Rebuilt Part D1 by following the formulas to CETA wise Summary-1718 and B2-MIS: 93 rows. Total sales 38,95,57,55,357.71, cost of sales 37,10,45,48,867.57, margin 1,85,12,06,490.14 (Part D1 D104, E104, F104).

Compared with the saved annexure D1: 267 values, 0 mismatches. Compared with B2-MIS (column J): 74 values, 2 mismatches, on rows 14 and 15.

Formulas in the workings recomputed from constant cells: 83,773. Numeric mismatches: 0. Two cells differ only in the error text shown (CETA wise Summary-1718 AT3 and FT4).

## Reconciliation, Part D2

| Item | Rs | Source |
|---|---:|---|
| Cost profit, audited products | 1,85,12,06,490.14 | Part D2 D9 = Part D1 F104 |
| Cost profit, unaudited products | 40,14,16,311.80 | Part D2 D10 = Costing PNL F1248 + CETA wise Summary-1718 C96 |
| Cost profit, audited + unaudited | 2,25,26,22,801.94 | D2 D9 + D10 |
| Add: incomes not considered in cost accounts | 1,93,11,30,233.35 | Part D2 D13:D26 |
| Less: expenses not considered in cost accounts (stored as negative) | -23,01,09,943.84 | Part D2 D29:D36 |
| Stock valuation difference between financial and cost accounts | -1,03,75,13,743.36 | Part D2 D39 = D43 + D44 |
| Financial profit rebuilt | 2,91,61,29,348.09 | sum of the lines above |
| Financial profit as per Part D2 | 2,91,61,29,348.09 | Part D2 D48 |
| Control: Costing PNL profit before tax | 2,91,61,29,348.12 | Part D2 D49 = -Costing PNL D7 x 10^5 |
| Part D2 control check | -0.03 | Part D2 D51 |
| Cost audit report PDF, audited cost profit | 1,85,12,06,490.00 | 08 PDF page 303 |
| Cost audit report PDF, unaudited cost profit | 40,14,16,312.00 | 08 PDF page 303 |
| Cost audit report PDF, profit as per financial accounts | 2,91,61,29,348.00 | 08 PDF page 303 |
| SAP TB 119000-CURRENT 'Profit & Loss for the Year', sign reversed | 2,50,04,29,348.12 | 01 SAP TB |
| SAP TB minus Part D2 financial profit | -41,56,99,999.97 | 01 SAP TB vs D2 D48 |

The rebuilt financial profit equals Part D2 D48. The control check is -0.03, not zero, and is kept for CMA review. The cost audit report PDF rounds to the rupee and agrees. The SAP TB balance differs by -415,699,999.97; the given files do not explain it.

## Input checks

Indirect taxes: excise payable and paid, service tax, VAT/CST, IGST, CGST and SGST paid, and the assessable value before GST match Part D6 and Part A4. Excise duty recovered differs (input 44,336,355, D6 25,920,737). Finance cost 17,768.4807 lakhs matches Costing PNL D1230 and the 12 monthly sheets. Balance sheet figures match Part D4 within rounding of Rs 1 lakh, and the balance sheet balances (total assets = total equity and liabilities = 7,044.0603 crore). CETA quantity totals and produced quantities for Denim, Intex, Cotspin and Shirting match the input totals and the division MIS sheets.

## Rules

67 rules: PASS 50, FAIL 0, REVIEW 13, INFO 4.

## Main review items

- Year labels: CETA wise Summary-1718 A1 and Summary 1718 A1 say 'Arvind Ltd. 2016-17' (A-YR-01). Finance cost input E4 is headed "Upto May'16" (A-YR-02). Hidden sheet B2 row 15 is labelled 2016-17 (A-YR-03).
- Part D1 rows 14 and 15 (CETA 52061100 and 52062200): cost of sales formulas are multiplied by 0, so the D1 margin is zero, while B2-MIS shows 240,116.94 and -2,452.89 (A-D1-05, A-D1-06).
- Part D2 control check D51 is -0.03 (A-D2-02).
- SAP TB 'Profit & Loss for the Year' 2,500,429,348.12 is 415,699,999.97 below the Part D2 financial profit 2,916,129,348.09 (A-D2-07).
- Excise duty recovered: input tax reconciliation F27 is 44,336,355, equal to paid; Part D6 D31 is 25,920,737; difference 18,415,618, equal to D6 D32 (A-IN-03).
- 2,340 Excel error cells in the workings, SAP TB and finance cost workbooks (A-SRC-03).
- Three external workbook links in the workings; the linked files were not supplied. One formula, A4!I116, uses the 2016-17 link (A-SRC-04).
- Two formulas could not be evaluated: CETA wise Summary-1718 AT2 and AU2, saved as #NAME? (A-SRC-06). Two error-text cells, AT3 and FT4, recompute to a different error text; no number differs (A-CAL-01, A-CAL-03).
- Bottom Weight: BW-(MIS) C91 margin is 2,514,918,783.99, while C92 (from Costing PNL) is 2,514,918,783.04. Summary 1718 C122 uses C92, and Summary 1718 T110 uses C91. The difference C93 is -0.95, within Rs 1, but the two cells differ. Kept for CMA review.
- Part D1 rows 100 and 101 carry the same product names as rows 14 and 15 but CETA 53092990 and 53092910, which Part A4 marks as not covered under cost audit (A4 rows 100 and 101, column H 'No'). The CMA should decide whether these costs belong in Part D1.

Full list: 10_cma_review_list_en.md.

- Part D2 columns D and E are both headed "2017-18 (Rs)" (D7 and E7). Column D is the current year used in this draft: audited cost profit D9 1,851,206,490.14, unaudited D10 401,416,311.80, financial profit D48 2,916,129,348.09. These match the cost audit report PDF page 303 for 01/04/2017 to 31/03/2018. Column E is different: audited E9 3,970,698,039.51 (from Part D1 I104), unaudited E10 -1,934,312,122, financial profit E48 3,826,369,017.16. The cost audit report PDF page 303 shows those column E figures under 01/04/2016 to 31/03/2017. The workbook header on E7 still says 2017-18. This year-label conflict is kept for CMA review. Column E was not used as the 2017-18 cost profit.
