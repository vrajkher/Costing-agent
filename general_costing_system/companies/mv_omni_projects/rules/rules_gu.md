# નિયમ યાદી અને પરિણામ (મુસદ્દો) - એમ. વી. ઓમની પ્રોજેક્ટ્સ (ઇન્ડિયા) લિમિટેડ, અમદાવાદ

CMAની તપાસ માટેનો મુસદ્દો. વર્ષ નક્કી નથી (REVIEW M-YR-01). નિયમો: 70. PASS 44, FAIL 0, REVIEW 16, INFO 10.

| નિયમ | ક્ષેત્ર | જૂથ | સ્થિતિ | તપાસ | સ્ત્રોત |
|---|---|---|---|---|---|
| M-SRC-01 | company | Source files | PASS | બધી સ્ત્રોત ફાઇલ SHA256SUMS સાથે મળે છે | data/company_source/SHA256SUMS |
| M-SRC-02 | company | Source files | REVIEW | વર્કબુકમાં Excelની ભૂલવાળા ખાનાં (#REF!, #VALUE! ...) નથી | 01, 03, 06, 07, 08, 10 |
| M-FS-01 | company | Financial statements | PASS | કામગીરીમાંથી આવક: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C7; Control C21 |
| M-FS-02 | company | Financial statements | PASS | અન્ય આવક: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C8; Control C32 |
| M-FS-03 | company | Financial statements | REVIEW | બાંધકામ અને પ્રોજેક્ટ ખર્ચ: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C12; Control C58 |
| M-FS-04 | company | Financial statements | PASS | WIP સ્ટોકમાં ફેરફાર: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C13; Control C65 |
| M-FS-05 | company | Financial statements | PASS | કર્મચારી લાભ ખર્ચ: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C14; Control C72 |
| M-FS-06 | company | Financial statements | PASS | નાણાકીય ખર્ચ: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C15; Control C84 |
| M-FS-07 | company | Financial statements | PASS | ઘસારો: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C16; Control C99 |
| M-FS-08 | company | Financial statements | REVIEW | અન્ય ખર્ચ: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C17; Control C172 |
| M-FS-09 | company | Financial statements | PASS | કુલ ખર્ચ: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C19; Control C174 |
| M-FS-10 | company | Financial statements | PASS | કર પહેલાંનો નફો: નાણાકીય પત્રક = Controlનું C ખાનું (output કાર્યપત્રક) | FS Profit and loss C21; Control C176 |
| M-FS-11 | company | Financial statements | PASS | માલ સ્ટોક અંતિમ: નોંધ = Control C56 (ચિહ્ન વગર) | FS NOTES E212; Control C56 |
| M-FS-12 | company | Financial statements | PASS | WIP અંતિમ: નોંધ = Control C64 (ચિહ્ન વગર) | FS NOTES E213; Control C64 |
| M-FS-13 | company | Financial statements | PASS | WIP શરૂઆત: નોંધ = Control C62 | FS NOTES F213; Control C62 |
| M-FS-14 | company | Financial statements | PASS | ભરપાઈ થયેલી મૂડી: પાકું સરવૈયું = જોડાણ D4 | FS BALANCE SHEET C7; annexure Part D4 D9 |
| M-FS-15 | company | Financial statements | PASS | અનામત અને સરપ્લસ: પાકું સરવૈયું = જોડાણ D4 | FS BALANCE SHEET C8; annexure Part D4 D10 |
| M-SCAN-01 | company | Scanned statements | PASS | સ્કેન કરેલા નફા-નુકસાનની આવક (પાનું 10, રાઉન્ડ) = નાણાકીય પત્રકની વર્કબુક | 02 scan page 10; 01 Profit and loss C7 |
| M-SCAN-02 | company | Scanned statements | PASS | સ્કેન કરેલા નફા-નુકસાનનો કર પહેલાંનો નફો (પાનું 10, રાઉન્ડ) = વર્કબુક | 02 scan page 10; 01 Profit and loss C21 |
| M-SCAN-03 | company | Scanned statements | PASS | સ્કેન કરેલા પાકા સરવૈયાનો સ્ટોક (પાનું 9) = નોંધનો સ્ટોક | 02 scan page 9; 01 NOTES E212+E213 |
| M-SCAN-04 | company | Scanned statements | PASS | સ્કેન કરેલી નોંધ 22નો અંતિમ WIP (પાનું 25) = WIP વર્કબુકનો કુલ | 02 scan page 25; 03 WIP16-17 D59 |
| M-SCAN-05 | company | Scanned statements | INFO | સ્કેન કરેલી PDF: પાનાંની સંખ્યા અને ટેક્સ્ટ | 02, 04, 05 |
| M-WIP-01 | company | WIP | PASS | WIP વર્કબુકનો શરૂઆતનો કુલ = પ્રોજેક્ટનો સરવાળો | 03 WIP16-17 C59 |
| M-WIP-02 | company | WIP | PASS | WIP વર્કબુકનો અંતિમ કુલ = પ્રોજેક્ટનો સરવાળો | 03 WIP16-17 D59 |
| M-WIP-03 | company | WIP | PASS | WIP શરૂઆતનો કુલ = Control C62 | 03 C59; 07 Control C62 |
| M-WIP-04 | company | WIP | PASS | WIP અંતિમ કુલ = Control C64 (ચિહ્ન વગર) | 03 D59; 07 Control C64 |
| M-WIP-05 | company | WIP | PASS | WIP સ્કેનનો કુલ (A+B+C+D) = WIP વર્કબુક F50માં CPWD બિલની રકમ | 04 scan page 3; 03 F50 |
| M-WIP-06 | company | WIP | PASS | WIP સ્કેનના ભાગ A + B + C + D = કુલ | 04 scan page 3 |
| M-WIP-07 | company | WIP | REVIEW | CPWDનો અંતિમ WIP સ્કેન કરેલા બિલના કુલથી અલગ છે | 03 D50, F50, G50, F51 |
| M-WIP-08 | company | WIP | REVIEW | કેટલાક અંતિમ WIP ખાનાં રકમ બાદ કરતા સૂત્ર તરીકે લખેલાં છે | 03 D10, D38, D39, D42 |
| M-CTL-01 | company | Control allocation | PASS | Output કાર્યપત્રક: Controlની દરેક લીટીમાં C = Dથી M (તપાસનું N ખાનું શૂન્ય, મર્યાદા ₹1) | 07 Control Sheet N |
| M-CTL-02 | company | Control allocation | PASS | Output કાર્યપત્રક: Controlના પેટા સરવાળા, માલ વપરાશ, WIP ફેરફાર, કુલ ખર્ચ અને કર પહેલાંનો નફો ફરી ગણ્યા | 07 Control Sheet |
| M-CTL-03 | company | Control allocation | REVIEW | Input કાર્યપત્રક: Controlની દરેક લીટીમાં C = Dથી M (તપાસનું N ખાનું શૂન્ય, મર્યાદા ₹1) | 06 Control Sheet N |
| M-CTL-04 | company | Control allocation | PASS | Input કાર્યપત્રક: Controlના પેટા સરવાળા, માલ વપરાશ, WIP ફેરફાર, કુલ ખર્ચ અને કર પહેલાંનો નફો ફરી ગણ્યા | 06 Control Sheet |
| M-CST-01 | company | Costing | PASS | Output કાર્યપત્રકનું Costing તેના Control પત્રકથી ફરી ગણ્યું | 07 Control Sheet; 07 Costing |
| M-CST-02 | company | Costing | PASS | Input કાર્યપત્રકનું Costing તેના Control પત્રકથી ફરી ગણ્યું (તેની પોતાની રચના) | 06 Control Sheet; 06 Costing |
| M-CST-03 | company | Annexure | PASS | જોડાણ Part C2 અને D1 = ફરી ગણેલી પ્રવૃત્તિ જૂથ પડતર | 08 Para C2 sheets, Part D1 |
| M-CST-civil | company | Costing | INFO | સિવિલ કામનો નફો | 07 Costing row 19; annexure Para C2-Civil |
| M-CST-roads | company | Costing | INFO | હાઇવે, રસ્તા, રેલ, પુલ વગેરેનું બાંધકામનો નફો | 07 Costing row 20; annexure Para C2-Roads,Rails |
| M-CST-pipelines | company | Costing | INFO | ગેસ અને પાણીની પાઇપલાઇન નાખવીનો નફો | 07 Costing row 21; annexure Para C2-Gas,Water Pipelines |
| M-CST-tele | company | Costing | INFO | ટેલિકોમ્યુનિકેશનનો નફો | 07 Costing row 22; annexure Para C2-Tele |
| M-CST-canals | company | Costing | INFO | નહેરોનો નફો | 07 Costing row 23; annexure Para C2-Canals |
| M-REC-01 | company | Reconciliation | PASS | પડતરનો નફો + પડતરમાં ન ગણેલી બાબતો = નાણાકીય પત્રકનો કર પહેલાંનો નફો | 07 Costing L24, L27; 01 Profit and loss C21 |
| M-REC-02 | company | Reconciliation | PASS | પડતરમાં ન ગણેલી બાબતોની યાદી = Control D231 કુલ | 07 Control D216:D229, D231 |
| M-REC-03 | company | Reconciliation | PASS | Output કાર્યપત્રકમાં કંપનીની મેળવણી તપાસ (Costing L31) | 07 Costing L28, L30, L31 |
| M-REC-04 | company | Reconciliation | REVIEW | Input કાર્યપત્રકમાં કંપનીની મેળવણી તપાસ (Costing J31) | 06 Costing J28, J30, J31 |
| M-REC-05 | company | Reconciliation | PASS | જોડાણ D2ની તપાસ (D35): D2નો નાણાકીય નફો - Control C178 | 08 Part D2 D32, D34, D35 |
| M-REC-06 | company | Reconciliation | PASS | જોડાણ D2ની લીટીઓનો સરવાળો D2ના નાણાકીય નફા જેટલો | 08 Part D2 D9:D32 |
| M-REC-07 | company | Reconciliation | PASS | જોડાણ D1નો કુલ નફો = D2નો પડતર નફો | 08 Part D1 E19; Part D2 D9 |
| M-REC-08 | company | Reconciliation | PASS | જોડાણ D1નો કુલ નફો = ફરી ગણેલો પડતર નફો | 08 Part D1 E19 |
| M-WRK-01 | company | Workings versions | REVIEW | Input કાર્યપત્રક (06) અને output કાર્યપત્રક (07) અલગ છે | 06 and 07, all sheets |
| M-WRK-02 | company | Workings versions | INFO | જોડાણની બહારની લિંક કાર્યપત્રકની ફાઇલનું નામ આપે છે | 08 externalLinks |
| M-WRK-03 | company | Workings versions | REVIEW | કાર્યપત્રકોમાં જૂની બહારની લિંક છે, કેટલીક બીજી કંપનીની | 06, 07 externalLinks |
| M-YR-01 | company | Year | REVIEW | નાણાકીય પત્રકો / કાર્યપત્રકો (2016-17) અને જોડાણ / નીતિ / CRA-3 (2017-18)નાં વર્ષનાં લખાણ અલગ છે | 07c_year_labels.csv |
| M-YR-02 | company | Year | REVIEW | જોડાણ Part A4માં 2017-18 અને 2016-17 બંને ખાનામાં એક જ આવક છે | 08 Part A 4 G10:H14 |
| M-YR-03 | company | Year | PASS | જોડાણ Part A4નું ગયા વર્ષનું ખાનું (H) = ગયા વર્ષના જોડાણના પાનાનું 2016-17 ખાનું | 08 Part A 4 H10:H14; 05 page 1 |
| M-YR-04 | company | Year | PASS | જોડાણ Part A4નું ચાલુ ખાનું (G, 2017-18 લખેલું) = ગયા વર્ષના જોડાણના પાનાનું 2016-17 ખાનું | 08 Part A 4 G10:G14; 05 page 1 |
| M-YR-05 | company | Year | REVIEW | સર્વિસ ટેક્સ ટર્નઓવર જોડાણનાં બંને ખાનામાં સરખો છે, અને મથાળું 2017-18 માટે એપ્રિલથી જૂન 17 કહે છે | 08 Part A 4 C26, G26, H26, A28; 05 page 1 |
| M-YR-06 | company | Year | REVIEW | છુપાયેલા Stock-in-hand પત્રકનું મથાળું 1-Apr-2014 થી 31-Mar-2015 છે | 06 and 07 Stock-in-hand B3, C38, D38 |
| M-YR-07 | company | Year | REVIEW | Details Req. પત્રકનું મથાળું 1 એપ્રિલ 2015 થી 31 માર્ચ 2017 છે અને તેમાં 2015-16 અને 2016-17નાં ખાનાં છે | 07 ' Details Req.' A3, C8, D8 |
| M-QTY-civil | company | Project counts | PASS | પ્રોજેક્ટની સંખ્યા, સિવિલ કામ: Details Req. 2016-17 = જોડાણ C1નાં બંને ખાનાં | 07 ' Details Req.' D9; 08 Part C1 |
| M-QTY-roads | company | Project counts | PASS | પ્રોજેક્ટની સંખ્યા, હાઇવે, રસ્તા, રેલ, પુલ વગેરેનું બાંધકામ: Details Req. 2016-17 = જોડાણ C1નાં બંને ખાનાં | 07 ' Details Req.' D10; 08 Part C1 |
| M-QTY-pipelines | company | Project counts | PASS | પ્રોજેક્ટની સંખ્યા, ગેસ અને પાણીની પાઇપલાઇન નાખવી: Details Req. 2016-17 = જોડાણ C1નાં બંને ખાનાં | 07 ' Details Req.' D11; 08 Part C1 |
| M-QTY-tele | company | Project counts | PASS | પ્રોજેક્ટની સંખ્યા, ટેલિકોમ્યુનિકેશન: Details Req. 2016-17 = જોડાણ C1નાં બંને ખાનાં | 07 ' Details Req.' D12; 08 Part C1 |
| M-QTY-canals | company | Project counts | PASS | પ્રોજેક્ટની સંખ્યા, નહેરો: Details Req. 2016-17 = જોડાણ C1નાં બંને ખાનાં | 07 ' Details Req.' D13; 08 Part C1 |
| M-POL-01 | company | Policy | REVIEW | ગેસ અને પાણીની પાઇપલાઇનને વહીવટી કે નાણાકીય ઉપરી ખર્ચની વહેંચણી મળતી નથી, અને સીધો વહીવટી ખર્ચ પણ નથી | 07 Costing D21, E21, H21, I21; policy A3 C29 |
| M-POL-02 | company | Policy | REVIEW | Output કાર્યપત્રકની નફાની લીટીઓ બાજુમાં લખેલા આંકડા | 07 Costing M21, M22 |
| M-POL-03 | company | Materials | INFO | RM & Utilitiesમાં માલ પ્રમાણે જથ્થો ખાલી છે | 07 RM & Utilities E10:G14 |
| M-TAX-01 | company | Indirect taxes | INFO | Part D6ના પરોક્ષ કરના આંકડા અને Details Req.ના D6 આંકડા | 08 Part D6; 07 ' Details Req.' E31:G45 |
| M-CRA-01 | company | Report | INFO | CRA-3 રિપોર્ટ કંપની અને પ્રવૃત્તિઓનું નામ આપે છે | 09 CRA-3 |
