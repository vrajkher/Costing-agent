# CMA review list — HESTER BIOSCIENCES LIMITED (DRAFT)

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Differences are kept as they are. No date or year was changed.

53 rules: PASS 33, FAIL 0, REVIEW 14, INFO 6.

## Review

| Rule | Status | Check | Expected | Actual | Difference | Note | Source |
|---|---|---|---|---|---|---|---|
| H-SRC-03 | REVIEW | Excel error cells (#REF!, #DIV/0! ...) in the workbooks | 0 | 151 |  | Cost-Sheet  #DIV/0!: 66; Cost-Sheet  #REF!: 1; PART-B2- Live #REF!: 64; PART-B2- Live #DIV/0!: 11; PART-B2- Live #VALUE!: 2; Part D6  #DIV/0!: 7 | all xlsx |
| H-SRC-04 | REVIEW | External workbook links (linked file not supplied) |  | 1 |  | /Hester%20Biosciences/2016-17/Hester%201617/Hester%20Cost%20Control%20Sheet%202016-17.xlsx; 40 formula cells on PART-B2- Live point to it | 09 workings external links |
| H-CTL-PBT-POU | REVIEW | Control Sheet profit before tax, Poultry column, equals the Poultry divisional P&L | 355820438.67 | 355821436.6743 | 998.0043 |  | Control Sheet row 398 / 06_input_division_financials_poultry.pdf |
| H-CTL-PL-POU | REVIEW | Control Sheet 'Profit as per P & L A/c', Poultry, equals the Poultry divisional P&L | 355820438.67 | 355821436.67 | 998.0 |  | Control Sheet row 399 / 06_input_division_financials_poultry.pdf |
| H-CTL-ALLOC | REVIEW | Control Sheet: 'Control to be Zero' column AV is zero on every row | 0 | 7 |  | row 35 * Chemicals -0.03; row 36 Total Raw Material Consumed (A) -0.03; row 396 Total of Expenses Side -0.03; row 398 Profit before tax 0.03; row 399 Profit as per P & L A/c. -729255563.14; row 406 -Power Exps Base (KWH) 1.00; row 424 Net Profit/Loss After Allocation of Expe -27426703.88 | Control Sheet column AV |
| H-REC-03 | REVIEW | Part D2 financial profit equals Cost-Sheet financial profit | 437073045.1026 | 437073045.2557 | 0.1531 |  | Part D2 D37 / Cost-Sheet N76 |
| H-REC-04 | REVIEW | Cost-Sheet financial profit equals Control Sheet profit before tax as per P&L | 437073045.13 | 437073045.1026 | -0.0274 |  | Cost-Sheet N77 |
| H-REC-05 | REVIEW | Annual report standalone profit before tax equals Control Sheet profit as per P&L | 437073045.13 | 437073045.0 | -0.13 |  | 03 annual report |
| H-REC-06 | REVIEW | Whole-company divisional statement profit before tax equals annual report profit before tax | 437073045.0 | 437072047.14 | -997.86 |  | 05 company PDF / 03 annual report |
| H-YR-01 | REVIEW | Report dates: CRA-3, Part A1 board approval, Part A2 signing and Part D6 are dated 28 July 2017, before the year 2017-18 ended on 31 March 2018 |  |  |  | CRA-3 dated: 28th day of July, 2017; A1: Date: 28 -07-2017; A2 signing: Date: 28 -07-2017. Annual report signed Date : 14 May 2018, Date: 14 May 2018. | 08 CRA-3; 07 policy A1 C57, A2 C57; Part D6 B49 |
| H-YR-02 | REVIEW | Year labels: outputs say 2017-18; PART-B2- Live also shows 2015-16 and 2014-15 on its linked antigen section; the external link points to a 2016-17 folder |  |  |  | PART-B2- Live 2014-15; PART-B2- Live 2015-16; PART-B2- Live 2016-17; Part - A1  01-04-2016; Part - A1  01-04-2017; Part - A1  31-03-2017; Part - A1  31-03-2018; Part - A2 24-05-2017; Part A4 2016-17; Part B1 2016-17; Part B2-Antigen 2016-17; Part B2-Feed Add. 2016-17; Part B2-Inactivated Vaccine 2016-17; Part D1 2016-17; Part D2 2016-17; Part D3 2016-17; Part D4 2016-17; Part D6  2016-17; Part D6  28-07-2017 | 07c_year_labels.csv |
| H-RV-01 | REVIEW | CRA-3 membership M/4733 (Kiran J. Mehta) differs from Part A2 and D6 membership M/23977 (Maitri K. Mehta) |  |  |  | CRA-3 M/4733; A2 Membership No.- Fellow, M/23977 Maitri K. Mehta | 08 CRA-3; 07 policy A2 C37/C41; Part D6 |
| H-RV-02 | REVIEW | Feed Additives CETA: Part A4 says 2309 9090, Part B2-Feed Add. says 3002 3000; Part A4 marks it not covered under cost audit |  |  |  |  | Part A4 B13/F13; Part B2-Feed Add. A9 |
| H-RV-03 | REVIEW | Hardcoded amounts inside formulas: inactivated captive consumption -1,701,774.82; live captive consumption +2,762,554; antigen other adjustments manual 1,091,217.08; inactivated other adjustments 2,458,726.27 |  |  |  | These amounts are used as written. The reason is not stated in the files. | Part B2-Inactivated Vaccine E39, E40; PART-B2- Live E39; Working C261 |

## Information

| Rule | Status | Check | Expected | Actual | Difference | Note | Source |
|---|---|---|---|---|---|---|---|
| H-RV-04 | INFO | Antigen admin, selling and finance overheads use percentages copied manually from Inactivated Vaccines (notes on Part B2-Antigen) |  |  |  |  | Part B2-Antigen L45, L47, L49 |
| H-RV-05 | INFO | Part B2-Antigen line 1 is labelled 'Materials Consumed ... (Eggs)' but its detail lists Growth Media |  |  |  |  | Part B2-Antigen B21, B67 |
| H-RV-06 | INFO | Trading activity is outside product costing and comes into the reconciliation as trading profit (Poultry and LAH) |  |  |  |  | Control Sheet J398, K398; Part D2 D28 |
| H-RV-07 | INFO | Part C is nil: CRA-3 says the company is a manufacturing unit only |  |  |  |  | Part C; CRA-3 |
| H-RV-08 | INFO | Missing inputs: trial balance exports separately, excise/GST returns, production records, and the linked 2016-17 workbook were not supplied |  |  |  |  | supplied files |
| H-RV-09 | INFO | Draft only: not signed, filed or sent |  |  |  |  | system |

## Missing inputs

- Linked workbook Hester Cost Control Sheet 2016-17.xlsx. 40 formula cells on PART-B2- Live point to it.
- Separate trial balance or ledger exports. The division sheets Poultry, LAH and Backyard are inside the workings workbook.
- Excise / GST returns.
- Production and batch records, and lot-wise egg records.
