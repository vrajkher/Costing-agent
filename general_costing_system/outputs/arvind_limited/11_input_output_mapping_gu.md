# અરવિંદ લિમિટેડ — ઇનપુટ અને આઉટપુટ mapping (ટૂંકું)

**CMAની તપાસ માટેનો મુસદ્દો. સહી, ફાઇલ કે મોકલેલ નથી.**

| ફાઇલ | ક્યાં વપરાય છે | પરિણામ ફાઇલ |
|---|---|---|
| 01 standalone FS / SAP TB | Balance sheet vs D4; SAP TB P&L vs D2 D48 | 06_input_checks.csv, 05_reconciliation.csv |
| 02 finance cost | AF5 vs Costing PNL D1230, 12 months, D3 C33 | 06_input_checks.csv |
| 03 indirect tax reconciliation | Taxes vs D6 and A4 | 06_input_checks.csv |
| 04 CETA quantities | Quantity totals and produced quantities vs division MIS | 06_input_checks.csv, 06b_ceta_quantities_merged.csv |
| 05 policy A1-A3 | Year, identity, cost accounting policy | 07c_year_labels.csv, rules A-ID |
| 06 CRA-3 | Auditor, year, products | rules A-ID |
| 07 workings and annexure | Division MIS -> Summary 1718 -> CETA wise Summary-1718 -> B2-MIS / D1 -> D2 | 02 to 05 csv |
| 08 cost audit report PDF | D2 figures on page 303 | 05_reconciliation.csv |

પૂરું mapping: arvind_limited_input_output_mapping_gu.md

67 નિયમ: PASS 50, FAIL 0, REVIEW 13, INFO 4.
