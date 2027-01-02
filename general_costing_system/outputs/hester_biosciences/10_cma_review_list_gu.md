# CMA review યાદી — હેસ્ટર બાયોસાયન્સિસ લિમિટેડ (મુસદ્દો)

**CMAની તપાસ માટેનો મુસદ્દો. સહી કરેલો, ફાઇલ કરેલો કે મોકલેલો નથી.**

તફાવત જેમ છે તેમ રાખ્યા છે. કોઈ તારીખ કે વર્ષ બદલ્યું નથી.

53 નિયમ: PASS 33, FAIL 0, REVIEW 14, INFO 6.

## Review

| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલું | તફાવત | નોંધ | સ્ત્રોત |
|---|---|---|---|---|---|---|---|
| H-SRC-03 | REVIEW | વર્કબુકમાં Excelની ભૂલવાળાં ખાનાં (#REF!, #DIV/0! ...) | 0 | 151 |  | Cost-Sheet  #DIV/0!: 66; Cost-Sheet  #REF!: 1; PART-B2- Live #REF!: 64; PART-B2- Live #DIV/0!: 11; PART-B2- Live #VALUE!: 2; Part D6  #DIV/0!: 7 | all xlsx |
| H-SRC-04 | REVIEW | બહારની વર્કબુક લિંક (લિંક થયેલી ફાઇલ મળી નથી) |  | 1 |  | /Hester%20Biosciences/2016-17/Hester%201617/Hester%20Cost%20Control%20Sheet%202016-17.xlsx | 09 workings external links |
| H-CTL-PBT-POU | REVIEW | Control Sheetમાં Poultry કૉલમનો કર પહેલાંનો નફો Poultry વિભાગના P&L જેટલો છે | 355820438.67 | 355821436.6743 | 998.0043 |  | Control Sheet row 398 / 06_input_division_financials_poultry.pdf |
| H-CTL-PL-POU | REVIEW | Control Sheetમાં Poultryનો 'Profit as per P & L A/c' વિભાગના P&L જેટલો છે | 355820438.67 | 355821436.67 | 998.0 |  | Control Sheet row 399 / 06_input_division_financials_poultry.pdf |
| H-CTL-ALLOC | REVIEW | Control Sheet: 'Control to be Zero' કૉલમ AV દરેક લીટી પર શૂન્ય છે | 0 | 7 |  | લીટી 35 -0.03; લીટી 36 -0.03; લીટી 396 -0.03; લીટી 398 0.03; લીટી 399 -729255563.14; લીટી 406 1.00; લીટી 424 -27426703.88 | Control Sheet column AV |
| H-REC-03 | REVIEW | Part D2નો નાણાકીય નફો Cost-Sheetના નાણાકીય નફા જેટલો છે | 437073045.1026 | 437073045.2557 | 0.1531 |  | Part D2 D37 / Cost-Sheet N76 |
| H-REC-04 | REVIEW | Cost-Sheetનો નાણાકીય નફો Control Sheetના P&L પ્રમાણેના કર પહેલાંના નફા જેટલો છે | 437073045.13 | 437073045.1026 | -0.0274 |  | Cost-Sheet N77 |
| H-REC-05 | REVIEW | વાર્ષિક અહેવાલનો સ્ટેન્ડઅલોન કર પહેલાંનો નફો Control Sheetના P&L પ્રમાણેના નફા જેટલો છે | 437073045.13 | 437073045.0 | -0.13 |  | 03 annual report |
| H-REC-06 | REVIEW | આખી કંપનીના વિભાગીય પત્રકનો કર પહેલાંનો નફો વાર્ષિક અહેવાલના કર પહેલાંના નફા જેટલો છે | 437073045.0 | 437072047.14 | -997.86 |  | 05 company PDF / 03 annual report |
| H-YR-01 | REVIEW | અહેવાલની તારીખ: CRA-3, Part A1 બોર્ડ મંજૂરી, Part A2 સહી અને Part D6 પર 28 જુલાઈ 2017 છે, જે 31 માર્ચ 2018એ પૂરા થયેલા 2017-18 વર્ષ પહેલાંની છે |  |  |  | CRA-3 તારીખ: 28th day of July, 2017; A1: Date: 28 -07-2017 | 08 CRA-3; 07 policy A1 C57, A2 C57; Part D6 B49 |
| H-YR-02 | REVIEW | વર્ષનાં લખાણ: output 2017-18 કહે છે; PART-B2- Liveના લિંક થયેલા એન્ટિજેન ભાગમાં 2015-16 અને 2014-15 પણ છે; બહારની લિંક 2016-17 ફોલ્ડર તરફ છે |  |  |  | PART-B2- Live 2014-15; PART-B2- Live 2015-16; PART-B2- Live 2016-17; Part - A1  01-04-2016; Part - A1  01-04-2017; Part - A1  31-03-2017; Part - A1  31-03-2018; Part - A2 24-05-2017; Part A4 2016-17; Part B1 2016-17; Part B2-Antigen 2016-17; Part B2-Feed Add. 2016-17; Part B2-Inactivated Vaccine 2016-17; Part D1 2016-17; Part D2 2016-17; Part D3 2016-17; Part D4 2016-17; Part D6  2016-17; Part D6  28-07-2017 | 07c_year_labels.csv |
| H-RV-01 | REVIEW | CRA-3માં સભ્યપદ M/4733 (Kiran J. Mehta) છે, જ્યારે Part A2 અને D6માં M/23977 (Maitri K. Mehta) છે |  |  |  | CRA-3 M/4733; A2 Membership No.- Fellow, M/23977 Maitri K. Mehta | 08 CRA-3; 07 policy A2 C37/C41; Part D6 |
| H-RV-02 | REVIEW | Feed Additivesનું CETA: Part A4માં 2309 9090, Part B2-Feed Add.માં 3002 3000; Part A4 તેને cost auditની બહાર બતાવે છે |  |  |  |  | Part A4 B13/F13; Part B2-Feed Add. A9 |
| H-RV-03 | REVIEW | સૂત્રમાં સીધા લખેલા આંકડા: નિષ્ક્રિય રસીનો પોતાનો વપરાશ -1,701,774.82; જીવંત રસીનો પોતાનો વપરાશ +2,762,554; એન્ટિજેનની અન્ય ગોઠવણ 1,091,217.08; નિષ્ક્રિય રસીની અન્ય ગોઠવણ 2,458,726.27 |  |  |  | These amounts are used as written. The reason is not stated in the files. | Part B2-Inactivated Vaccine E39, E40; PART-B2- Live E39; Working C261 |

## માહિતી

| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલું | તફાવત | નોંધ | સ્ત્રોત |
|---|---|---|---|---|---|---|---|
| H-RV-04 | INFO | એન્ટિજેનના વહીવટી, વેચાણ અને નાણાકીય ઉપરી ખર્ચ નિષ્ક્રિય રસીમાંથી હાથે નકલ કરેલી ટકાવારી વાપરે છે |  |  |  |  | Part B2-Antigen L45, L47, L49 |
| H-RV-05 | INFO | Part B2-Antigenની લીટી 1 પર 'Materials Consumed ... (Eggs)' લખ્યું છે, પણ વિગતમાં Growth Media છે |  |  |  |  | Part B2-Antigen B21, B67 |
| H-RV-06 | INFO | વેપાર પ્રવૃત્તિ ઉત્પાદન પડતરની બહાર છે અને મેળવણીમાં વેપારના નફા તરીકે આવે છે |  |  |  |  | Control Sheet J398, K398; Part D2 D28 |
| H-RV-07 | INFO | Part C ખાલી છે: CRA-3 કહે છે કે કંપની ફક્ત ઉત્પાદન એકમ છે |  |  |  |  | Part C; CRA-3 |
| H-RV-08 | INFO | ખૂટતા ઇનપુટ: અલગ ટ્રાયલ બેલેન્સ, એક્સાઇઝ/GST રિટર્ન, ઉત્પાદન રેકોર્ડ અને લિંક થયેલી 2016-17 વર્કબુક મળ્યાં નથી |  |  |  |  | supplied files |
| H-RV-09 | INFO | ફક્ત મુસદ્દો: સહી, ફાઇલ કે મોકલ્યું નથી |  |  |  |  | system |

## ખૂટતા ઇનપુટ

- જોડાયેલી વર્કબુક Hester Cost Control Sheet 2016-17.xlsx. PART-B2- Liveનાં 40 સૂત્ર ખાનાં તેના તરફ જાય છે.
- અલગ ટ્રાયલ બેલેન્સ કે ખાતાવહી. વિભાગનાં પત્રક Poultry, LAH અને Backyard કાર્યપત્રક વર્કબુકની અંદર છે.
- એક્સાઇઝ / GST રિટર્ન.
- ઉત્પાદન અને બેચના રેકોર્ડ, અને lot પ્રમાણે ઈંડાંના રેકોર્ડ.
