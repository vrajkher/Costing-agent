# ARVIND LIMITED - company rules (draft)

Draft for CMA review. Not signed, filed or sent. 67 rules. Results are from the last run (outputs/arvind_limited/07_rule_results.csv). REVIEW means the item is kept for the CMA; it is not resolved by the system.

| Rule | Group | Check | Last result | Source |
|---|---|---|---|---|
| A-SRC-01 | Source files | All source files match SHA256SUMS | PASS | data/company_source/SHA256SUMS |
| A-SRC-02 | Source files | All 9 mapped source files are present | PASS | mapping.json files |
| A-SRC-03 | Source files | Excel error cells (#REF!, #N/A, #DIV/0!, #NAME?, #VALUE!) in the workbooks | REVIEW | all workbooks |
| A-SRC-04 | Source files | External workbook links in the workings (linked files not supplied) | REVIEW | 07 workings external links |
| A-SRC-05 | Source files | External workbook links left in the input workbooks (cached values used) | INFO | input workbooks |
| A-SRC-06 | Source files | Every formula could be evaluated by the formula engine | REVIEW | formula engine |
| A-CAL-01 | Recomputation | Every formula in the workings recomputed from constant cells equals the saved value (tolerance Rs 1) | REVIEW | 02_formula_recomputation.csv |
| A-CAL-02 | Recomputation | Formulas on sheet Summary 1718 recomputed and equal the saved values | PASS | 07 workings, Summary 1718 |
| A-CAL-03 | Recomputation | Formulas on sheet CETA wise Summary-1718 recomputed and equal the saved values | REVIEW | 07 workings, CETA wise Summary-1718 |
| A-CAL-04 | Recomputation | Formulas on sheet B2-MIS recomputed and equal the saved values | PASS | 07 workings, B2-MIS |
| A-CAL-05 | Recomputation | Formulas on sheet D1 recomputed and equal the saved values | PASS | 07 workings, D1 |
| A-CAL-06 | Recomputation | Formulas on sheet D2 recomputed and equal the saved values | PASS | 07 workings, D2 |
| A-CAL-07 | Recomputation | Formulas on sheet Costing PNL recomputed and equal the saved values | PASS | 07 workings, Costing PNL |
| A-CAL-08 | Recomputation | Division MIS totals (cost of sales and margin) recomputed | PASS | 03_division_mis_totals.csv |
| A-CAL-09 | Recomputation | Division margin in Summary 1718 (rows 118-124) equals the division MIS margin | PASS | Summary 1718 C118:C124 |
| A-D1-01 | Part D1 | Rebuilt Part D1 sales, cost of sales and margin equal the annexure | PASS | 04b_comparison_with_annexure_d1.csv |
| A-D1-02 | Part D1 | Sum of rebuilt product margins equals Part D1 total margin | PASS | Part D1 F104 |
| A-D1-03 | Part D1 | Part D1 total sales equals Part A4 total net operational revenue | PASS | Part D1 D104 vs D105 |
| A-D1-04 | Part D1 | Part D1 total margin equals Part D2 audited cost profit | PASS | Part D1 F105 vs D2 D9 |
| A-D1-05 | Part D1 | Part D1 margin equals the B2-MIS product cost statement margin (column J check) | REVIEW | 04c_comparison_d1_with_b2_mis.csv |
| A-D1-06 | Part D1 | Part D1 cost of sales formulas multiplied by zero | REVIEW | Part D1 column E |
| A-D1-07 | Part D1 | Serial numbers in Part D1 are unique | INFO | Part D1 column A |
| A-D2-01 | Part D2 | Financial profit rebuilt from D2 lines equals Part D2 financial profit | PASS | Part D2 D48 |
| A-D2-02 | Part D2 | Part D2 control check is zero | REVIEW | Part D2 D51 |
| A-D2-03 | Part D2 | Costing PNL profit before tax equals Part D2 financial profit | PASS | Costing PNL D7 vs D2 D48 |
| A-D2-04 | Part D2 | Cost audit report PDF audited cost profit equals Part D2 | PASS | 08 PDF page 303 vs D2 D9 |
| A-D2-05 | Part D2 | Cost audit report PDF unaudited cost profit equals Part D2 | PASS | 08 PDF page 303 vs D2 D10 |
| A-D2-06 | Part D2 | Cost audit report PDF financial profit equals Part D2 | PASS | 08 PDF page 303 vs D2 D48 |
| A-D2-07 | Part D2 | SAP TB 'Profit & Loss for the Year' (119000-CURRENT) equals Part D2 financial profit | REVIEW | 01 SAP TB vs D2 D48 |
| A-D2-08 | Part D2 | SAP TB balances to zero | PASS | 01 SAP TB column D |
| A-IN-01 | Inputs | Excise duty payable | PASS | 03 tax reco F18 vs D6 D22 |
| A-IN-02 | Inputs | Excise duty paid | PASS | 03 tax reco F26 vs D6 D30 |
| A-IN-03 | Inputs | Excise duty recovered | REVIEW | 03 tax reco F27 vs D6 D31 |
| A-IN-04 | Inputs | Service tax payable | PASS | 03 tax reco G18 vs D6 E22 |
| A-IN-05 | Inputs | VAT/CST payable | PASS | 03 tax reco I18 vs D6 G22 |
| A-IN-06 | Inputs | IGST paid | PASS | 03 tax reco J26 vs D6 J30 |
| A-IN-07 | Inputs | CGST paid | PASS | 03 tax reco K26 vs D6 K30 |
| A-IN-08 | Inputs | SGST paid | PASS | 03 tax reco L26 vs D6 L30 |
| A-IN-09 | Inputs | Assessable value before GST | PASS | 03 tax reco D13 vs A4 F118 turnover as per excise |
| A-IN-10 | Inputs | Excise duty in D3 value addition | PASS | D6 D31 recovered vs D3 C11 |
| A-IN-11 | Inputs | Finance cost for the year (lakhs) | PASS | 02 finance cost AF5 vs Costing PNL D1230 |
| A-IN-12 | Inputs | Finance cost, sum of 12 months (lakhs) | PASS | 02 finance cost monthly columns vs 02 finance cost AF5 |
| A-IN-13 | Inputs | Finance cost distributed in D3 | PASS | 02 finance cost AF5 x 10^5 vs D3 C33 |
| A-IN-14 | Inputs | Equity share capital: standalone balance sheet (Rs crore x 10^7) equals Part D4 within rounding of Rs 1 lakh | PASS | 01 BS BJ43 vs D4 D9 |
| A-IN-15 | Inputs | Other equity: standalone balance sheet (Rs crore x 10^7) equals Part D4 within rounding of Rs 1 lakh | PASS | 01 BS BJ44 vs D4 D10 |
| A-IN-16 | Inputs | Long term borrowings: standalone balance sheet (Rs crore x 10^7) equals Part D4 within rounding of Rs 1 lakh | PASS | 01 BS BJ53 vs D4 D11 |
| A-IN-17 | Inputs | Current assets: standalone balance sheet (Rs crore x 10^7) equals Part D4 within rounding of Rs 1 lakh | PASS | 01 BS BJ36 vs D4 D14 |
| A-IN-18 | Inputs | Current liabilities: standalone balance sheet (Rs crore x 10^7) equals Part D4 within rounding of Rs 1 lakh | PASS | 01 BS BJ73 vs D4 D15 |
| A-IN-19 | Inputs | Net worth / total equity: standalone balance sheet (Rs crore x 10^7) equals Part D4 within rounding of Rs 1 lakh | PASS | 01 BS BJ46 vs D4 D18 |
| A-IN-20 | Inputs | Balance sheet balances | PASS | 01 BS BJ38 total assets vs 01 BS BJ75 total equity and liabilities |
| A-QTY-01 | Inputs | CETA quantity total, Denim (fabrics merged) | PASS | 04 sum B3:B18 vs 04 B39 |
| A-QTY-02 | Inputs | Produced quantity, Denim (fabrics merged) | PASS | 04 B41 vs 07 Denim-(MIS)!BF1 |
| A-QTY-03 | Inputs | CETA quantity total, Intex | PASS | 04 sum E3:E12 vs 04 E39 |
| A-QTY-04 | Inputs | Produced quantity, Intex | PASS | 04 E41 vs 07 Intex-(MIS)!V1 |
| A-QTY-05 | Inputs | CETA quantity total, Denim (yarn merged) | PASS | 04 sum H3:H5 vs 04 H39 |
| A-QTY-06 | Inputs | Produced quantity, Denim (yarn merged) | PASS | 04 H41 vs 07 Denim-(MIS)!BE1 |
| A-QTY-07 | Inputs | CETA quantity total, Cotspin | PASS | 04 sum K3:K5 vs 04 K39 |
| A-QTY-08 | Inputs | Produced quantity, Cotspin | PASS | 04 K41 vs 07 Cotspin-(MIS)!AH1 |
| A-QTY-09 | Inputs | CETA quantity total, Shirting | PASS | 04 sum N3:N38 vs 04 N39 |
| A-QTY-10 | Inputs | Produced quantity, Shirting | PASS | 04 N41 vs 07 Shirting-(MIS)!CE1 |
| A-YR-01 | Year labels | CETA wise Summary-1718 and Summary 1718 headers say 'Arvind Ltd. 2016-17' | REVIEW | CETA wise Summary-1718 A1, Summary 1718 A1 |
| A-YR-02 | Year labels | Finance cost input column E4 is headed "Upto May'16" | REVIEW | 02 finance cost E4 |
| A-YR-03 | Year labels | Hidden sheet B2 production row is labelled 2016-17 | REVIEW | B2 B15 |
| A-ID-01 | Identity | Membership number agrees between policy A2 and CRA-3 | PASS | A2 C37, CRA-3 |
| A-ID-02 | Identity | CRA-3, policy and cost audit report are for 2017-18 | PASS | CRA-3, A1 B2 |
| A-ID-03 | Identity | Signing dates: CRA-3 dated, policy board approval | INFO | CRA-3, A1 C57 |
| A-ID-04 | Identity | Cost audit report PDF page count | INFO | 08 PDF |
