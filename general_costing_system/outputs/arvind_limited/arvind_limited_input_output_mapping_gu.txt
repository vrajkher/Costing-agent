# અરવિંદ લિમિટેડ, નરોડા રોડ, અમદાવાદ — ઇનપુટ અને આઉટપુટ Mapping

**CMAની તપાસ માટેનો મુસદ્દો. સહી, ફાઇલ કે મોકલેલ નથી.**

વર્ષ: જોડાણનાં પત્રકો, નીતિ A1-A3, CRA-3 અને કોસ્ટ ઓડિટ રિપોર્ટ 2017-18 (01-04-2017 થી 31-03-2018) કહે છે. CETA wise Summary-1718 અને Summary 1718 પત્રક પર 'Arvind Ltd. 2016-17' લખેલું છે, અને finance cost ઇનપુટમાં "Upto May'16" ખાનું છે. Review યાદી જુઓ. Agentએ વર્ષનો કોઈ ફેરફાર ઉકેલ્યો નથી.

ઉદ્યોગ: કાપડ. પદ્ધતિ: `textile_division_process_costing`.

## 1. મળેલી ફાઇલો

નકલો `companies/arvind_limited/data/company_source/`માં છે, સાથે `SHA256SUMS`. 9 નકલ મળે છે.

| નં. | ફાઇલ | ભૂમિકા | શું છે |
|---|---|---|---|
| 01 | 01_input_standalone_fs_balance_sheet_sap_tb.xlsx | ઇનપુટ | અરવિંદ લિમિટેડનાં સ્ટેન્ડઅલોન નાણાકીય પત્રક: 31 માર્ચ 2018નું બેલેન્સ શીટ (₹ કરોડ, વિભાગ પ્રમાણે), Review Sheet, INDAS GROUPING, SAP TB. |
| 02 | 02_input_finance_cost_divisionwise_monthly.xlsx | ઇનપુટ | વિભાગ પ્રમાણે finance cost, માસિક પત્રક એપ્રિલ 2017 થી માર્ચ 2018 (₹ લાખ). |
| 03 | 03_input_reconciliation_of_indirect_taxes.xlsx | ઇનપુટ | પરોક્ષ કરની મેળવણી, આખી કંપની માટે. |
| 04 | 04_input_denim_intex_ceta_quantities.xlsx | ઇનપુટ | Denim / Intex / Cotspin / Shirtingના CETA જથ્થા, બીજા CETA સાથે ભેળવેલા. |
| 05 | 05_output_annexure_a1_a2_a3_policy.xls | આઉટપુટ | જોડાણ Part A1 સામાન્ય માહિતી, A2 કોસ્ટ ઓડિટરની વિગત, A3 પડતર હિસાબની નીતિ, વર્ષ 2017-18. |
| 05b | 05b_output_annexure_a1_a2_a3_policy_converted.xlsx | આઉટપુટ (રૂપાંતરિત નકલ) | એ જ નીતિ વર્કબુક LibreOfficeથી .xlsxમાં રૂપાંતરિત, વાંચવા માટે. |
| 06 | 06_output_cra3.docx | આઉટપુટ | કિરણ જે. મહેતા એન્ડ કું.નું CRA-3, Textiles and Engineering Products, વર્ષ 2017-18, તારીખ 6 ઓગસ્ટ 2018. |
| 07 | 07_output_workings_and_annexure.xlsx | આઉટપુટ | કાર્યપત્રક અને જોડાણ, 24 પત્રક: B2 (છુપાયેલું), CETA wise Summary-1718, A4, B1, B2-MIS, C, D1, D2, Sheet1 (છુપાયેલું), D3, D4, D5, D6, Costing PNL, Summary 1718, સાત વિભાગનાં MIS પત્રક, Inter Trans., Captive. |
| 08 | 08_output_cost_audit_report_xbrl.pdf | આઉટપુટ | કોસ્ટ ઓડિટ રિપોર્ટ, 314 પાનાં, 01/04/2017 થી 31/03/2018, CIN L17119GJ1931PLC000093. |

## 2. ડેટા કેવી રીતે ભરવો અને પરિણામ કેવી રીતે મેળવવું

1. સ્ત્રોત ફાઇલો ઉપરનાં નામ સાથે `companies/arvind_limited/data/company_source/`માં મૂકો. ફાઇલ બદલાય તો `SHA256SUMS` અપડેટ કરો (`sha256sum * > SHA256SUMS`). .xls નીતિ તેની રૂપાંતરિત .xlsx નકલ (LibreOffice) દ્વારા વંચાય છે.
2. પત્રકનું નામ કે ખાનું ખસે તો `companies/arvind_limited/mapping.json`માં બદલો. તેમાં ફાઇલનાં નામ, પત્રકનાં નામ, Part D1ની હરોળ 11 થી 103 અને કુલ હરોળ 104, Part D2નાં ખાનાં D9, D10, D39, D48, D49 અને D51, અને ₹1ની મર્યાદા છે.
3. ચલાવો:

```bash
cd /workspace/costing-system-general
python3 run.py --company arvind_limited
```

4. પરિણામ `outputs/arvind_limited/`માં જુઓ: ફરી બનાવેલું costing, સરખામણી, મેળવણી, ઇનપુટ તપાસ, નિયમનાં પરિણામ અને `08_costing_result.json`.
5. મુસદ્દા રિપોર્ટ, CMA review યાદી, mapping, flow અને workflow ચિત્ર તેની સાથે, અંગ્રેજી અને ગુજરાતીમાં, `/workspace/arvind-work/docs.py` અને `docs2.py`થી લખાય છે.

## 3. ઇનપુટ અને તે ક્યાં વપરાય છે

| ઇનપુટ | ક્યાં વપરાય છે |
|---|---|
| 01 સ્ટેન્ડઅલોન FS, બેલેન્સ શીટ, SAP TB | બેલેન્સ શીટના આંકડા Part D4 સાથે; બેલેન્સ શીટ સરભર છે કે નહીં; SAP TB 119000-CURRENT 'Profit & Loss for the Year' Part D2ના નાણાકીય નફા સાથે. |
| 02 વિભાગ પ્રમાણે માસિક finance cost | વર્ષનું કુલ AF5, Costing PNL D1230 અને 12 મહિનાના સરવાળા સાથે; AF5 x 10^5 Part D3 C33 સાથે. |
| 03 પરોક્ષ કરની મેળવણી | એક્સાઇઝ, સર્વિસ ટેક્સ, VAT/CST, IGST, CGST, SGST અને assessable value Part D6 અને Part A4 સાથે. |
| 04 Denim / Intex CETA જથ્થા | CETA જથ્થાનાં કુલ અને ઉત્પાદન જથ્થા ઇનપુટનાં કુલ અને વિભાગનાં MIS પત્રક સાથે (Denim BF1/BE1, Intex V1, Cotspin AH1, Shirting CE1). |

## 4. આઉટપુટ વર્કબુકની અંદર કાર્યપત્રકનો પ્રવાહ

| પગલું | પત્રક | શું કરે છે |
|---|---|---|
| 1 | Ankur, Denim, Shirting, TP, Intex, BW, Cotspin -(MIS) | વિભાગનાં પડતર પત્રક: માલ, રૂપાંતર, ઉત્પાદનની પડતર, વેચાણની પડતર, ચોખ્ખું વેચાણ, માર્જિન (કૉલમ C, હરોળ 91; Bottom Weightમાં C92 પણ). |
| 2 | Inter Trans., Captive | આંતર-વિભાગ તબદીલી અને સ્વ-વપરાશ. |
| 3 | Summary 1718 | ઉત્પાદન પ્રમાણે સારાંશ; હરોળ 118 થી 124માં વિભાગ માર્જિન, કુલ C125. |
| 4 | CETA wise Summary-1718 | CETA પ્રમાણે સારાંશ; ઓડિટ હેઠળનો નફો C95, ઓડિટ બહારનો C96, સ્ટોક મૂલ્યાંકન C105 અને C107. |
| 5 | B2-MIS, B2 (છુપાયેલું) | ઉત્પાદન પ્રમાણે Part B પડતર પત્રક. |
| 6 | A4, B1 | ઉત્પાદનની વિગત અને જથ્થાની માહિતી. |
| 7 | D1 | ઓડિટ હેઠળનાં ઉત્પાદનની નફાકારકતા, હરોળ 11 થી 103, કુલ હરોળ 104. |
| 8 | Costing PNL | કોસ્ટિંગ નફા-નુકસાન, લાખમાં; PBT D7. |
| 9 | D2 | પડતરના નફાથી નાણાકીય નફા સુધીની મેળવણી. |
| 10 | D3, D4, D5, D6 | મૂલ્ય વૃદ્ધિ, નાણાકીય સ્થિતિ, સંબંધિત પક્ષના વ્યવહાર, પરોક્ષ કર. |
| 11 | C | Part C, સેવા ક્ષેત્ર; CRA-3 કહે છે કે કંપની ફક્ત ઉત્પાદન એકમ છે. |

## 5. આઉટપુટ પરિણામ

| પરિણામ | ₹ | સ્ત્રોત |
|---|---:|---|
| ઓડિટ હેઠળનો પડતર નફો | 1,85,12,06,490.14 | Part D2 D9 = Part D1 F104 |
| ઓડિટ બહારનો પડતર નફો | 40,14,16,311.80 | Part D2 D10 |
| પડતરનો નફો, ઓડિટ હેઠળ + બહાર | 2,25,26,22,801.94 | D2 D9 + D10 |
| ફરી ગણેલો નાણાકીય નફો | 2,91,61,29,348.09 | Part D2ની પંક્તિઓ, = D48 |
| Part D2ની control તપાસ | -0.03 | Part D2 D51 |
| કોસ્ટ ઓડિટ રિપોર્ટ PDFનો નાણાકીય નફો | 2,91,61,29,348.00 | 08 PDF પાનું 303 |
| SAP TBનો વર્ષનો નફો, નિશાની ઉલટાવેલી | 2,50,04,29,348.12 | 01 SAP TB |

## 6. સિસ્ટમે બનાવેલી ફાઇલો

| ફાઇલ | વિગત |
|---|---|
| 01_source_files.csv | સ્ત્રોત ફાઇલો અને checksumનું પરિણામ. |
| 02_formula_recomputation.csv | દરેક સૂત્ર ફરી ગણીને સાચવેલા આંકડા સાથે સરખાવ્યું. |
| 02b_formula_recomputation_by_sheet.csv | પત્રક પ્રમાણે સૂત્રની ફરી ગણતરી. |
| 03_division_mis_totals.csv | વિભાગનાં MIS કુલ અને Summary 1718 માર્જિન. |
| 04_product_profitability_rebuilt.csv | સૂત્રો અનુસરીને ફરી બનાવેલું Part D1. |
| 04b_comparison_with_annexure_d1.csv | ફરી બનાવેલું Part D1 સાચવેલા જોડાણ સાથે. |
| 04c_comparison_d1_with_b2_mis.csv | Part D1 B2-MIS સાથે. |
| 05_reconciliation.csv | પડતરના નફાથી નાણાકીય નફો. |
| 06_input_checks.csv | ઇનપુટ જોડાણ સાથે. |
| 06b_ceta_quantities_merged.csv | ઇનપુટના CETA જથ્થા. |
| 07_rule_results.csv | કંપનીના નિયમોનાં પરિણામ. |
| 07b_error_cells.csv | Excelની ભૂલવાળાં ખાનાં. |
| 07c_year_labels.csv | મળેલાં વર્ષનાં લખાણ. |
| 08_costing_result.json | પૂરું પરિણામ. |
| 09_draft_report_en.md / 09_draft_report_gu.md | મુસદ્દા રિપોર્ટ. |
| 10_cma_review_list_en.md / 10_cma_review_list_gu.md | CMA review યાદી. |
| 11_input_output_mapping*.md / .txt | Mapping, ટૂંકું અને પૂરું. |
| arvind_limited_flow_en.md / _gu.md | કામનો પ્રવાહ. |
| arvind_limited_costing_workflow.png | સમજૂતી સાથે workflow ચિત્ર. |

## 7. ખૂટતા ઇનપુટ

- જોડાયેલી વર્કબુક Arvind Costing- 2016-17- (23-9-17) Final.xlsx અને બે જૂની જોડાયેલી ફાઇલો
- 2017-18નું સ્ટેન્ડઅલોન નફા-નુકસાન પત્રક
- 2017-18નો વાર્ષિક અહેવાલ
- એક્સાઇઝ / GST રિટર્ન
- યુનિટ અને ઉત્પાદન પ્રમાણેનાં પડતર પત્રક

67 નિયમ: PASS 50, FAIL 0, REVIEW 13, INFO 4.

- Part D2નાં ખાનાં D અને E બંને પર "2017-18 (Rs)" લખેલું છે (D7 અને E7). આ મુસદ્દામાં ખાનું D ચાલુ વર્ષ તરીકે લીધું છે: ઓડિટ હેઠળનો પડતર નફો D9 1,851,206,490.14, ઓડિટ બહારનો D10 401,416,311.80, નાણાકીય નફો D48 2,916,129,348.09. આ આંકડા કોસ્ટ ઓડિટ રિપોર્ટ PDFનાં પાના 303 પર 01/04/2017 થી 31/03/2018 સાથે મળે છે. ખાનું E અલગ છે: ઓડિટ હેઠળનો E9 3,970,698,039.51 (Part D1 I104), ઓડિટ બહારનો E10 -1,934,312,122, નાણાકીય નફો E48 3,826,369,017.16. કોસ્ટ ઓડિટ રિપોર્ટ PDFનાં પાના 303 પર ખાના Eના આ આંકડા 01/04/2016 થી 31/03/2017 હેઠળ છે. વર્કબુકમાં E7 પર હજુ 2017-18 લખેલું છે. વર્ષનો આ ફેરફાર CMAની તપાસ માટે રાખ્યો છે. ખાનું E 2017-18ના પડતર નફા તરીકે લીધું નથી.
