# નિયમોની યાદી અને પરિણામ (મુસદ્દો) - ડેનિસ કેમ લેબ લિમિટેડ

| નિયમ | ભાગ | જૂથ | સ્થિતિ | તપાસ | સ્ત્રોત |
|---|---|---|---|---|---|
| R-IN-01 | general | inputs | PASS | મેપિંગમાં નામ આપેલી બધી 5 સ્ત્રોત ફાઇલ હાજર છે અને વાંચી શકાય છે | data/company_source/ |
| R-IN-02 | general | inputs | PASS | ટ્રાયલ બેલેન્સ: કુલ ઉધાર = કુલ જમા | 05_financial_statements_trial_balance.xlsx, '020618 Trial Balance' Grand Total row |
| R-IN-03 | company | inputs | INFO | વેચાણ ખાતાં: આ કંપનીનાં વેચાણ ખાતાં મળ્યાં નથી, તેથી ખાતાની લીટીઓની તપાસ થઈ શકતી નથી | supplied files |
| R-IN-04 | company | inputs | PASS | સ્ત્રોત ફાઇલની નકલો, નકલ કરતી વખતે લખેલા SHA256SUMS સાથે મળે છે | data/company_source/SHA256SUMS |
| R-IN-05 | company | inputs | REVIEW | જોડાણ બહારની વર્કબુક સાથે જોડાયેલું છે, જે મળી નથી | 01_cost_audit_annexure.xlsx external links |
| R-CTL-01 | company | allocation | PASS | P&L ખાના અને આધાર પરથી ફરી કરેલી Controlની પ્રાથમિક વહેંચણી Control પત્રક સાથે મળે છે | 03_costing_workings.xlsx, Control G8:U164 |
| R-CTL-02 | company | allocation | PASS | વિભાગ પ્રમાણે ચોખ્ખી રકમ (લીટી 166) મળે છે | Control row 166 |
| R-CTL-03 | company | allocation | PASS | સેવા વિભાગોની બીજી વહેંચણી (પાવર, બોરવેલ, RO, DM, બોઇલર, WFI, ETP, ફેક્ટરી ઓવરહેડ) મળે છે | Control rows 178-206 |
| R-CTL-04 | company | allocation | PASS | ગ્લાસ, પ્લાસ્ટિક અને એક્વા પલ્સની આખરી પડતર (લીટી 219) મળે છે | Control row 219 |
| R-CTL-05 | company | allocation | REVIEW | કાર્યપત્રકમાં ભૂલવાળાં ખાનાં (#REF!, #DIV/0!, #VALUE!) | Workings Control, Costing, CC Old |
| R-CTL-06 | company | allocation | REVIEW | Control પત્રકના AB:AE બાજુના ભાગમાં કુલની લીટીઓ પર #REF! છે | Control AB8:AE8, AB22:AE22, AB164:AE164, AB166:AE166 |
| R-PRD-01 | general | product | PASS | લખેલા ઇનપુટ અને Controlની રકમ પરથી ફરી ગણેલી ઉત્પાદન પડતર Costing પત્રક સાથે મળે છે (મર્યાદા ₹1) | Costing product rows |
| R-PRD-02 | general | product | PASS | ફરી ગણેલો CETA Wise સારાંશ કાર્યપત્રકના CETA Wise પત્રક સાથે મળે છે | CETA Wise rows 14-17 |
| R-PRD-03 | general | product | PASS | બધી ઉત્પાદન લીટીનો કાચો માલ = Controlનો વપરાયેલો કાચો માલ (C26) | Control!C26 |
| R-PRD-04 | company | product | PASS | બધી ઉત્પાદન લીટીનું પૅકિંગ = Controlનું પૅકિંગ મટિરિયલ (C28) | Control!C28 |
| R-PRD-05 | company | product | PASS | બધી ઉત્પાદન લીટીની રૂપાંતર પડતર = ગ્લાસ + પ્લાસ્ટિક + એક્વા પલ્સની પડતર | Control row 219 |
| R-PRD-06 | company | product | PASS | બધી ઉત્પાદન લીટીનું વહીવટી ઓવરહેડ = વહીવટી રકમ (F253) | Control!F253 |
| R-PRD-07 | company | product | PASS | બધી ઉત્પાદન લીટીનું નાણાકીય ઓવરહેડ = નાણાકીય રકમ (C255) | Control!C255 |
| R-PRD-08 | company | product | REVIEW | બધી ઉત્પાદન લીટીનું વેચાણ ઓવરહેડ = વેચાણ રકમ (F254) | Control!F254; Costing AH300 adds +4 |
| R-PRD-09 | company | product | PASS | બધી ઉત્પાદન લીટીનું ચોખ્ખું વેચાણ = Controlનું વેચાણ (E227) + કન્વર્ઝન ચાર્જ (E226) | Control!E227, E226 |
| R-QTY-01-own_30031000 | general | quantity | PASS | Formulation - IV Fluids (Own) (3003 1000): જોડાણ B1નું ઉત્પાદન = કાર્યપત્રક CETA Wiseનું ઉત્પાદન | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-own_30031000 | company | quantity | PASS | Formulation - IV Fluids (Own) (3003 1000): જોડાણ B1નો વેચાયેલો જથ્થો = કાર્યપત્રક CETA Wiseનો વેચાયેલો જથ્થો | Annexure B1 row 49; CETA Wise column I |
| R-QTY-01-own_30032000 | general | quantity | PASS | Formulation - IV Fluids (Own) (3003 2000): જોડાણ B1નું ઉત્પાદન = કાર્યપત્રક CETA Wiseનું ઉત્પાદન | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-own_30032000 | company | quantity | PASS | Formulation - IV Fluids (Own) (3003 2000): જોડાણ B1નો વેચાયેલો જથ્થો = કાર્યપત્રક CETA Wiseનો વેચાયેલો જથ્થો | Annexure B1 row 49; CETA Wise column I |
| R-QTY-01-own_30049085 | general | quantity | PASS | Formulation - IV Fluids (Own) (3004 9085): જોડાણ B1નું ઉત્પાદન = કાર્યપત્રક CETA Wiseનું ઉત્પાદન | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-own_30049085 | company | quantity | PASS | Formulation - IV Fluids (Own) (3004 9085): જોડાણ B1નો વેચાયેલો જથ્થો = કાર્યપત્રક CETA Wiseનો વેચાયેલો જથ્થો | Annexure B1 row 49; CETA Wise column I |
| R-QTY-01-job_30049085 | general | quantity | PASS | Formulation - IV Fluids (Job Work) (3004 9085): જોડાણ B1નું ઉત્પાદન = કાર્યપત્રક CETA Wiseનું ઉત્પાદન | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-job_30049085 | company | quantity | PASS | Formulation - IV Fluids (Job Work) (3004 9085): જોડાણ B1નો વેચાયેલો જથ્થો = કાર્યપત્રક CETA Wiseનો વેચાયેલો જથ્થો | Annexure B1 row 49; CETA Wise column I |
| R-QTY-03 | general | quantity | INFO | જોડાણ B1ની સ્થાપિત ક્ષમતા અને કુલ ઉત્પાદનની સરખામણી | Annexure B1 C15 |
| R-REC-01 | general | reconciliation | PASS | ફરી ગણેલો પોતાના ઉત્પાદનનો પડતર નફો = કાર્યપત્રક Reco D8 | Reco!D8 |
| R-REC-02 | company | reconciliation | PASS | ફરી ગણેલો જોબ વર્કનો પડતર નફો = કાર્યપત્રક Reco D9 | Reco!D9 |
| R-REC-03 | general | reconciliation | PASS | મેળમાંથી ફરી ગણેલો નાણાકીય નફો = કાર્યપત્રક Reco D32 | Reco!D32 |
| R-REC-04 | company | reconciliation | FAIL | કાર્યપત્રક Reco: નાણાકીય નફો (D32) = Control મુજબ સુધારેલો નફો (D33); તપાસ D34 શૂન્ય હોવી જોઈએ | Reco!D32:D34 |
| R-REC-05 | company | reconciliation | REVIEW | જોડાણ D2: નાણાકીય નફો = સુધારેલો નફો; તપાસ શૂન્ય હોવી જોઈએ | Annexure D2 D36:D38 |
| R-REC-06 | company | reconciliation | FAIL | જોડાણ D2નો સુધારેલો નફો = હાલના Controlનો સુધારેલો નફો (C166) | Annexure D2 D37; Control!C166 |
| R-ANN-01-own_30031000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 1000): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30031000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 1000): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30032000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 2000): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30032000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 2000): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3004 9085): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3004 9085): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-job_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): જોડાણ D1નો નફો = કાર્યપત્રક CETA Wiseનો નફો | Annexure D1; CETA Wise column P |
| R-ANN-02-job_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): જોડાણ B2ની વેચાણની પડતર = કાર્યપત્રક CETA Wiseની વેચાણની પડતર | Annexure B2 G46; CETA Wise column N |
| R-ANN-03 | company | annexure | FAIL | જોડાણ D1નો કુલ નફો = કાર્યપત્રક પરથી ફરી ગણેલો કુલ નફો | Annexure D1 E18 |
| R-ANN-04 | company | annexure | FAIL | જોડાણ D2નો નાણાકીય નફો = કાર્યપત્રક Recoનો નાણાકીય નફો | Annexure D2 D36; Reco D32 |
| R-ANN-05 | company | annexure | REVIEW | જોડાણ D1: 2017-18 અને 2016-17ના ખાનામાં અલગ આંકડા છે | Annexure D1 columns C:E and F:H |
| R-ANN-06 | company | annexure | PASS | જોડાણ A4ની ચોખ્ખી આવક = જોડાણ D1નું કુલ વેચાણ | Annexure A4 G18; D1 C18 |
| R-FIN-01 | company | financial | PASS | રોકડ પ્રવાહનો કર પહેલાંનો નફો = P&Lનો કર પહેલાંનો નફો (31 માર્ચ 2018ના વર્ષનો) | Cash Flow B8; P&L D19 |
| R-FIN-02 | company | financial | FAIL | કાર્યપત્રક Recoનો નાણાકીય નફો = 31 માર્ચ 2018ના વર્ષનો P&Lનો કર પહેલાંનો નફો | Reco D32; P&L D19 |
| R-FIN-03 | company | financial | FAIL | જોડાણ D2નો નાણાકીય નફો = 31 માર્ચ 2018ના વર્ષનો P&Lનો કર પહેલાંનો નફો | Annexure D2 D36; P&L D19 |
| R-FIN-04 | company | financial | REVIEW | જોડાણ D2નો નાણાકીય નફો = પાછલા વર્ષનો P&Lનો કર પહેલાંનો નફો | Annexure D2 D36; P&L F19 |
| R-FIN-05 | company | financial | REVIEW | Control C169 કર પહેલાંના નફા અને Controlના ચોખ્ખા નફા C166 વચ્ચેનો તફાવત બતાવે છે | Control!C169 |
| D-YR-01 | company | year | REVIEW | આપેલી ફાઇલોમાં વર્ષનાં લખાણ એકબીજા સાથે મળે છે | Annexure, A1-A3, workings, CRA-3, financial statements |
| D-YR-02 | company | year | REVIEW | જોડાણના આંકડા તેના મથાળાના વર્ષના (1 એપ્રિલ 2017થી 31 માર્ચ 2018) છે | Annexure external links; D3, D4; financial notes |
| D-MISS-01 | company | missing | INFO | મળ્યું નથી: જોડાણ જે કાર્યપત્રક સાથે જોડાયેલું છે તે ('Denis Costing 16-17 KJM.xlsx', 'Denis Cost Audit 1617' ફોલ્ડર) | supplied files |
| D-MISS-02 | company | missing | INFO | મળ્યું નથી: એક્સાઇઝ રિટર્ન સારાંશ 2016-17 ('Excise Return Summary 1617.xlsx'), જોડાણ B1ના નિકાસ વેચાણની લિંક | supplied files |
| D-MISS-03 | company | missing | INFO | મળ્યું નથી: જોડાણ B2માં વપરાયેલ કાચા માલની વિગત, જથ્થા અને ભાવ સાથે | supplied files |
| D-MISS-04 | company | missing | INFO | મળ્યું નથી: વિભાગ પ્રમાણે પગારના આધાર (Controlની લીટી 46માં લખેલી રકમ) અલગ ઇનપુટ તરીકે | supplied files |
| D-MISS-05 | company | missing | INFO | મળ્યું નથી: પૅકિંગ માલની પડતરના ઇનપુટ (બોટલ અને હૅંગરના ભાવ, પૅકિંગનું વજન) અલગ ઇનપુટ તરીકે | supplied files |
| D-MISS-06 | company | missing | INFO | મળ્યું નથી: ઉત્પાદન પ્રમાણે લિટર દીઠ કાચા માલના પ્રમાણિત ભાવ અલગ ઇનપુટ તરીકે | supplied files |
| D-MISS-07 | company | missing | INFO | મળ્યું નથી: Controlના ચોખ્ખા નફા (C166) અને નાણાકીય પત્રકના કર પહેલાંના નફા વચ્ચેના ₹13,446,566.64ના તફાવતની સમજૂતી | supplied files |
| D-MISS-08 | company | missing | INFO | મળ્યું નથી: દરેક ફાઇલના વર્ષ અંગે નિર્ણય | supplied files |
