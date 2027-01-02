# અરવિંદ લિમિટેડ - કંપનીના નિયમો (મુસદ્દો)

CMAની તપાસ માટેનો મુસદ્દો. સહી, ફાઇલ કે મોકલેલ નથી. 67 નિયમ. પરિણામ છેલ્લા runનાં છે (outputs/arvind_limited/07_rule_results.csv). REVIEW એટલે બાબત CMA માટે રાખી છે; સિસ્ટમ તે ઉકેલતી નથી.

| નિયમ | જૂથ | તપાસ | છેલ્લું પરિણામ | સ્ત્રોત |
|---|---|---|---|---|
| A-SRC-01 | Source files | બધી સ્ત્રોત ફાઇલ SHA256SUMS સાથે મળે છે | PASS | data/company_source/SHA256SUMS |
| A-SRC-02 | Source files | mappingમાંની 9 સ્ત્રોત ફાઇલ હાજર છે | PASS | mapping.json files |
| A-SRC-03 | Source files | વર્કબુકમાં Excelની ભૂલવાળાં ખાનાં (#REF!, #N/A, #DIV/0!, #NAME?, #VALUE!) | REVIEW | all workbooks |
| A-SRC-04 | Source files | કાર્યપત્રકમાં બહારની વર્કબુકની લિંક (લિંક થયેલી ફાઇલ મળી નથી) | REVIEW | 07 workings external links |
| A-SRC-05 | Source files | ઇનપુટ વર્કબુકમાં રહેલી બહારની લિંક (સાચવેલા આંકડા વપરાયા) | INFO | input workbooks |
| A-SRC-06 | Source files | દરેક સૂત્ર ફરી ગણી શકાયું | REVIEW | formula engine |
| A-CAL-01 | Recomputation | કાર્યપત્રકનું દરેક સૂત્ર સ્થિર ખાનાંથી ફરી ગણતાં સાચવેલા આંકડા જેટલું આવે છે (મર્યાદા ₹1) | REVIEW | 02_formula_recomputation.csv |
| A-CAL-02 | Recomputation | Summary 1718 પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે | PASS | 07 workings, Summary 1718 |
| A-CAL-03 | Recomputation | CETA wise Summary-1718 પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે | REVIEW | 07 workings, CETA wise Summary-1718 |
| A-CAL-04 | Recomputation | B2-MIS પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે | PASS | 07 workings, B2-MIS |
| A-CAL-05 | Recomputation | D1 પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે | PASS | 07 workings, D1 |
| A-CAL-06 | Recomputation | D2 પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે | PASS | 07 workings, D2 |
| A-CAL-07 | Recomputation | Costing PNL પત્રકનાં સૂત્રો ફરી ગણતાં સાચવેલા આંકડા જેટલાં આવે છે | PASS | 07 workings, Costing PNL |
| A-CAL-08 | Recomputation | વિભાગનાં MIS પત્રકનાં કુલ (વેચાણની પડતર અને માર્જિન) ફરી ગણ્યાં | PASS | 03_division_mis_totals.csv |
| A-CAL-09 | Recomputation | Summary 1718 (હરોળ 118-124)નો વિભાગ માર્જિન વિભાગના MIS માર્જિન જેટલો છે | PASS | Summary 1718 C118:C124 |
| A-D1-01 | Part D1 | ફરી બનાવેલ Part D1નું વેચાણ, વેચાણની પડતર અને માર્જિન જોડાણ જેટલાં છે | PASS | 04b_comparison_with_annexure_d1.csv |
| A-D1-02 | Part D1 | ફરી ગણેલા ઉત્પાદન માર્જિનનો સરવાળો Part D1ના કુલ માર્જિન જેટલો છે | PASS | Part D1 F104 |
| A-D1-03 | Part D1 | Part D1નું કુલ વેચાણ Part A4ની કુલ ચોખ્ખી કામગીરી આવક જેટલું છે | PASS | Part D1 D104 vs D105 |
| A-D1-04 | Part D1 | Part D1નો કુલ માર્જિન Part D2ના ઓડિટ થયેલા પડતર નફા જેટલો છે | PASS | Part D1 F105 vs D2 D9 |
| A-D1-05 | Part D1 | Part D1નો માર્જિન B2-MIS ઉત્પાદન પડતર પત્રકના માર્જિન જેટલો છે (ખાનું J) | REVIEW | 04c_comparison_d1_with_b2_mis.csv |
| A-D1-06 | Part D1 | Part D1માં વેચાણની પડતરનાં સૂત્રો શૂન્ય વડે ગુણેલાં છે | REVIEW | Part D1 column E |
| A-D1-07 | Part D1 | Part D1ના ક્રમાંક અલગ અલગ છે | INFO | Part D1 column A |
| A-D2-01 | Part D2 | D2ની લીટીઓ પરથી ફરી ગણેલો નાણાકીય નફો Part D2ના નાણાકીય નફા જેટલો છે | PASS | Part D2 D48 |
| A-D2-02 | Part D2 | Part D2ની તપાસ શૂન્ય છે | REVIEW | Part D2 D51 |
| A-D2-03 | Part D2 | Costing PNLનો કર પહેલાંનો નફો Part D2ના નાણાકીય નફા જેટલો છે | PASS | Costing PNL D7 vs D2 D48 |
| A-D2-04 | Part D2 | કોસ્ટ ઓડિટ રિપોર્ટ PDFનો ઓડિટ થયેલો પડતર નફો Part D2 જેટલો છે | PASS | 08 PDF page 303 vs D2 D9 |
| A-D2-05 | Part D2 | કોસ્ટ ઓડિટ રિપોર્ટ PDFનો ઓડિટ ન થયેલો પડતર નફો Part D2 જેટલો છે | PASS | 08 PDF page 303 vs D2 D10 |
| A-D2-06 | Part D2 | કોસ્ટ ઓડિટ રિપોર્ટ PDFનો નાણાકીય નફો Part D2 જેટલો છે | PASS | 08 PDF page 303 vs D2 D48 |
| A-D2-07 | Part D2 | SAP TBનો 'Profit & Loss for the Year' (119000-CURRENT) Part D2ના નાણાકીય નફા જેટલો છે | REVIEW | 01 SAP TB vs D2 D48 |
| A-D2-08 | Part D2 | SAP TBનો સરવાળો શૂન્ય છે | PASS | 01 SAP TB column D |
| A-IN-01 | Inputs | ચૂકવવાપાત્ર એક્સાઇઝ ડ્યુટી | PASS | 03 tax reco F18 vs D6 D22 |
| A-IN-02 | Inputs | ચૂકવેલી એક્સાઇઝ ડ્યુટી | PASS | 03 tax reco F26 vs D6 D30 |
| A-IN-03 | Inputs | વસૂલ કરેલી એક્સાઇઝ ડ્યુટી | REVIEW | 03 tax reco F27 vs D6 D31 |
| A-IN-04 | Inputs | ચૂકવવાપાત્ર સર્વિસ ટેક્સ | PASS | 03 tax reco G18 vs D6 E22 |
| A-IN-05 | Inputs | ચૂકવવાપાત્ર VAT/CST | PASS | 03 tax reco I18 vs D6 G22 |
| A-IN-06 | Inputs | ચૂકવેલો IGST | PASS | 03 tax reco J26 vs D6 J30 |
| A-IN-07 | Inputs | ચૂકવેલો CGST | PASS | 03 tax reco K26 vs D6 K30 |
| A-IN-08 | Inputs | ચૂકવેલો SGST | PASS | 03 tax reco L26 vs D6 L30 |
| A-IN-09 | Inputs | GST પહેલાંનું કરપાત્ર મૂલ્ય | PASS | 03 tax reco D13 vs A4 F118 turnover as per excise |
| A-IN-10 | Inputs | D3 મૂલ્ય વૃદ્ધિમાં એક્સાઇઝ ડ્યુટી | PASS | D6 D31 recovered vs D3 C11 |
| A-IN-11 | Inputs | વર્ષનો નાણાકીય ખર્ચ (લાખમાં) | PASS | 02 finance cost AF5 vs Costing PNL D1230 |
| A-IN-12 | Inputs | 12 મહિનાના નાણાકીય ખર્ચનો સરવાળો (લાખમાં) | PASS | 02 finance cost monthly columns vs 02 finance cost AF5 |
| A-IN-13 | Inputs | D3માં વહેંચાયેલો નાણાકીય ખર્ચ | PASS | 02 finance cost AF5 x 10^5 vs D3 C33 |
| A-IN-14 | Inputs | ઇક્વિટી શેર મૂડી: સ્ટેન્ડઅલોન બેલેન્સ શીટ Part D4 સાથે ₹1 લાખના રાઉન્ડિંગ સુધી મળે છે | PASS | 01 BS BJ43 vs D4 D9 |
| A-IN-15 | Inputs | અન્ય ઇક્વિટી: સ્ટેન્ડઅલોન બેલેન્સ શીટ Part D4 સાથે ₹1 લાખના રાઉન્ડિંગ સુધી મળે છે | PASS | 01 BS BJ44 vs D4 D10 |
| A-IN-16 | Inputs | લાંબા ગાળાની ઉછીની રકમ: સ્ટેન્ડઅલોન બેલેન્સ શીટ Part D4 સાથે ₹1 લાખના રાઉન્ડિંગ સુધી મળે છે | PASS | 01 BS BJ53 vs D4 D11 |
| A-IN-17 | Inputs | ચાલુ મિલકતો: સ્ટેન્ડઅલોન બેલેન્સ શીટ Part D4 સાથે ₹1 લાખના રાઉન્ડિંગ સુધી મળે છે | PASS | 01 BS BJ36 vs D4 D14 |
| A-IN-18 | Inputs | ચાલુ જવાબદારીઓ: સ્ટેન્ડઅલોન બેલેન્સ શીટ Part D4 સાથે ₹1 લાખના રાઉન્ડિંગ સુધી મળે છે | PASS | 01 BS BJ73 vs D4 D15 |
| A-IN-19 | Inputs | નેટ વર્થ / કુલ ઇક્વિટી: સ્ટેન્ડઅલોન બેલેન્સ શીટ Part D4 સાથે ₹1 લાખના રાઉન્ડિંગ સુધી મળે છે | PASS | 01 BS BJ46 vs D4 D18 |
| A-IN-20 | Inputs | બેલેન્સ શીટનો મેળ | PASS | 01 BS BJ38 total assets vs 01 BS BJ75 total equity and liabilities |
| A-QTY-01 | Inputs | CETA જથ્થાની તપાસ: CETA quantity total, Denim (fabrics merged) | PASS | 04 sum B3:B18 vs 04 B39 |
| A-QTY-02 | Inputs | CETA જથ્થાની તપાસ: Produced quantity, Denim (fabrics merged) | PASS | 04 B41 vs 07 Denim-(MIS)!BF1 |
| A-QTY-03 | Inputs | CETA જથ્થાની તપાસ: CETA quantity total, Intex | PASS | 04 sum E3:E12 vs 04 E39 |
| A-QTY-04 | Inputs | CETA જથ્થાની તપાસ: Produced quantity, Intex | PASS | 04 E41 vs 07 Intex-(MIS)!V1 |
| A-QTY-05 | Inputs | CETA જથ્થાની તપાસ: CETA quantity total, Denim (yarn merged) | PASS | 04 sum H3:H5 vs 04 H39 |
| A-QTY-06 | Inputs | CETA જથ્થાની તપાસ: Produced quantity, Denim (yarn merged) | PASS | 04 H41 vs 07 Denim-(MIS)!BE1 |
| A-QTY-07 | Inputs | CETA જથ્થાની તપાસ: CETA quantity total, Cotspin | PASS | 04 sum K3:K5 vs 04 K39 |
| A-QTY-08 | Inputs | CETA જથ્થાની તપાસ: Produced quantity, Cotspin | PASS | 04 K41 vs 07 Cotspin-(MIS)!AH1 |
| A-QTY-09 | Inputs | CETA જથ્થાની તપાસ: CETA quantity total, Shirting | PASS | 04 sum N3:N38 vs 04 N39 |
| A-QTY-10 | Inputs | CETA જથ્થાની તપાસ: Produced quantity, Shirting | PASS | 04 N41 vs 07 Shirting-(MIS)!CE1 |
| A-YR-01 | Year labels | CETA wise Summary-1718 અને Summary 1718 પર 'Arvind Ltd. 2016-17' લખેલું છે | REVIEW | CETA wise Summary-1718 A1, Summary 1718 A1 |
| A-YR-02 | Year labels | Finance cost ઇનપુટના E4 ખાના પર "Upto May'16" લખેલું છે | REVIEW | 02 finance cost E4 |
| A-YR-03 | Year labels | છુપાયેલા B2 પત્રકની ઉત્પાદન હરોળ પર 2016-17 લખેલું છે | REVIEW | B2 B15 |
| A-ID-01 | Identity | નીતિ A2 અને CRA-3નો સભ્યપદ નંબર સરખો છે | PASS | A2 C37, CRA-3 |
| A-ID-02 | Identity | CRA-3, નીતિ અને કોસ્ટ ઓડિટ રિપોર્ટ 2017-18નાં છે | PASS | CRA-3, A1 B2 |
| A-ID-03 | Identity | સહીની તારીખો: CRA-3 અને નીતિની બોર્ડ મંજૂરી | INFO | CRA-3, A1 C57 |
| A-ID-04 | Identity | કોસ્ટ ઓડિટ રિપોર્ટ PDFનાં પાનાં | INFO | 08 PDF |
