# હેસ્ટર બાયોસાયન્સિસ લિમિટેડ — કંપનીના નિયમો (મુસદ્દો)

CMAની તપાસ માટેનો મુસદ્દો. સ્થિતિ છેલ્લા રનનું પરિણામ છે.

| નિયમ | જૂથ | તપાસ | સ્થિતિ | સ્ત્રોત |
|---|---|---|---|---|
| H-SRC-01 | Source files | બધી સ્ત્રોત ફાઇલ SHA256SUMS સાથે મળે છે | PASS | data/company_source/SHA256SUMS |
| H-SRC-02 | Source files | mappingમાંની 9 સ્ત્રોત ફાઇલ હાજર છે | PASS | mapping.json files |
| H-SRC-03 | Source files | વર્કબુકમાં Excelની ભૂલવાળાં ખાનાં (#REF!, #DIV/0! ...) | REVIEW | all xlsx |
| H-SRC-04 | Source files | બહારની વર્કબુક લિંક (લિંક થયેલી ફાઇલ મળી નથી) | REVIEW | 09 workings external links |
| H-SRC-05 | Source files | અનુસરેલું દરેક સૂત્ર ગણી શકાયું | PASS | formula follower |
| H-DIV-REVENU | Divisions | કામગીરીની આવક: Poultry + LAH + Backyard = આખી કંપનીનું પત્રક | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-OTHER_ | Divisions | અન્ય આવક: Poultry + LAH + Backyard = આખી કંપનીનું પત્રક | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-TOTAL_ | Divisions | કુલ આવક: Poultry + LAH + Backyard = આખી કંપનીનું પત્રક | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-TOTAL_ | Divisions | કુલ ખર્ચ: Poultry + LAH + Backyard = આખી કંપનીનું પત્રક | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-PROFIT | Divisions | કર પહેલાંનો નફો: Poultry + LAH + Backyard = આખી કંપનીનું પત્રક | PASS | division PDFs 01, 02, 05, 06 |
| H-DIV-NAME | Divisions | જે PDFમાં વિભાગનું નામ નથી તે આખી કંપનીનું છે (તેના કુલ ત્રણ વિભાગના સરવાળા જેટલા છે) | PASS | 05_input_company_financials_all_divisions.pdf |
| H-CTL-PBT-POU | Control sheet | Control Sheetમાં Poultry કૉલમનો કર પહેલાંનો નફો Poultry વિભાગના P&L જેટલો છે | REVIEW | Control Sheet row 398 / 06_input_division_financials_poultry.pdf |
| H-CTL-PL-POU | Control sheet | Control Sheetમાં Poultryનો 'Profit as per P & L A/c' વિભાગના P&L જેટલો છે | REVIEW | Control Sheet row 399 / 06_input_division_financials_poultry.pdf |
| H-CTL-PBT-LAH | Control sheet | Control Sheetમાં LAH કૉલમનો કર પહેલાંનો નફો LAH વિભાગના P&L જેટલો છે | PASS | Control Sheet row 398 / 01_input_division_financials_lah.pdf |
| H-CTL-PL-LAH | Control sheet | Control Sheetમાં LAHનો 'Profit as per P & L A/c' વિભાગના P&L જેટલો છે | PASS | Control Sheet row 399 / 01_input_division_financials_lah.pdf |
| H-CTL-PBT-BAC | Control sheet | Control Sheetમાં Backyard કૉલમનો કર પહેલાંનો નફો Backyard વિભાગના P&L જેટલો છે | PASS | Control Sheet row 398 / 02_input_division_financials_backyard.pdf |
| H-CTL-PL-BAC | Control sheet | Control Sheetમાં Backyardનો 'Profit as per P & L A/c' વિભાગના P&L જેટલો છે | PASS | Control Sheet row 399 / 02_input_division_financials_backyard.pdf |
| H-CTL-PBT-TOT | Control sheet | Control Sheetનો કુલ કર પહેલાંનો નફો ત્રણ વિભાગના સરવાળા જેટલો છે | PASS | Control Sheet H398 |
| H-CTL-SPLIT | Control sheet | Control Sheet: બાકી M = કુલ H - ન ગણેલ I - વેપાર J - વેપાર K - સીધું L | PASS | Control Sheet |
| H-CTL-ALLOC | Control sheet | Control Sheet: 'Control to be Zero' કૉલમ AV દરેક લીટી પર શૂન્ય છે | REVIEW | Control Sheet column AV |
| H-TB-POU | Control sheet | Poultry ટ્રાયલ બેલેન્સની લીટીઓ New Master File સાથે મળે છે | PASS | Poultry column Q |
| H-TB-LAH | Control sheet | LAH ટ્રાયલ બેલેન્સની લીટીઓ New Master File સાથે મળે છે | PASS | LAH column Q |
| H-TB-BAC | Control sheet | Backyard ટ્રાયલ બેલેન્સની લીટીઓ New Master File સાથે મળે છે | PASS | Backyard column Q |
| H-B2-01 | Product costing | Working / Cost-Sheet પરથી ફરી બનાવેલાં ઉત્પાદન પડતર પત્રક (Part B2) સાચવેલા જોડાણ સાથે મળે છે | PASS | Part B2 sheets |
| H-ANN-01 | Annexure | Part D1, D2, A4 અને B1નાં સૂત્રો તેમના સ્ત્રોત પરથી ફરી ગણતાં સાચવેલા આંકડા સાથે મળે છે | PASS | Part D1, D2, A4, B1 |
| H-PRD-ANTI | Product costing | નિષ્ક્રિય રસી માટે એન્ટિજેન: નફો = ચોખ્ખું વેચાણ - વેચાણ પડતર | PASS | Part B2-Antigen |
| H-PRD-INAC | Product costing | નિષ્ક્રિય રસી: નફો = ચોખ્ખું વેચાણ - વેચાણ પડતર | PASS | Part B2-Inactivated Vaccine |
| H-PRD-LIVE | Product costing | જીવંત રસી: નફો = ચોખ્ખું વેચાણ - વેચાણ પડતર | PASS | PART-B2- Live |
| H-PRD-FEED | Product costing | ફીડ એડિટિવ (મરઘાં પોષણ): નફો = ચોખ્ખું વેચાણ - વેચાણ પડતર | PASS | Part B2-Feed Add. |
| H-D1-01 | Annexure | Part D1નો કુલ નફો ઓડિટ થયેલાં ઉત્પાદનોના નફા જેટલો છે | PASS | Part D1 E15 |
| H-D2-01 | Annexure | Part D2નો ઓડિટ થયેલો નફો Part D1ના કુલ નફા જેટલો છે | PASS | Part D2 D9 |
| H-D2-02 | Annexure | Part D2નો બિન-ઓડિટ નફો Feed Additivesના નફા જેટલો છે | PASS | Part D2 D10 |
| H-REC-01 | Reconciliation | Cost-Sheetનો ઉત્પાદન નફાનો કુલ સરવાળો ઓડિટ + બિન-ઓડિટ નફા જેટલો છે | PASS | Cost-Sheet M45 |
| H-REC-02 | Reconciliation | પડતરના નફા અને ગોઠવણો પરથી ફરી ગણેલો Cost-Sheetનો નાણાકીય નફો સાચવેલા N76 જેટલો છે | PASS | Cost-Sheet N76 |
| H-REC-03 | Reconciliation | Part D2નો નાણાકીય નફો Cost-Sheetના નાણાકીય નફા જેટલો છે | REVIEW | Part D2 D37 / Cost-Sheet N76 |
| H-REC-04 | Reconciliation | Cost-Sheetનો નાણાકીય નફો Control Sheetના P&L પ્રમાણેના કર પહેલાંના નફા જેટલો છે | REVIEW | Cost-Sheet N77 |
| H-REC-05 | Reconciliation | વાર્ષિક અહેવાલનો સ્ટેન્ડઅલોન કર પહેલાંનો નફો Control Sheetના P&L પ્રમાણેના નફા જેટલો છે | REVIEW | 03 annual report |
| H-REC-06 | Reconciliation | આખી કંપનીના વિભાગીય પત્રકનો કર પહેલાંનો નફો વાર્ષિક અહેવાલના કર પહેલાંના નફા જેટલો છે | REVIEW | 05 company PDF / 03 annual report |
| H-INC-01 | Income | આવક મેળવણી: Control Sheet પ્રમાણે કુલ આવક આખી કંપનીના પત્રકની કુલ આવક જેટલી છે | PASS | 04 income reconciliation E3 |
| H-INC-02 | Income | આવક મેળવણી: વાર્ષિક અહેવાલ પ્રમાણે કુલ આવક વાર્ષિક અહેવાલની કુલ આવક જેટલી છે | PASS | 04 income reconciliation E5 |
| H-INC-03 | Income | આવક મેળવણી: Control Sheet - વાર્ષિક અહેવાલનો તફાવત એક્સાઇઝ, નિકાસ પ્રોત્સાહન અને વિનિમય ખોટથી સમજાય છે | PASS | 04 income reconciliation E7 / E14 |
| H-A4-01 | Income | Part A4ની નાણાકીય હિસાબ પ્રમાણે કુલ આવક વાર્ષિક અહેવાલની કુલ આવક જેટલી છે | PASS | Part A4 G21 |
| H-YR-01 | Year and dates | અહેવાલની તારીખ: CRA-3, Part A1 બોર્ડ મંજૂરી, Part A2 સહી અને Part D6 પર 28 જુલાઈ 2017 છે, જે 31 માર્ચ 2018એ પૂરા થયેલા 2017-18 વર્ષ પહેલાંની છે | REVIEW | 08 CRA-3; 07 policy A1 C57, A2 C57; Part D6 B49 |
| H-YR-02 | Year and dates | વર્ષનાં લખાણ: output 2017-18 કહે છે; PART-B2- Liveના લિંક થયેલા એન્ટિજેન ભાગમાં 2015-16 અને 2014-15 પણ છે; બહારની લિંક 2016-17 ફોલ્ડર તરફ છે | REVIEW | 07c_year_labels.csv |
| H-RV-01 | Review | CRA-3માં સભ્યપદ M/4733 (Kiran J. Mehta) છે, જ્યારે Part A2 અને D6માં M/23977 (Maitri K. Mehta) છે | REVIEW | 08 CRA-3; 07 policy A2 C37/C41; Part D6 |
| H-RV-02 | Review | Feed Additivesનું CETA: Part A4માં 2309 9090, Part B2-Feed Add.માં 3002 3000; Part A4 તેને cost auditની બહાર બતાવે છે | REVIEW | Part A4 B13/F13; Part B2-Feed Add. A9 |
| H-RV-03 | Review | સૂત્રમાં સીધા લખેલા આંકડા: નિષ્ક્રિય રસીનો પોતાનો વપરાશ -1,701,774.82; જીવંત રસીનો પોતાનો વપરાશ +2,762,554; એન્ટિજેનની અન્ય ગોઠવણ 1,091,217.08; નિષ્ક્રિય રસીની અન્ય ગોઠવણ 2,458,726.27 | REVIEW | Part B2-Inactivated Vaccine E39, E40; PART-B2- Live E39; Working C261 |
| H-RV-04 | Review | એન્ટિજેનના વહીવટી, વેચાણ અને નાણાકીય ઉપરી ખર્ચ નિષ્ક્રિય રસીમાંથી હાથે નકલ કરેલી ટકાવારી વાપરે છે | INFO | Part B2-Antigen L45, L47, L49 |
| H-RV-05 | Review | Part B2-Antigenની લીટી 1 પર 'Materials Consumed ... (Eggs)' લખ્યું છે, પણ વિગતમાં Growth Media છે | INFO | Part B2-Antigen B21, B67 |
| H-RV-06 | Review | વેપાર પ્રવૃત્તિ ઉત્પાદન પડતરની બહાર છે અને મેળવણીમાં વેપારના નફા તરીકે આવે છે | INFO | Control Sheet J398, K398; Part D2 D28 |
| H-RV-07 | Review | Part C ખાલી છે: CRA-3 કહે છે કે કંપની ફક્ત ઉત્પાદન એકમ છે | INFO | Part C; CRA-3 |
| H-RV-08 | Review | ખૂટતા ઇનપુટ: અલગ ટ્રાયલ બેલેન્સ, એક્સાઇઝ/GST રિટર્ન, ઉત્પાદન રેકોર્ડ અને લિંક થયેલી 2016-17 વર્કબુક મળ્યાં નથી | INFO | supplied files |
| H-RV-09 | Review | ફક્ત મુસદ્દો: સહી, ફાઇલ કે મોકલ્યું નથી | INFO | system |
