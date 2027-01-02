# CMA review યાદી — અરવિંદ લિમિટેડ (મુસદ્દો)

**CMAની તપાસ માટેનો મુસદ્દો. સહી, ફાઇલ કે મોકલેલ નથી.**

તફાવત જેમ છે તેમ રાખ્યા છે. વર્ષનું કોઈ લખાણ બદલ્યું નથી.

67 નિયમ: PASS 50, FAIL 0, REVIEW 13, INFO 4.

## Review

| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલું | તફાવત | નોંધ | સ્ત્રોત |
|---|---|---|---|---|---|---|---|
| A-SRC-03 | REVIEW | વર્કબુકમાં Excelની ભૂલવાળાં ખાનાં (#REF!, #N/A, #DIV/0!, #NAME?, #VALUE!) | 0 | 2340 |  | 07 B2 #REF!: 96; 07 CETA wise Summary-1718 #NAME?: 3; 07 CETA wise Summary-1718 #REF!: 199; 07 CETA wise Summary-1718 #VALUE!: 1; 07 B1 #REF!: 28; 07 B2-MIS #REF!: 94; 07 B2-MIS #N/A: 171; 07 Costing PNL #REF!: 1; 07 Cotspin-(MIS) #DIV/0!: 14; 01 SAP TB #N/A: 1353; 02 FINANCE COST #N/A: 16; 02 M2M-3 #REF!: 18; 02 APRIL17 #REF!: 2; 02 MAY17 #REF!: 33; 02 JUNE17 #REF!: 33; 02 JULY17 #REF!: 35; 02 AUG17 #REF!: 35; 02 SEPT17 #REF!: 35; 02 OCT17 #REF!: 35; 02 NOV17 #REF!: 35; 02 DEC17 #REF!: 33; 02 JAN18 #REF!: 35; 02 MARCH18 #REF!: 35 | all workbooks |
| A-SRC-04 | REVIEW | કાર્યપત્રકમાં બહારની વર્કબુકની લિંક (લિંક થયેલી ફાઇલ મળી નથી) | 0 | 3 |  | file:///E:\Users\ashok%20shah\Downloads\Arvind%20Limited%20working%202011-2012\Users\Nikhil%20Shukla\Desktop\cost%20audit\1112\Raw%20Material\Raw%20Material%201112.xlsx; file:///E:\Users\ashok%20shah\Downloads\Arvind%20Limited%20working%202011-2012\Users\ashok%20shah\AppData\Local\Microsoft\Windows\Temporary%20Internet%20Files\Content.IE5\PFOP18DB\costing%20summary%20as%20per%20new%20format%20ankur.xls; /Arvind%20Limited/Arvind%20Costing-%20%202016-17-%20(23-9-17)%20Final.xlsx | 07 workings external links |
| A-SRC-06 | REVIEW | દરેક સૂત્ર ફરી ગણી શકાયું | 0 | 2 |  | CETA wise Summary-1718!AT2; CETA wise Summary-1718!AU2 | formula engine |
| A-CAL-01 | REVIEW | કાર્યપત્રકનું દરેક સૂત્ર સ્થિર ખાનાંથી ફરી ગણતાં સાચવેલા આંકડા જેટલું આવે છે (મર્યાદા ₹1) | 83773 | 83771 |  | error-text cells where the recomputed error differs from the saved error: CETA wise Summary-1718!AT3 recomputed Spinning-E? saved #NAME?, CETA wise Summary-1718!FT4 recomputed #REF! saved #VALUE! | 02_formula_recomputation.csv |
| A-CAL-03 | REVIEW | CETA wise Summary-1718 પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે | 12331 | 12329 |  | AT3 recomputed Spinning-E? saved #NAME?, FT4 recomputed #REF! saved #VALUE! | 07 workings, CETA wise Summary-1718 |
| A-D1-05 | REVIEW | Part D1નો માર્જિન B2-MIS ઉત્પાદન પડતર પત્રકના માર્જિન જેટલો છે (ખાનું J) | 74 | 72 |  | D1 હરોળ 14 CETA 52061100: 240116.94; D1 હરોળ 15 CETA 52062200: -2452.89 | 04c_comparison_d1_with_b2_mis.csv |
| A-D1-06 | REVIEW | Part D1માં વેચાણની પડતરનાં સૂત્રો શૂન્ય વડે ગુણેલાં છે | 0 | 2 |  | E14 CETA 52061100; E15 CETA 52062200; rows 100 and 101 show the same cost under CETA 53092990 and 53092910 | Part D1 column E |
| A-D2-02 | REVIEW | Part D2ની તપાસ શૂન્ય છે | 0.0 | -0.0282 | -0.0282 | Difference of a few paise is kept for CMA review. | Part D2 D51 |
| A-D2-07 | REVIEW | SAP TBનો 'Profit & Loss for the Year' (119000-CURRENT) Part D2ના નાણાકીય નફા જેટલો છે | 2916129348.0918 | 2500429348.12 | -415699999.9718 | The SAP TB balance is not described further in the given files. The difference is kept for CMA review. | 01 SAP TB vs D2 D48 |
| A-IN-03 | REVIEW | વસૂલ કરેલી એક્સાઇઝ ડ્યુટી | 44336355.0 | 25920737.0 | -18415618.0 | Input says recovered equals paid; D6 recovered is lower. | 03 tax reco F27 vs D6 D31 |
| A-YR-01 | REVIEW | CETA wise Summary-1718 અને Summary 1718 પર 'Arvind Ltd. 2016-17' લખેલું છે | 2017-18 | Arvind Ltd. 2016-17 / Arvind Ltd. 2016-17 |  | Sheet names say 1718. The header year conflicts and is kept for CMA review. | CETA wise Summary-1718 A1, Summary 1718 A1 |
| A-YR-02 | REVIEW | Finance cost ઇનપુટના E4 ખાના પર "Upto May'16" લખેલું છે | Upto May-17 | Upto May'16 |  | Other cumulative columns say 17 or 18. Kept for CMA review. | 02 finance cost E4 |
| A-YR-03 | REVIEW | છુપાયેલા B2 પત્રકની ઉત્પાદન હરોળ પર 2016-17 લખેલું છે | 2017-18 | 2016-17 |  | B2 is hidden; B2-MIS row 15 says 2017-18. | B2 B15 |

## તપાસ માટે રાખેલી બીજી બાબતો

- Bottom Weight: BW-(MIS) C91 માર્જિન 2,514,918,783.99 છે, જ્યારે C92 (Costing PNLમાંથી) 2,514,918,783.04 છે. Summary 1718 C122 C92 વાપરે છે, અને Summary 1718 T110 C91 વાપરે છે. તફાવત C93 -0.95 છે, ₹1ની અંદર, પણ બે ખાનાં અલગ છે. CMAની તપાસ માટે રાખ્યું છે.
- Part D1ની હરોળ 100 અને 101 પર હરોળ 14 અને 15 જેવાં જ ઉત્પાદન નામ છે, પણ CETA 53092990 અને 53092910 છે, જેને Part A4 cost auditની બહાર બતાવે છે (A4 હરોળ 100 અને 101, કૉલમ H 'No'). આ પડતર Part D1માં આવે કે નહીં તે CMAએ નક્કી કરવાનું છે.

## માહિતી

| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલું | તફાવત | નોંધ | સ્ત્રોત |
|---|---|---|---|---|---|---|---|
| A-SRC-05 | INFO | ઇનપુટ વર્કબુકમાં રહેલી બહારની લિંક (સાચવેલા આંકડા વપરાયા) |  | 39 |  | fs_tb: 38; finance_cost: 1 | input workbooks |
| A-D1-07 | INFO | Part D1ના ક્રમાંક અલગ અલગ છે |  | 2 |  | serial numbers repeated: [4, 5] | Part D1 column A |
| A-ID-03 | INFO | સહીની તારીખો: CRA-3 અને નીતિની બોર્ડ મંજૂરી | 06 -08-2018 | 6th day of August, 2018 |  |  | CRA-3, A1 C57 |
| A-ID-04 | INFO | કોસ્ટ ઓડિટ રિપોર્ટ PDFનાં પાનાં | 314 | 314 |  |  | 08 PDF |

## ખૂટતા ઇનપુટ

- જોડાયેલી વર્કબુક Arvind Costing- 2016-17- (23-9-17) Final.xlsx (બહારની લિંક [3], જે A4!I116 વાપરે છે) અને બે જૂની જોડાયેલી ફાઇલો (2011-12 raw material અને ankur costing summary)
- 2017-18નું સ્ટેન્ડઅલોન નફા-નુકસાન પત્રક (FS ઇનપુટમાં બેલેન્સ શીટ, review sheet, INDAS grouping અને SAP TB છે, પણ નફા-નુકસાન પત્રક નથી)
- 2017-18નો વાર્ષિક અહેવાલ
- પરોક્ષ કરની મેળવણીને ટેકો આપતાં એક્સાઇઝ / GST રિટર્ન
- કંપની પાસે રાખેલાં યુનિટ અને ઉત્પાદન પ્રમાણેનાં પડતર પત્રક (CRA-3 કહે છે કે તે કંપની પાસે છે)

- Part D2નાં ખાનાં D અને E બંને પર "2017-18 (Rs)" લખેલું છે (D7 અને E7). આ મુસદ્દામાં ખાનું D ચાલુ વર્ષ તરીકે લીધું છે: ઓડિટ હેઠળનો પડતર નફો D9 1,851,206,490.14, ઓડિટ બહારનો D10 401,416,311.80, નાણાકીય નફો D48 2,916,129,348.09. આ આંકડા કોસ્ટ ઓડિટ રિપોર્ટ PDFનાં પાના 303 પર 01/04/2017 થી 31/03/2018 સાથે મળે છે. ખાનું E અલગ છે: ઓડિટ હેઠળનો E9 3,970,698,039.51 (Part D1 I104), ઓડિટ બહારનો E10 -1,934,312,122, નાણાકીય નફો E48 3,826,369,017.16. કોસ્ટ ઓડિટ રિપોર્ટ PDFનાં પાના 303 પર ખાના Eના આ આંકડા 01/04/2016 થી 31/03/2017 હેઠળ છે. વર્કબુકમાં E7 પર હજુ 2017-18 લખેલું છે. વર્ષનો આ ફેરફાર CMAની તપાસ માટે રાખ્યો છે. ખાનું E 2017-18ના પડતર નફા તરીકે લીધું નથી.
