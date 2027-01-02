# HESTER BIOSCIENCES LIMITED — company rules (draft)

Draft for CMA review. Status is the result of the latest run.

| Rule | Group | Check | Status | Source |
|---|---|---|---|---|
| H-SRC-01 | Source files | All source files match SHA256SUMS | PASS | data/company_source/SHA256SUMS |
| H-SRC-02 | Source files | All 9 mapped source files are present | PASS | mapping.json files |
| H-SRC-03 | Source files | Excel error cells (#REF!, #DIV/0! ...) in the workbooks | REVIEW | all xlsx |
| H-SRC-04 | Source files | External workbook links (linked file not supplied) | REVIEW | 09 workings external links |
| H-SRC-05 | Source files | Every followed formula could be evaluated | PASS | formula follower |
| H-DIV-REVENU | Divisions | Revenue from operation: Poultry + LAH + Backyard equals the whole-company statement | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-OTHER_ | Divisions | Other income: Poultry + LAH + Backyard equals the whole-company statement | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-TOTAL_ | Divisions | Total revenue: Poultry + LAH + Backyard equals the whole-company statement | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-TOTAL_ | Divisions | Total expenses: Poultry + LAH + Backyard equals the whole-company statement | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-PROFIT | Divisions | Profit before tax: Poultry + LAH + Backyard equals the whole-company statement | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-NAME | Divisions | The PDF with no division name is the whole company (its totals equal the three divisions) | PASS | 05_input_company_financials_all_divisions.pdf |
| H-CTL-PBT-POU | Control sheet | Control Sheet profit before tax, Poultry column, equals the Poultry divisional P&L | REVIEW | Control Sheet row 398 / 06_input_division_financials_poultry.pdf |
| H-CTL-PL-POU | Control sheet | Control Sheet 'Profit as per P & L A/c', Poultry, equals the Poultry divisional P&L | REVIEW | Control Sheet row 399 / 06_input_division_financials_poultry.pdf |
| H-CTL-PBT-LAH | Control sheet | Control Sheet profit before tax, LAH column, equals the LAH divisional P&L | PASS | Control Sheet row 398 / 01_input_division_financials_lah.pdf |
| H-CTL-PL-LAH | Control sheet | Control Sheet 'Profit as per P & L A/c', LAH, equals the LAH divisional P&L | PASS | Control Sheet row 399 / 01_input_division_financials_lah.pdf |
| H-CTL-PBT-BAC | Control sheet | Control Sheet profit before tax, Backyard column, equals the Backyard divisional P&L | PASS | Control Sheet row 398 / 02_input_division_financials_backyard.pdf |
| H-CTL-PL-BAC | Control sheet | Control Sheet 'Profit as per P & L A/c', Backyard, equals the Backyard divisional P&L | PASS | Control Sheet row 399 / 02_input_division_financials_backyard.pdf |
| H-CTL-PBT-TOT | Control sheet | Control Sheet profit before tax total equals Poultry + LAH + Backyard columns | PASS | Control Sheet H398 |
| H-CTL-SPLIT | Control sheet | Control Sheet: balance M = total H - not considered I - trading J - trading K - direct L | PASS | Control Sheet |
| H-CTL-ALLOC | Control sheet | Control Sheet: 'Control to be Zero' column AV is zero on every row | REVIEW | Control Sheet column AV |
| H-TB-POU | Control sheet | Poultry trial balance lines match New Master File (control zero) | PASS | Poultry column Q |
| H-TB-LAH | Control sheet | LAH trial balance lines match New Master File (control zero) | PASS | LAH column Q |
| H-TB-BAC | Control sheet | Backyard trial balance lines match New Master File (control zero) | PASS | Backyard column Q |
| H-B2-01 | Product costing | Product cost statements (Part B2) rebuilt from Working / Cost-Sheet match the saved annexure | PASS | Part B2 sheets |
| H-ANN-01 | Annexure | Part D1, D2, A4 and B1 formulas recomputed from their sources match the saved values | PASS | Part D1, D2, A4, B1 |
| H-PRD-ANTI | Product costing | Antigen for Inactivated Vaccines: margin = net sales - cost of sales | PASS | Part B2-Antigen |
| H-PRD-INAC | Product costing | Inactivated Vaccines: margin = net sales - cost of sales | PASS | Part B2-Inactivated Vaccine |
| H-PRD-LIVE | Product costing | Live Vaccines: margin = net sales - cost of sales | PASS | PART-B2- Live |
| H-PRD-FEED | Product costing | Feed Additives (Poultry Nutrition): margin = net sales - cost of sales | PASS | Part B2-Feed Add. |
| H-D1-01 | Annexure | Part D1 total margin equals the audited product margins | PASS | Part D1 E15 |
| H-D2-01 | Annexure | Part D2 audited margin equals Part D1 total margin | PASS | Part D2 D9 |
| H-D2-02 | Annexure | Part D2 un-audited margin equals Feed Additives margin | PASS | Part D2 D10 |
| H-REC-01 | Reconciliation | Cost-Sheet product margin total equals audited + un-audited margins | PASS | Cost-Sheet M45 |
| H-REC-02 | Reconciliation | Cost-Sheet financial profit rebuilt from costing profit and adjustments equals saved N76 | PASS | Cost-Sheet N76 |
| H-REC-03 | Reconciliation | Part D2 financial profit equals Cost-Sheet financial profit | REVIEW | Part D2 D37 / Cost-Sheet N76 |
| H-REC-04 | Reconciliation | Cost-Sheet financial profit equals Control Sheet profit before tax as per P&L | REVIEW | Cost-Sheet N77 |
| H-REC-05 | Reconciliation | Annual report standalone profit before tax equals Control Sheet profit as per P&L | REVIEW | 03 annual report |
| H-REC-06 | Reconciliation | Whole-company divisional statement profit before tax equals annual report profit before tax | REVIEW | 05 company PDF / 03 annual report |
| H-INC-01 | Income | Income reconciliation: total income as per Control Sheet equals whole-company statement total revenue | PASS | 04 income reconciliation E3 |
| H-INC-02 | Income | Income reconciliation: total income as per Annual Report equals annual report total revenue | PASS | 04 income reconciliation E5 |
| H-INC-03 | Income | Income reconciliation: difference Control Sheet - Annual Report is explained by excise, export incentive and exchange loss | PASS | 04 income reconciliation E7 / E14 |
| H-A4-01 | Income | Part A4 total revenue as per financial accounts equals annual report total revenue | PASS | Part A4 G21 |
| H-YR-01 | Year and dates | Report dates: CRA-3, Part A1 board approval, Part A2 signing and Part D6 are dated 28 July 2017, before the year 2017-18 ended on 31 March 2018 | REVIEW | 08 CRA-3; 07 policy A1 C57, A2 C57; Part D6 B49 |
| H-YR-02 | Year and dates | Year labels: outputs say 2017-18; PART-B2- Live also shows 2015-16 and 2014-15 on its linked antigen section; the external link points to a 2016-17 folder | REVIEW | 07c_year_labels.csv |
| H-RV-01 | Review | CRA-3 membership M/4733 (Kiran J. Mehta) differs from Part A2 and D6 membership M/23977 (Maitri K. Mehta) | REVIEW | 08 CRA-3; 07 policy A2 C37/C41; Part D6 |
| H-RV-02 | Review | Feed Additives CETA: Part A4 says 2309 9090, Part B2-Feed Add. says 3002 3000; Part A4 marks it not covered under cost audit | REVIEW | Part A4 B13/F13; Part B2-Feed Add. A9 |
| H-RV-03 | Review | Hardcoded amounts inside formulas: inactivated captive consumption -1,701,774.82; live captive consumption +2,762,554; antigen other adjustments manual 1,091,217.08; inactivated other adjustments 2,458,726.27 | REVIEW | Part B2-Inactivated Vaccine E39, E40; PART-B2- Live E39; Working C261 |
| H-RV-04 | Review | Antigen admin, selling and finance overheads use percentages copied manually from Inactivated Vaccines (notes on Part B2-Antigen) | INFO | Part B2-Antigen L45, L47, L49 |
| H-RV-05 | Review | Part B2-Antigen line 1 is labelled 'Materials Consumed ... (Eggs)' but its detail lists Growth Media | INFO | Part B2-Antigen B21, B67 |
| H-RV-06 | Review | Trading activity is outside product costing and comes into the reconciliation as trading profit (Poultry and LAH) | INFO | Control Sheet J398, K398; Part D2 D28 |
| H-RV-07 | Review | Part C is nil: CRA-3 says the company is a manufacturing unit only | INFO | Part C; CRA-3 |
| H-RV-08 | Review | Missing inputs: trial balance exports separately, excise/GST returns, production records, and the linked 2016-17 workbook were not supplied | INFO | supplied files |
| H-RV-09 | Review | Draft only: not signed, filed or sent | INFO | system |
