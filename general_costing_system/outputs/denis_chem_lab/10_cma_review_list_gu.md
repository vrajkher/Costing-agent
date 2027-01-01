# CMA માટે તપાસની યાદી (મુસદ્દો) - ડેનિસ કેમ લેબ લિમિટેડ, છત્રાલ, કલોલ

નિયમો: PASS 28, FAIL 14, REVIEW 10, INFO 10.

| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલ | નોંધ | સ્ત્રોત |
|---|---|---|---:|---:|---|---|
| R-IN-05 | REVIEW | જોડાણ બહારની વર્કબુક સાથે જોડાયેલું છે, જે મળી નથી | - | - | જોડાયેલી ફાઇલો: file:///C:\Users\Tejas-PC\Desktop\Denis%20Cost%20Audit%201617\Denis%20Costing%2016-17%20KJM.xlsx; file:///D:\Tejas%2022\Tejas\Cost%20Audit%20&amp;%20Compliance\2015-16\Denis%20Cost%20Audit%201516%20(11-02-16)%20Final\Denis%20Costing%2015-16%20KJM.xlsx; file:///C:\Users\Tejas-PC\Desktop\Denis%20Cost%20Audit%201617\Co%20Data\Excise%20Return%20Summary%201617.xlsx. જોડાણના આંકડા તે ફાઇલોમાંથી સાચવેલા છે. | 01_cost_audit_annexure.xlsx external links |
| R-CTL-05 | REVIEW | કાર્યપત્રકમાં ભૂલવાળાં ખાનાં (#REF!, #DIV/0!, #VALUE!) | 0.00 | 40.00 | 40 ભૂલવાળાં ખાનાં, જેમાંથી 19 #REF! છે: Control!AB8 #REF!, Control!AD8 #REF!, Control!AE8 #REF!, Control!AB22 #REF!, Control!AC22 #REF!, Control!AD22 #REF!, Control!AE22 #REF!, Control!AB164 #REF!, Control!AC164 #REF!, Control!AD164 #REF!, Control!AE164 #REF!, Control!AB166 #REF!, Control!AC166 #REF!, Control!AD166 #REF!, Control!AE166 #REF!, Control!AA167 #REF!, Control!AB168 #REF!, Control!K544 #DIV/0!, Control!L544 #DIV/0!, Control!M544 #DIV/0!, Control!N544 #DIV/0!, Control!O544 #DIV/0!, Control!P544 #DIV/0!, Control!Q544 #DIV/0!, Control!S544 #DIV/0!, Control!T544 #DIV/0!, Costing!AQ313 #REF!, Costing!BE313 #REF!, Costing!BE317 #VALUE!, CC Old!C25 #DIV/0!, CC Old!D25 #DIV/0!, CC Old!E25 #DIV/0!, CC Old!F25 #DIV/0!, CC Old!G25 #DIV/0!, CC Old!H25 #DIV/0!, CC Old!I25 #DIV/0!, CC Old!J25 #DIV/0!, CC Old!K25 #DIV/0!, CC Old!L25 #DIV/0!, CC Old!M25 #DIV/0! | Workings Control, Costing, CC Old |
| R-CTL-06 | REVIEW | Control પત્રકના AB:AE બાજુના ભાગમાં કુલની લીટીઓ પર #REF! છે | 0.00 | 16.00 | બાજુનો ભાગ ફરી ગણી કે તપાસી શકાતો નથી. | Control AB8:AE8, AB22:AE22, AB164:AE164, AB166:AE166 |
| R-PRD-08 | REVIEW | બધી ઉત્પાદન લીટીનું વેચાણ ઓવરહેડ = વેચાણ રકમ (F254) | 24,56,11,391.07 | 24,56,11,394.06 | Costing પત્રક જોબ વર્કની લીટી AH300માં +4 ઉમેરે છે અને લીટી 21 પર બાકીની રકમ વહેંચતાં પહેલાં જોબની રકમ બાદ કરે છે. છતાં ઉત્પાદનની લીટીઓ Costing પત્રક સાથે એક એક કરીને મળે છે. | Control!F254; Costing AH300 adds +4 |
| R-REC-04 | FAIL | કાર્યપત્રક Reco: નાણાકીય નફો (D32) = Control મુજબ સુધારેલો નફો (D33); તપાસ D34 શૂન્ય હોવી જોઈએ | 0.00 | -3,78,072.38 | કાર્યપત્રકનો મેળ બંધ થતો નથી. | Reco!D32:D34 |
| R-REC-05 | REVIEW | જોડાણ D2: નાણાકીય નફો = સુધારેલો નફો; તપાસ શૂન્ય હોવી જોઈએ | 0.00 | 0.41 | તફાવત નાનો છે (લગભગ ₹0.41) પણ શૂન્ય નથી. | Annexure D2 D36:D38 |
| R-REC-06 | FAIL | જોડાણ D2નો સુધારેલો નફો = હાલના Controlનો સુધારેલો નફો (C166) | 69,51,959.88 | 1,98,75,698.55 | જોડાણનો સુધારેલો નફો આપેલા કાર્યપત્રકના Control પત્રક સાથે મળતો નથી. | Annexure D2 D37; Control!C166 |
| R-ANN-01-own_30031000 | FAIL | Formulation - IV Fluids (Own) (3003 1000): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | -2,55,721.06 | 77,466.84 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30031000 | FAIL | Formulation - IV Fluids (Own) (3003 1000): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | 1,86,96,142.06 | 1,93,80,980.76 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30032000 | FAIL | Formulation - IV Fluids (Own) (3003 2000): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | -1,14,65,517.99 | 87,76,252.94 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30032000 | FAIL | Formulation - IV Fluids (Own) (3003 2000): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | 93,00,49,465.11 | 96,05,19,274.76 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30049085 | FAIL | Formulation - IV Fluids (Own) (3004 9085): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | 5,87,427.53 | 1,18,248.13 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30049085 | FAIL | Formulation - IV Fluids (Own) (3004 9085): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | 13,39,44,438.53 | 14,18,40,618.58 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-job_30049085 | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | -10,04,892.90 | 9,11,915.62 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-job_30049085 | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | 16,59,444.90 | 21,69,451.38 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-03 | FAIL | જોડાણ D1નો કુલ નફો = કાર્યપત્રક પરથી ફરી ગણેલો કુલ નફો | -1,21,38,704.43 | 98,83,883.53 |  | Annexure D1 E18 |
| R-ANN-04 | FAIL | જોડાણ D2નો નાણાકીય નફો = કાર્યપત્રક Recoનો નાણાકીય નફો | 65,73,887.50 | 1,98,75,698.96 |  | Annexure D2 D36; Reco D32 |
| R-ANN-05 | REVIEW | જોડાણ D1: 2017-18 અને 2016-17ના ખાનામાં અલગ આંકડા છે | different | same figures | પાછલા વર્ષનો ખાનો ચાલુ વર્ષના ખાનાની નકલ છે. | Annexure D1 columns C:E and F:H |
| R-FIN-02 | FAIL | કાર્યપત્રક Recoનો નાણાકીય નફો = 31 માર્ચ 2018ના વર્ષનો P&Lનો કર પહેલાંનો નફો | 2,03,98,526.52 | 65,73,887.50 |  | Reco D32; P&L D19 |
| R-FIN-03 | FAIL | જોડાણ D2નો નાણાકીય નફો = 31 માર્ચ 2018ના વર્ષનો P&Lનો કર પહેલાંનો નફો | 2,03,98,526.52 | 1,98,75,698.96 |  | Annexure D2 D36; P&L D19 |
| R-FIN-04 | REVIEW | જોડાણ D2નો નાણાકીય નફો = પાછલા વર્ષનો P&Lનો કર પહેલાંનો નફો | 1,96,75,698.89 | 1,98,75,698.96 | જોડાણના આંકડા કયા નાણાકીય વર્ષની વધુ નજીક છે તે જોવા બતાવ્યું છે. તફાવતથી વર્ષ નક્કી થતું નથી. | Annexure D2 D36; P&L F19 |
| R-FIN-05 | REVIEW | Control C169 કર પહેલાંના નફા અને Controlના ચોખ્ખા નફા C166 વચ્ચેનો તફાવત બતાવે છે | 0.00 | 1,34,46,566.64 | આ તફાવતની સમજૂતી આપેલી ફાઇલોમાં નથી. | Control!C169 |
| D-YR-01 | REVIEW | આપેલી ફાઇલોમાં વર્ષનાં લખાણ એકબીજા સાથે મળે છે | one year | conflicting labels | Annexure A4 header: For the Year : 1st April, 2017  to  31st March, 2018; Annexure D1 column headings: 2017-18 / 2016-17; Annexure A1 year: For the Year 2016-17; Annexure A1 reporting year start / end: 01-04-2016 to  31-03-2017; Workings Control: Year 2017-18; Workings Costing: Year 2016-17; Workings Reco: For the Year : 1st April, 2016  to  31st March, 2017; Workings Annx-I FG OK: AY 2017-18 / FY 2016-17; Form CRA-3 report: year label not read; Financial statements balance sheet: BALANCE SHEET AS AT 31ST MARCH, 2018; Trial balance: 1-Apr-2017 to 31-Mar-2018. Agentએ કોઈ વર્ષ પસંદ કર્યું નથી. | Annexure, A1-A3, workings, CRA-3, financial statements |
| D-YR-02 | REVIEW | જોડાણના આંકડા તેના મથાળાના વર્ષના (1 એપ્રિલ 2017થી 31 માર્ચ 2018) છે | - | - | જોડાણ 'Denis Costing 16-17 KJM.xlsx' અને 'Excise Return Summary 1617.xlsx' સાથે જોડાયેલું છે. તેના D2ની વિગતો (વિદેશી ચલણનો નફો, પરચૂરણ બાકી, ભાડું, ડૂબત લેણું) અને D4ની ભરપાઈ થયેલી મૂડી નાણાકીય પત્રકના પાછલા વર્ષના આંકડા સાથે મળે છે, 31 માર્ચ 2018ના વર્ષ સાથે નહીં. CMAએ નક્કી કરવાનું છે. | Annexure external links; D3, D4; financial notes |

## વર્ષનાં લખાણ

- Annexure A4 header: For the Year : 1st April, 2017  to  31st March, 2018
- Annexure D1 column headings: 2017-18 / 2016-17
- Annexure A1 year: For the Year 2016-17
- Annexure A1 reporting year start / end: 01-04-2016 to  31-03-2017
- Workings Control: Year 2017-18
- Workings Costing: Year 2016-17
- Workings Reco: For the Year : 1st April, 2016  to  31st March, 2017
- Workings Annx-I FG OK: AY 2017-18 / FY 2016-17
- Form CRA-3 report: year label not read
- Financial statements balance sheet: BALANCE SHEET AS AT 31ST MARCH, 2018
- Trial balance: 1-Apr-2017 to 31-Mar-2018

## જે ઇનપુટ મળ્યા નથી

- જોડાણ જે કાર્યપત્રક સાથે જોડાયેલું છે તે ('Denis Costing 16-17 KJM.xlsx', 'Denis Cost Audit 1617' ફોલ્ડર): જોડાણના આંકડા તે કાર્યપત્રકની લિંકના સાચવેલા આંકડા છે. આપેલા કાર્યપત્રકમાં CETA Wiseના આંકડા જુદા છે, તેથી આપેલા કાર્યપત્રકથી જોડાણ ફરી બનાવી શકાતું નથી.
- એક્સાઇઝ રિટર્ન સારાંશ 2016-17 ('Excise Return Summary 1617.xlsx'), જોડાણ B1ના નિકાસ વેચાણની લિંક: નિકાસનો જથ્થો 4,484,369 બોટલ ક્યાંથી આવ્યો તે તપાસવા જોઈએ.
- જોડાણ B2માં વપરાયેલ કાચા માલની વિગત, જથ્થા અને ભાવ સાથે: કાર્યપત્રકના RM પત્રકમાં માલનાં નામ છે, પણ જથ્થો કે રકમ નથી. ફક્ત CETA પ્રમાણેનો કુલ આંકડો મળે છે.
- વિભાગ પ્રમાણે પગારના આધાર (Controlની લીટી 46માં લખેલી રકમ) અલગ ઇનપુટ તરીકે: પગાર વહેંચણીના આધાર ફક્ત Control પત્રકનાં સૂત્રોમાં છે.
- પૅકિંગ માલની પડતરના ઇનપુટ (બોટલ અને હૅંગરના ભાવ, પૅકિંગનું વજન) અલગ ઇનપુટ તરીકે: કદ પ્રમાણે બોટલ દીઠ પૅકિંગ ભાવ Costingના ભાવ કોઠામાંથી (લીટી 4-12) લીધા છે, જે કાર્યપત્રકમાં જ ગણાય છે.
- ઉત્પાદન પ્રમાણે લિટર દીઠ કાચા માલના પ્રમાણિત ભાવ અલગ ઇનપુટ તરીકે: પ્રમાણિત ભાવ Costingના AS ખાનામાં લખેલા છે અને ખરેખર વપરાયેલા કાચા માલ પ્રમાણે ગોઠવાય છે.
- Controlના ચોખ્ખા નફા (C166) અને નાણાકીય પત્રકના કર પહેલાંના નફા વચ્ચેના ₹13,446,566.64ના તફાવતની સમજૂતી: Control C169માં જ આ તફાવત બતાવ્યો છે. કાર્યપત્રકનું Reco તેની સમજૂતી આપતું નથી.
- દરેક ફાઇલના વર્ષ અંગે નિર્ણય: ફાઇલોમાં વર્ષનાં લખાણ અલગ છે. Agentએ કોઈ વર્ષ પસંદ કર્યું નથી.
