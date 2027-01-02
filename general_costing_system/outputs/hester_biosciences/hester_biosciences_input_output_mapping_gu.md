# હેસ્ટર બાયોસાયન્સિસ લિમિટેડ, અમદાવાદ — ઇનપુટ અને આઉટપુટ Mapping

**CMAની તપાસ માટેનો મુસદ્દો. સહી કરેલો, ફાઇલ કરેલો કે મોકલેલો નથી.**

વર્ષ અને તારીખ: જોડાણ, નીતિ, CRA-3, કાર્યપત્રકનાં જોડાણ પત્રક અને વાર્ષિક અહેવાલ 2017-18 કહે છે, અને વિભાગનાં પત્રકો 01-04-17 થી 31-03-18નાં છે. પણ CRA-3 પર 28th day of July, 2017 છે, અને Part A1ની બોર્ડ મંજૂરી, Part A2ની સહી અને Part D6 પર 28-07-2017 છે, જે તે વર્ષ 31 માર્ચ 2018ના રોજ પૂરું થયું તે પહેલાંની છે. વાર્ષિક અહેવાલ પર 14 May 2018ની સહી છે. PART-B2- Liveના જોડાયેલા એન્ટિજેન ભાગમાં 2014-15 અને 2015-16 પણ છે, અને વર્કબુક 2016-17ના ફોલ્ડર સાથે જોડાયેલી છે. 2016-17 લખેલા અગાઉના વર્ષના કૉલમ સરખામણી માટે છે. કોઈ તારીખ બદલી નથી. REVIEW H-YR-01 અને H-YR-02 જુઓ.

ઉદ્યોગ: પશુ રસી અને બાયોલોજિકલ્સ. પદ્ધતિ: `animal_vaccine_process_costing`.

## 1. મળેલી ફાઇલો

નકલો `companies/hester_biosciences/data/company_source/`માં છે, સાથે `SHA256SUMS`. 9 નકલ મળે છે.

| નં. | ફાઇલ | ભૂમિકા | શું છે |
|---|---|---|---|
| 01 | 01_input_division_financials_lah.pdf | ઇનપુટ | LAH વિભાગનાં નાણાકીય પત્રકો, સમય 01-04-17 થી 31-03-18, 10 પાનાં. Business Division: LAH. |
| 02 | 02_input_division_financials_backyard.pdf | ઇનપુટ | BACKYARD વિભાગનાં નાણાકીય પત્રકો, સમય 01-04-17 થી 31-03-18, 10 પાનાં. Business Division: BACKYARD. |
| 03 | 03_input_annual_report_2017_18.pdf | ઇનપુટ | 31મો વાર્ષિક અહેવાલ 2017-18, 172 પાનાં. સ્ટેન્ડઅલોન કુલ આવક 1,371,297,931; કર પહેલાંનો નફો 437,073,045. સહી 14 May 2018. |
| 04 | 04_input_income_reconciliation_17_18.xlsx | ઇનપુટ | Working, Income Reconciliation for 17-18. Control Sheet આવક 1,369,298,977.38486; વાર્ષિક અહેવાલ આવક 1,371,297,931. |
| 05 | 05_input_company_financials_all_divisions.pdf | ઇનપુટ | આખી કંપનીનાં નાણાકીય પત્રકો, સમય 01-04-17 થી 31-03-18, 10 પાનાં. પાના 1 પર વિભાગનું નામ નથી. તેનો કુલ Poultry + LAH + Backyard જેટલો છે, તેથી આ આખી કંપનીનું પત્રક છે. |
| 06 | 06_input_division_financials_poultry.pdf | ઇનપુટ | POULTRY વિભાગનાં નાણાકીય પત્રકો, સમય 01-04-17 થી 31-03-18, 10 પાનાં. Business Division: POULTRY. |
| 07 | 07_output_annexure_a1_a2_a3_policy.xlsx | આઉટપુટ | જોડાણ Part A1, A2, A3 પડતર હિસાબની નીતિ. HESTER BIOSCIENCES LIMITED, For the Year 2017-18. |
| 08 | 08_output_cra3.doc | આઉટપુટ | CRA-3 પડતર ઓડિટ રિપોર્ટ, pharmaceutical products, વર્ષ 2017-18, Kiran J. Mehta & Co. તારીખ 28th day of July, 2017. |
| 09 | 09_output_workings_and_annexure.xlsx | આઉટપુટ | કાર્યપત્રક અને જોડાણ, 28 પત્રક: Sales, New Master File, Poultry, LAH, Backyard, Total Stock & Sales of Hester, Transfer In-Out & Damages, Stock of FG Product Wise, Not Considered GL, Salary & Wage LAH GL, Salary & Wage Poultry GL 410500, Control Sheet, Cost-Sheet, Working, Part A4, Part B1, Part B2-Antigen, Part B2-Inactivated Vaccine, PART-B2- Live, Part B2-Feed Add., Part C, Part D1 થી D6, Utility Working. |

## 2. ડેટા કેવી રીતે ભરવો અને પરિણામ કેવી રીતે મેળવવું

1. સ્ત્રોત ફાઇલો ઉપરનાં નામ સાથે `companies/hester_biosciences/data/company_source/`માં મૂકો. ફાઇલ બદલાય તો `SHA256SUMS` અપડેટ કરો (`sha256sum *.xlsx *.pdf *.doc > SHA256SUMS`).
2. પત્રકનું નામ કે ખાનું ખસે તો `companies/hester_biosciences/mapping.json`માં બદલો. તેમાં ફાઇલનાં નામ, પત્રકનાં નામ, ઉત્પાદન પત્રક, Control કૉલમ અને પંક્તિ, Cost-Sheet મેળવણીનાં ખાનાં, Part D1 અને D2નાં ખાનાં અને આવક મેળવણીનાં ખાનાં છે.
3. ચલાવો:

```bash
cd /workspace/costing-system-general
python3 run.py --company hester_biosciences
```

4. પરિણામ `outputs/hester_biosciences/`માં જુઓ. મુસદ્દા રિપોર્ટ, review યાદી, mapping, flow અને workflow ચિત્ર ત્યાં છે.

## 3. ઇનપુટ અને તે ક્યાં વપરાય છે

| ઇનપુટ | શેના માટે |
|---|---|
| 01 LAH, 02 Backyard, 06 Poultry | વિભાગની આવક, ખર્ચ અને કર પહેલાંનો નફો, Control Sheetના વિભાગ કૉલમ સાથે સરખામણી |
| 05 આખી કંપની | ત્રણ વિભાગનો સરવાળો કંપની જેટલો છે તેની તપાસ |
| 03 વાર્ષિક અહેવાલ | કર પહેલાંનો નફો અને કુલ આવક, Control Sheet, Part A4 અને આવક મેળવણી સાથે સરખામણી |
| 04 આવક મેળવણી | Control Sheetની આવક સામે વાર્ષિક અહેવાલની આવક |
| 09 કાર્યપત્રક (આઉટપુટ વર્કબુકની અંદર) | Control Sheet, Working, Cost-Sheet અને વિભાગ પત્રક ઉત્પાદન પડતર પત્રકનો સ્ત્રોત છે |

## 4. કાર્યપત્રક અને જોડાણ વર્કબુક (09)નાં પત્રક

| પત્રક | ઉપયોગ |
|---|---|
| Sales | સ્ટોક અને વેચાણનાં કાર્યપત્રકો વાપરે તેવું વેચાણ રજિસ્ટર. |
| New Master File | વિભાગના ટ્રાયલ બેલેન્સનું જૂથ બનાવતી GL માસ્ટર ફાઇલ. |
| Poultry / LAH / Backyard | વિભાગનાં ટ્રાયલ બેલેન્સ પત્રક. દરેકમાં New Master File સાથે મળતો control કૉલમ છે. |
| Total Stock & Sales of Hester | કંપનીના સ્ટોક અને વેચાણનો સારાંશ. |
| Transfer In-Out & Damages | ટ્રાન્સફર અને બગડેલો કે મુદત વીતેલો સ્ટોક. |
| Stock of FG Product Wise | ઉત્પાદન પ્રમાણે તૈયાર માલનો સ્ટોક. |
| Not Considered GL | પડતરમાં ન લેવાતી બાબતો. |
| Salary & Wage LAH GL / Salary & Wage Poultry GL 410500 | LAH અને Poultryના પગાર અને મજૂરીની વિગત. |
| Control Sheet | દરેક GLની વિભાગ પ્રમાણે વહેંચણી: Poultry, LAH, Backyard, ન ગણેલું, વેપાર અને ઉત્પાદન કૉલમ. કર પહેલાંનો નફો પંક્તિ 398. |
| Cost-Sheet | પડતર પત્રક અને પડતરના નફાથી નાણાકીય નફા સુધીની મેળવણી (N76). |
| Working | જથ્થો, યુટિલિટી, નુકસાન અને ઉત્પાદન પડતરનું કાર્યપત્રક. |
| Utility Working | વીજળી, ડીઝલ, બોઇલર અને પાણીની તૈયાર અને અર્ધ તૈયાર Inactivated, Live અને lact FD વચ્ચે વહેંચણી. |
| Part A4 | ઉત્પાદનોની જથ્થા અને કિંમતની વિગત; નાણાકીય હિસાબ પ્રમાણે કુલ આવક. |
| Part B1 | જથ્થાની માહિતી, ક્ષમતા ડોઝમાં. |
| Part B2-Antigen | નિષ્ક્રિય રસી માટેના એન્ટિજેનનું પડતર પત્રક. |
| Part B2-Inactivated Vaccine | નિષ્ક્રિય રસીનું પડતર પત્રક. |
| PART-B2- Live | જીવંત રસીનું પડતર પત્રક. 40 સૂત્ર 2016-17ની જોડાયેલી વર્કબુક તરફ જાય છે. |
| Part B2-Feed Add. | ફીડ એડિટિવ (મરઘાં પોષણ)નું પડતર પત્રક, cost auditની બહાર. |
| Part C | સેવા ક્ષેત્ર. શૂન્ય: કંપની ફક્ત ઉત્પાદન એકમ છે. |
| Part D1 | ઉત્પાદન અને સેવાનો નફો, ઓડિટ હેઠળનાં ઉત્પાદનો. |
| Part D2 | પડતર અને નાણાકીય હિસાબ વચ્ચે નફાની મેળવણી. |
| Part D3 | મૂલ્ય વૃદ્ધિ અને કમાણીની વહેંચણી. |
| Part D4 | નાણાકીય સ્થિતિ અને ગુણોત્તર વિશ્લેષણ. |
| Part D5 | સંબંધિત પક્ષો સાથેના વ્યવહારો. |
| Part D6 | પરોક્ષ કરની મેળવણી. |

## 5. આઉટપુટ અને પરિણામ

| ઉત્પાદન | ઓડિટ હેઠળ | વેચાયેલો જથ્થો | ચોખ્ખું વેચાણ (રૂ.) | વેચાણની પડતર (રૂ.) | માર્જિન (રૂ.) | વેચાણના %માં માર્જિન |
|---|---|---:|---:|---:|---:|---:|
| Antigen for Inactivated Vaccines | હા | 200.00 | 17,31,110.00 | 13,80,795.33 | 3,50,314.67 | 20.24 |
| Inactivated Vaccines | હા | 5,69,293.00 | 75,98,44,246.18 | 48,41,65,278.29 | 27,56,78,967.89 | 36.28 |
| Live Vaccines | હા | 32,43,450.00 | 36,79,78,665.86 | 28,93,97,081.43 | 7,85,81,584.43 | 21.35 |
| Feed Additives (Poultry Nutrition) | ના | 1,000.00 | 21,200.00 | 1,34,103.38 | -1,12,903.38 | -532.56 |

| બાબત | રૂ. | સ્ત્રોત |
|---|---:|---|
| પડતરનો નફો: ઓડિટ હેઠળનાં ઉત્પાદનો (એન્ટિજેન + નિષ્ક્રિય + જીવંત) | 35,46,10,867.00 | Part D2 D9 |
| ઓડિટ બહારનું ઉત્પાદન (ફીડ એડિટિવ) | -1,12,903.38 | Part D2 D10 |
| પડતરનો નફો, ઓડિટ હેઠળ + બહાર | 35,44,97,963.62 | Cost-Sheet M45 |
| Cost-Sheet પર ફરી ગણેલો નાણાકીય નફો | 43,70,73,045.10 | Cost-Sheet N76 |
| નાણાકીય નફો, Part D2 | 43,70,73,045.26 | Part D2 D37 |
| Part D2ની મેળવણીની તપાસ | -0.15 | Part D2 D38 |
| Control Sheet પર કર પહેલાંનો નફો | 43,70,73,045.13 | Control Sheet H398 |
| Control Sheet પર P&L પ્રમાણે નફો | 43,70,73,045.13 | Control Sheet H399 |
| Control P&L સામે Cost-Sheetની તપાસ | 0.03 | Cost-Sheet N77 |
| વાર્ષિક અહેવાલમાં કર પહેલાંનો નફો | 43,70,73,045.00 | 03 annual report |
| આખી કંપનીના વિભાગીય પત્રકમાં કર પહેલાંનો નફો | 43,70,72,047.14 | 05 company PDF |

## 6. સિસ્ટમે બનાવેલી ફાઇલો

| ફાઇલ | વિગત |
|---|---|
| 01_source_files.csv | સ્ત્રોત ફાઇલ અને ચેકસમનું પરિણામ. |
| 02_control_sheet_division_allocation.csv | વર્કબુકમાંથી વાંચેલી Control Sheet વહેંચણી. |
| 02b_control_checks.csv | Control Sheetની વહેંચણીની તપાસ. |
| 03_division_financials_from_pdfs.csv | ચાર વિભાગ/કંપની PDFમાંથી વાંચેલા આંકડા. |
| 04_product_cost_statements_rebuilt.csv | સૂત્ર અનુસરીને ફરી બનાવેલાં ઉત્પાદન પડતર પત્રક. |
| 04b_comparison_with_annexure_b2.csv | ફરી બનાવેલ Part B2ની સાચવેલા જોડાણ સાથે સરખામણી. |
| 04c_comparison_annexure_d1_d2_a4_b1.csv | Part D1, D2, A4 અને B1નાં સૂત્ર ફરી ગણેલાં. |
| 05_product_margins.csv | ઉત્પાદન માર્જિન. |
| 06_reconciliation.csv | પડતરના નફાથી નાણાકીય નફો. |
| 06b_cost_sheet_reconciliation_items.csv | Cost-Sheetની મેળવણીની બાબતો. |
| 07_rule_results.csv | કંપનીના નિયમોનાં પરિણામ. |
| 07b_error_cells.csv | Excelની ભૂલવાળાં ખાનાં. |
| 07c_year_labels.csv | મળેલાં વર્ષ અને તારીખનાં લખાણ. |
| 08_costing_result.json | પૂરું પરિણામ. |
| 09_draft_report_en.md / 09_draft_report_gu.md | મુસદ્દા રિપોર્ટ. |
| 10_cma_review_list_en.md / 10_cma_review_list_gu.md | CMA review યાદી. |
| 11_input_output_mapping*.md / .txt | Mapping, ટૂંકું અને પૂરું, અંગ્રેજી અને ગુજરાતી. |
| hester_biosciences_flow_en.md / _gu.md | કામનો flow. |
| hester_biosciences_costing_workflow.png | સમજૂતી સાથે workflow ચિત્ર. |

## 7. ખૂટતા ઇનપુટ

- જોડાયેલી વર્કબુક Hester Cost Control Sheet 2016-17.xlsx. PART-B2- Liveનાં 40 સૂત્ર ખાનાં તેના તરફ જાય છે.
- અલગ ટ્રાયલ બેલેન્સ કે ખાતાવહી. વિભાગનાં પત્રક Poultry, LAH અને Backyard કાર્યપત્રક વર્કબુકની અંદર છે.
- એક્સાઇઝ / GST રિટર્ન.
- ઉત્પાદન અને બેચના રેકોર્ડ, અને lot પ્રમાણે ઈંડાંના રેકોર્ડ.

53 નિયમ: PASS 33, FAIL 0, REVIEW 14, INFO 6.
