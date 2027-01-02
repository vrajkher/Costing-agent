# CMA review list — ARVIND LIMITED (DRAFT)

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Differences are kept as they are. No year label was changed.

67 rules: PASS 50, FAIL 0, REVIEW 13, INFO 4.

## Review

| Rule | Status | Check | Expected | Actual | Difference | Note | Source |
|---|---|---|---|---|---|---|---|
| A-SRC-03 | REVIEW | Excel error cells (#REF!, #N/A, #DIV/0!, #NAME?, #VALUE!) in the workbooks | 0 | 2340 |  | 07 B2 #REF!: 96; 07 CETA wise Summary-1718 #NAME?: 3; 07 CETA wise Summary-1718 #REF!: 199; 07 CETA wise Summary-1718 #VALUE!: 1; 07 B1 #REF!: 28; 07 B2-MIS #REF!: 94; 07 B2-MIS #N/A: 171; 07 Costing PNL #REF!: 1; 07 Cotspin-(MIS) #DIV/0!: 14; 01 SAP TB #N/A: 1353; 02 FINANCE COST #N/A: 16; 02 M2M-3 #REF!: 18; 02 APRIL17 #REF!: 2; 02 MAY17 #REF!: 33; 02 JUNE17 #REF!: 33; 02 JULY17 #REF!: 35; 02 AUG17 #REF!: 35; 02 SEPT17 #REF!: 35; 02 OCT17 #REF!: 35; 02 NOV17 #REF!: 35; 02 DEC17 #REF!: 33; 02 JAN18 #REF!: 35; 02 MARCH18 #REF!: 35 | all workbooks |
| A-SRC-04 | REVIEW | External workbook links in the workings (linked files not supplied) | 0 | 3 |  | file:///E:\Users\ashok%20shah\Downloads\Arvind%20Limited%20working%202011-2012\Users\Nikhil%20Shukla\Desktop\cost%20audit\1112\Raw%20Material\Raw%20Material%201112.xlsx; file:///E:\Users\ashok%20shah\Downloads\Arvind%20Limited%20working%202011-2012\Users\ashok%20shah\AppData\Local\Microsoft\Windows\Temporary%20Internet%20Files\Content.IE5\PFOP18DB\costing%20summary%20as%20per%20new%20format%20ankur.xls; /Arvind%20Limited/Arvind%20Costing-%20%202016-17-%20(23-9-17)%20Final.xlsx; formula cells using an external link: 1 | 07 workings external links |
| A-SRC-06 | REVIEW | Every formula could be evaluated by the formula engine | 0 | 2 |  | CETA wise Summary-1718!AT2; CETA wise Summary-1718!AU2 | formula engine |
| A-CAL-01 | REVIEW | Every formula in the workings recomputed from constant cells equals the saved value (tolerance Rs 1) | 83773 | 83771 |  | error-text cells where the recomputed error differs from the saved error: CETA wise Summary-1718!AT3 recomputed Spinning-E? saved #NAME?, CETA wise Summary-1718!FT4 recomputed #REF! saved #VALUE! | 02_formula_recomputation.csv |
| A-CAL-03 | REVIEW | Formulas on sheet CETA wise Summary-1718 recomputed and equal the saved values | 12331 | 12329 |  | AT3 recomputed Spinning-E? saved #NAME?, FT4 recomputed #REF! saved #VALUE! | 07 workings, CETA wise Summary-1718 |
| A-D1-05 | REVIEW | Part D1 margin equals the B2-MIS product cost statement margin (column J check) | 74 | 72 |  | D1 row 14 CETA 52061100: 240116.94; D1 row 15 CETA 52062200: -2452.89 | 04c_comparison_d1_with_b2_mis.csv |
| A-D1-06 | REVIEW | Part D1 cost of sales formulas multiplied by zero | 0 | 2 |  | E14 CETA 52061100; E15 CETA 52062200; rows 100 and 101 show the same cost under CETA 53092990 and 53092910 | Part D1 column E |
| A-D2-02 | REVIEW | Part D2 control check is zero | 0.0 | -0.0282 | -0.0282 | Difference of a few paise is kept for CMA review. | Part D2 D51 |
| A-D2-07 | REVIEW | SAP TB 'Profit & Loss for the Year' (119000-CURRENT) equals Part D2 financial profit | 2916129348.0918 | 2500429348.12 | -415699999.9718 | The SAP TB balance is not described further in the given files. The difference is kept for CMA review. | 01 SAP TB vs D2 D48 |
| A-IN-03 | REVIEW | Excise duty recovered | 44336355.0 | 25920737.0 | -18415618.0 | Input says recovered equals paid; D6 recovered is lower. | 03 tax reco F27 vs D6 D31 |
| A-YR-01 | REVIEW | CETA wise Summary-1718 and Summary 1718 headers say 'Arvind Ltd. 2016-17' | 2017-18 | Arvind Ltd. 2016-17 / Arvind Ltd. 2016-17 |  | Sheet names say 1718. The header year conflicts and is kept for CMA review. | CETA wise Summary-1718 A1, Summary 1718 A1 |
| A-YR-02 | REVIEW | Finance cost input column E4 is headed "Upto May'16" | Upto May-17 | Upto May'16 |  | Other cumulative columns say 17 or 18. Kept for CMA review. | 02 finance cost E4 |
| A-YR-03 | REVIEW | Hidden sheet B2 production row is labelled 2016-17 | 2017-18 | 2016-17 |  | B2 is hidden; B2-MIS row 15 says 2017-18. | B2 B15 |

## Other observations kept for review

- Bottom Weight: BW-(MIS) C91 margin is 2,514,918,783.99, while C92 (from Costing PNL) is 2,514,918,783.04. Summary 1718 C122 uses C92, and Summary 1718 T110 uses C91. The difference C93 is -0.95, within Rs 1, but the two cells differ. Kept for CMA review.
- Part D1 rows 100 and 101 carry the same product names as rows 14 and 15 but CETA 53092990 and 53092910, which Part A4 marks as not covered under cost audit (A4 rows 100 and 101, column H 'No'). The CMA should decide whether these costs belong in Part D1.

## Information

| Rule | Status | Check | Expected | Actual | Difference | Note | Source |
|---|---|---|---|---|---|---|---|
| A-SRC-05 | INFO | External workbook links left in the input workbooks (cached values used) |  | 39 |  | fs_tb: 38; finance_cost: 1 | input workbooks |
| A-D1-07 | INFO | Serial numbers in Part D1 are unique |  | 2 |  | serial numbers repeated: [4, 5] | Part D1 column A |
| A-ID-03 | INFO | Signing dates: CRA-3 dated, policy board approval | 06 -08-2018 | 6th day of August, 2018 |  |  | CRA-3, A1 C57 |
| A-ID-04 | INFO | Cost audit report PDF page count | 314 | 314 |  |  | 08 PDF |

## Missing inputs

- Linked workbook Arvind Costing- 2016-17- (23-9-17) Final.xlsx (external link [3] used by A4!I116) and two older linked files (2011-12 raw material and ankur costing summary)
- Standalone statement of profit and loss for 2017-18 (the FS input has the balance sheet, review sheet, INDAS grouping and SAP TB, but no P&L statement)
- Annual report 2017-18
- Excise / GST returns supporting the indirect tax reconciliation
- Unit-wise and product-wise cost statements kept by the company (CRA-3 says they are kept in the company)

- Part D2 columns D and E are both headed "2017-18 (Rs)" (D7 and E7). Column D is the current year used in this draft: audited cost profit D9 1,851,206,490.14, unaudited D10 401,416,311.80, financial profit D48 2,916,129,348.09. These match the cost audit report PDF page 303 for 01/04/2017 to 31/03/2018. Column E is different: audited E9 3,970,698,039.51 (from Part D1 I104), unaudited E10 -1,934,312,122, financial profit E48 3,826,369,017.16. The cost audit report PDF page 303 shows those column E figures under 01/04/2016 to 31/03/2017. The workbook header on E7 still says 2017-18. This year-label conflict is kept for CMA review. Column E was not used as the 2017-18 cost profit.
