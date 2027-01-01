# Kothi Steel Limited - પડતરની આખી સિસ્ટમ (CMAની તપાસ માટે મુસદ્દો)

આ ફાઇલમાં પાંચ ભાગ છે: specialist costing agent, knowledge base, industry knowledge base, rule engine, અને શરૂથી અંત સુધી ચલાવેલું પરિણામ.

ફોલ્ડર: /workspace/kothi-steel-costing-system/

- agent/ agentની વિગત અને ચાલતો પ્રોગ્રામ costing_agent.py
- knowledge_base/ કંપનીનું પડતર જ્ઞાન
- industry_knowledge_base/ સ્ટીલ ઉદ્યોગનું પડતર જ્ઞાન
- rule_engine/ નિયમો અને પરિણામ
- data/company_source/ કંપનીની મૂળ ફાઇલો (ખાનગી કંપની ડેટા)
- outputs/ ચલાવેલાં પરિણામ

કંપનીનો ડેટા ખાનગી છે. જાહેર repositoryમાં મૂકતાં પહેલાં data/company_source/ અને તેમાંથી બનેલાં પરિણામ મૂકવાં કે નહીં તે નક્કી કરવું.

GitHub પર કંઈ મોકલ્યું નથી, કોઈ email મોકલ્યો નથી, અને કંપનીનો ડેટા ક્યાંય અપલોડ કર્યો નથી.


# Specialist costing agent - વિગત (મુસદ્દો)

## હેતુ
Kothi Steel Limited (સ્ટીલ બિલેટ, કાસ્ટિંગ, TMT) માટે કંપનીના ઇનપુટમાંથી પ્રક્રિયા પડતરનો મુસદ્દો બનાવવો, rule engineથી તપાસવો, કંપનીનાં પોતાનાં પડતર પત્રકો સાથે સરખાવવો, પડતરના નફા અને નાણાકીય નફાનો મેળ કરવો, અને CMAને તપાસની યાદી આપવી.

## તે શું કરે છે
1. data/company_source/ની ફાઇલો ફક્ત વાંચે છે અને તેમના SHA-256 નોંધે છે.
2. વેચાણ ખાતાં, ટ્રાયલ બેલેન્સ અને સારાંશ પત્રક વાંચે છે.
3. જથ્થા અને વહેંચણીના આધાર કંપનીના કાર્યપત્રકમાંથી લે છે, કારણ કે તે આઠ ઇનપુટ ફાઇલમાં નથી.
4. ખર્ચ કેન્દ્રની વહેંચણી (Control / Proforma F) ફરી કરે છે, જેમાં પાવર અને કારખાનાના ઉપરી ખર્ચની વહેંચણી પણ છે.
5. ઉત્પાદનની પડતર ફરી ગણે છે: વજન પ્રમાણે કાચો માલ, ઉત્પાદન પ્રમાણે રૂપાંતર ખર્ચ, ચાલુ વર્ષની સરેરાશ પડતરે તૈયાર સ્ટોક, વહીવટ, વેચાણ અને નાણાકીય ખર્ચ.
6. ફરી ગણેલો દરેક આંકડો કંપનીના Costing અને Control પત્રક સાથે સરખાવે છે.
7. મેળ ફરી કરે છે.
8. Rule engine ચલાવે છે અને ગુજરાતી તથા અંગ્રેજીમાં મુસદ્દા અહેવાલ અને CMAની તપાસની યાદી લખે છે.

## તે શું કરતો નથી
- સહી, મંજૂરી, ફાઇલ કે મોકલવાનું કામ કરતો નથી.
- સ્ત્રોત ફાઇલો બદલતો નથી.
- તફાવત છુપાવતો નથી. દરેક FAIL અને REVIEW તપાસની યાદીમાં રહે છે.
- હિસાબની ગણતરી નક્કી કરતો નથી. તે CMA નક્કી કરે છે.

## ચલાવવાની રીત

    python3 agent/costing_agent.py
    python3 agent/costing_agent.py --data <folder> --out <folder>

## પરિણામની ફાઇલો (outputs/)
01 વેચાણ ખાતાનો સારાંશ, 02 ટ્રાયલ બેલેન્સ અને Control, 03 ફરી કરેલી ખર્ચ કેન્દ્રની વહેંચણી, 04 ફરી ગણેલી ઉત્પાદન પડતર, 05 કંપનીની પડતર સાથે સરખામણી, 06 મેળ, 07 નિયમોનાં પરિણામ, 08 પરિણામ JSON, 09 મુસદ્દા અહેવાલ (gu, en), 10 CMAની તપાસની યાદી (gu, en).

## વપરાતું જ્ઞાન
- knowledge_base/ કંપનીનું પડતર જ્ઞાન.
- industry_knowledge_base/ સ્ટીલની પ્રક્રિયા પડતરનું જ્ઞાન.
- rule_engine/ નિયમો, તેમના id, સ્ત્રોત અને પરિણામ.

## મર્યાદા
ફરી ગણતરી કંપનીના Control પત્રકના P&L ખાના અને વહેંચણીના આધારથી શરૂ થાય છે. કાચા માલનું મૂલ્ય (FIFO, લૅન્ડેડ કૉસ્ટ), ઘસારો અને જથ્થા ફક્ત આઠ ઇનપુટ ફાઇલમાંથી ફરી બનાવી શકાતા નથી, કારણ કે તે ઇનપુટ આપ્યા નથી.


# Kothi Steel Limited - પડતરનો knowledge base (મુસદ્દો)

કંપનીની ત્રણ પડતર ફાઇલો અને આઠ ઇનપુટ ફાઇલોમાંથી કાઢેલું જ્ઞાન. દરેક હકીકત સાથે સ્ત્રોત છે. CMAએ મંજૂર કર્યું નથી.

## K01. કંપની અને સમયગાળો

- કંપની Kothi Steel Limited, Godhra. પડતર હિસાબનો સમયગાળો 1 એપ્રિલ 2017થી 31 માર્ચ 2018. (સ્ત્રોત: Policy A1 B2, C29, C33; Annexure A4 A3)
- ત્રણ પ્લાન્ટ: ગોધરા (Godhra), શ્રીજલ પ્લાન્ટ અવાખલ (ભાડે), નર્મદા પ્લાન્ટ મમસા (ભાડે). (સ્ત્રોત: Policy A3 C9, E9-E13)
- ઉત્પાદનો: M.S. Ingots, Casting, CTD Bars, C.I. Mould, Billets, TMT Bars. 2017-18માં M.S. Ingots અને CTD Barsનું ઉત્પાદન બંધ છે. (સ્ત્રોત: Policy A2 C45; Summary C31)
- ગોધરાની રોલિંગ મિલ બંધ છે; તેનો ઘસારો પડતરમાં લીધો નથી. (સ્ત્રોત: Summary C32; Control D91)
- કાર્યપત્રકનાં Reco, Proforma A-E, ઉત્પાદનનાં પત્રકો અને List પર 2016-17 લખ્યું છે, પણ આંકડા 2017-18ના જોડાણ સાથે મળે છે. (સ્ત્રોત: Workings Reco C5, List B4; rule R-YR-01)

## K02. પડતર નીતિ

- પદ્ધતિ પ્રક્રિયા પડતર (process costing) છે. રૂપાંતરનો ખર્ચ પહેલાં પ્રક્રિયામાં લઈ જવાય છે, પછી પ્રક્રિયાની અંદર ઉત્પાદન જૂથ પ્રમાણે યોગ્ય આધારે વહેંચાય છે. (સ્ત્રોત: Policy A3 C15)
- કંપની સ્ટીલ સ્ક્રેપ ખરીદે છે અને તેમાંથી બિલેટ કે કાસ્ટિંગ બનાવે છે. કાચા માલનું મૂલ્ય FIFO અને લૅન્ડેડ કૉસ્ટ પર ગણાય છે. (સ્ત્રોત: Policy A3 C19)
- પગાર અને મજૂરી, સ્ટોર્સ અને સ્પેર્સ, રિપેર અને જાળવણી શક્ય ત્યાં ખર્ચ કેન્દ્રને સીધા ઓળખાય છે. બીજા ખર્ચ કારખાના, વહીવટ, વેચાણ-વિતરણ અને નાણાકીય ઉપરી ખર્ચ તરીકે ભેગા થાય છે. (સ્ત્રોત: Policy A3 C21)
- પાવર જેવી સેવાનો ખર્ચ અંદાજિત વપરાશ પ્રમાણે બીજાં ખર્ચ કેન્દ્રોમાં વહેંચાય છે. (સ્ત્રોત: Policy A3 C23)
- ઉત્પાદન ખર્ચ કેન્દ્રનો ખર્ચ તે કેન્દ્રના ઉત્પાદન પ્રમાણે ઉત્પાદનોમાં વહેંચાય છે. (સ્ત્રોત: Policy A3 C25)
- કારખાનાનો ઉપરી ખર્ચ, પાવર વહેંચ્યા પછી, ઉત્પાદન કેન્દ્રોના રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે. (સ્ત્રોત: Policy A3 C29)
- વહીવટી ખર્ચ, આ ખર્ચ ઉમેરતાં પહેલાંની વેચાણની પડતર પ્રમાણે વહેંચાય છે. (સ્ત્રોત: Policy A3 C31)
- નાણાકીય ખર્ચ વેચાણની પડતર પ્રમાણે વહેંચાય છે. સીધો વેચાણ ખર્ચ વેચાયેલા ઉત્પાદનને અને સામાન્ય વેચાણ ખર્ચ વેચાણની આવક પ્રમાણે વહેંચાય છે. (સ્ત્રોત: Policy A3 C33)
- ઘસારો મિલકતના ઉપયોગ પ્રમાણે ઉત્પાદન, વહીવટ કે વેચાણ ખર્ચમાં લેવાય છે. (સ્ત્રોત: Policy A3 C38)
- સ્ક્રેપ અને બગાડની રકમ વસૂલ થયેલા ભાવ પર ગણીને મુખ્ય ઉત્પાદનની પડતરમાંથી બાદ થાય છે. (સ્ત્રોત: Policy A3 C42)
- નાણાકીય હિસાબમાં તૈયાર માલ પડતર અથવા બજાર ભાવ, બેમાંથી ઓછા ભાવે; પડતર હિસાબમાં ચાલુ વર્ષની સરેરાશ પડતરે. (સ્ત્રોત: Policy A3 C46)
- આંતર-એકમ વ્યવહાર પડતરે ગણાય છે. સંબંધિત પક્ષના વ્યવહાર Part D5 મુજબ. (સ્ત્રોત: Policy A3 C50, C52)
- અસામાન્ય, એક વખતના અને પડતરમાં ન ગણાતા ખર્ચ પડતરમાં લેવાતા નથી; તે મેળના પત્રકમાં અલગ બતાવાય છે. (સ્ત્રોત: Policy A3 C56)
- પડતરના પત્રક વર્ષના અંતે બને છે, અને નાણાકીય રેકોર્ડની આવક-ખર્ચ તેનો આધાર છે. (સ્ત્રોત: Policy A3 C62, C64)

## K03. ખર્ચ કેન્દ્રો

- Control પત્રક (Proforma F)નાં ખાનાં: G ગોધરા રોલિંગ મિલ (CTD), H ગોધરા પ્લાન્ટ, I શ્રીજલ (અવાખલ), J નર્મદા (મમસા), K ગોધરા પાવર, L ગોધરા કારખાના ઉપરી ખર્ચ, M વહીવટ, N વેચાણ-વિતરણ, O નાણાકીય ખર્ચ. (સ્ત્રોત: Workings Control G4:O6)
- D ખાનું 'Not for Costing': દાન, વાહન વેચવાનું નુકસાન, ઇન્કમ ટૅક્સ, બંધ રોલિંગ મિલનો ઘસારો, P&M સ્ક્રેપ વેચાણ, રકમ પાછી લખેલી, સ્ટોકનો ફેરફાર. (સ્ત્રોત: Control D29, D43, D56, D91, D101, D108, D112)
- E ખાનું 'Direct Treatment': કાચો માલ (ગોધરા), એક્સાઇઝ અને ઉત્પાદનનું વેચાણ. (સ્ત્રોત: Control E13, E69:E76, E95:E102)

## K04. વહેંચણીના આધાર

- પગાર અને PF: સ્ટાફની સંખ્યા પ્રમાણે. કુલ સ્ટાફ 51. (સ્ત્રોત: Control row 9, 17, 19)
- સ્ટાફ કલ્યાણ અને બોનસ: સ્ટાફ + કામદાર પ્રમાણે. કુલ કામદાર 36. (સ્ત્રોત: Control row 10, 20, 21)
- મમસા (J) માટે PF, કલ્યાણ અને બોનસ પગારના પ્રમાણમાં (J17/F17) વહેંચ્યા છે. (સ્ત્રોત: Control J19, J20, J21)
- ડિરેક્ટરનો પગાર અને ગ્રૅચ્યુઇટી પૂરા વહીવટમાં. (સ્ત્રોત: Control M18, M22)
- સ્ટોર્સ અને સ્પેર્સ: સ્ટોર્સ વપરાશની ટકાવારી પ્રમાણે. ટકાવારીનો સરવાળો 100.3775% છે. (સ્ત્રોત: Control row 11, 25)
- પાવર: અવાખલ અને મમસાનો પાવર સીધો આપેલો; બાકી ગોધરા પાવર કેન્દ્રમાં. પછી ગોધરા પાવર ટકાવારી પ્રમાણે વહેંચાય છે: ગોધરા પ્લાન્ટ 97.4149%, કારખાના ઉપરી ખર્ચ 2.05%, વહીવટ 0.5351%. (સ્ત્રોત: Control row 26, 120-123)
- કારખાનાનો ઉપરી ખર્ચ પાવર પછી ગોધરા પ્લાન્ટમાં જાય છે (રોલિંગ મિલ શૂન્ય). (સ્ત્રોત: Control row 127-128)
- ગોધરાનાં ઉત્પાદનોમાં પગાર, પાવર, સ્ટોર્સ, રિપેર અને ઘસારો ઉત્પાદનના જથ્થા પ્રમાણે વહેંચાય છે. કારખાનાનો ઉપરી ખર્ચ કાચો માલ સહિતના ખર્ચ પ્રમાણે વહેંચાય છે. (સ્ત્રોત: Costing H7:N10)
- મમસાનો ખર્ચ બિલેટ અને TMTમાં ઉત્પાદનના પ્રમાણમાં વહેંચાય છે. (સ્ત્રોત: Costing row 19, 21)
- કાચા માલનો ખર્ચ ગોધરામાં કાસ્ટિંગ અને બિલેટ વચ્ચે વજન પ્રમાણે વહેંચાય છે: કાસ્ટિંગ 1.085, બિલેટ 0.867. મમસામાં બિલેટ 0.979, TMT 1.16. (સ્ત્રોત: Qty. D65:K65, D73:K73)

## K05. જથ્થાનું પત્રક

- કાચા માલનો વપરાશ = શરૂઆતનો સ્ટોક + ખરીદી − કાચા માલનું વેચાણ − અંતિમ સ્ટોક. કુલ 110,829.175 MT. (સ્ત્રોત: Qty. rows 11-18)
- ગોધરા વપરાશ 74,507.54 MT, અવાખલ 12,035.48 MT, મમસા 24,286.155 MT. (સ્ત્રોત: Qty. C18, H18, I18)
- બર્નિંગ લૉસ = વપરાશ − ઉત્પાદન. ગોધરા 2,965.358 MT (3.98%), અવાખલ 368.667 MT (3.06%), મમસા 1,770.15 MT (7.29%). (સ્ત્રોત: Qty. rows 28-30)
- કુલ ઉત્પાદન 105,725 MT. વેચાણ = ઉત્પાદન + શરૂઆતનો તૈયાર સ્ટોક − અંતિમ તૈયાર સ્ટોક. (સ્ત્રોત: Qty. rows 34-40)
- Runners & Risersનું ઉત્પાદન અને વપરાશ આ વર્ષે શૂન્ય છે. (સ્ત્રોત: Qty. rows 21-22; Summary C34)

## K06. ઉત્પાદનનાં પત્રકો

- ઉત્પાદનની પડતર = કાચો માલ + પગાર + પાવર + સ્ટોર્સ + સીધો ખર્ચ + રિપેર + ઘસારો + કારખાનાનો ઉપરી ખર્ચ − વસૂલાત. (સ્ત્રોત: Costing P7:P21)
- અવાખલ અને મમસાના સીધા ખર્ચમાં પ્લાન્ટનું ભાડું છે; કારખાનાના ઉપરી ખર્ચના ખાનામાં સુરક્ષા ખર્ચ છે. (સ્ત્રોત: Costing K17, K19, N17, N19)
- વેચાયેલા માલની પડતર = ઉત્પાદનની પડતર + શરૂઆતનો સ્ટોક − અંતિમ સ્ટોક. પછી વહીવટ, વેચાણ અને નાણાકીય ખર્ચ ઉમેરીને વેચાણની પડતર. (સ્ત્રોત: Costing rows 31-46)
- અંતિમ સ્ટોકની રકમમાં સૂત્રમાં વધારાની રકમ ઉમેરી છે: ગોધરા બિલેટ 18,90,000; અવાખલ 8,50,000; મમસા બિલેટ 2,00,000; TMT 3,580 × 1,402.05. (સ્ત્રોત: Costing J34, J40, J42, J44)
- Proforma B અને C દરેક ઉત્પાદન માટે ઉત્પાદનની પડતર અને વેચાણની પડતર બતાવે છે. Proforma D તૈયાર માલની હેરફેર, Proforma E વેચાણની પડતર અને નફો. (સ્ત્રોત: Workings B&C sheets, Proforma-D, Proforma-E)
- જોડાણ B2 દરેક ઉત્પાદનનું સંક્ષિપ્ત પડતર પત્રક છે, જે કાર્યપત્રકના Costing પત્રકમાંથી આંકડા લે છે. D1 ઉત્પાદન પ્રમાણે નફો બતાવે છે. (સ્ત્રોત: Annexure B2 sheets, D1)

## K07. નફાનો મેળ

- પડતર હિસાબ મુજબ નફો ₹2,03,98,617. (સ્ત્રોત: Reco E19; Costing S46)
- ઉમેરો: રકમ પાછી લખેલી ₹2,90,508 અને P&M સ્ક્રેપ વેચાણ ₹19,94,075. (સ્ત્રોત: Reco D25, D26)
- બાદ: દાન ₹1,06,800, વાહન વેચવાનું નુકસાન ₹8,54,105, ઇન્કમ ટૅક્સ ₹22,860, બંધ રોલિંગ મિલનો ઘસારો ₹4,01,869. (સ્ત્રોત: Reco D33:D37)
- સ્ટોક મૂલ્યાંકનનો તફાવત ₹70,63,560 (નાણાકીય સ્ટોક વધારો ₹6,25,85,077 − પડતર સ્ટોક વધારો ₹5,55,21,517). (સ્ત્રોત: Reco D42:E44)
- નાણાકીય હિસાબ મુજબ નફો ₹2,83,61,126. (સ્ત્રોત: Reco E47; Control C114; Annexure D2 D34)

## K08. કંપનીના ઇનપુટ

- ટ્રાયલ બેલેન્સ 1 એપ્રિલ 2017થી 31 માર્ચ 2018. કુલ વેચાણ ₹3,19,63,52,564. (સ્ત્રોત: TB A6, Sales Accounts)
- સારાંશ પત્રકમાં ઉત્પાદન પ્રમાણે વેચાણ, એક્સાઇઝ, VAT, અને અવાખલ તથા મમસાના કાચા માલનો વપરાશ છે. (સ્ત્રોત: Summary rows 7-27)
- ગોધરાનું બિલેટ વેચાણ ખાતું બે વાર આપ્યું છે; બંને સરખાં છે. (સ્ત્રોત: Files 06 and 07; rule R-IN-04)
- ભેગું બિલેટ ખાતું = ગોધરા + અવાખલ + નામ વગરનું ખાતું, જેમાં Kothi Steel Ltd (Mamsa)નું 38.055 MT આંતર-એકમ વેચાણ એક જ વાર છે. (સ્ત્રોત: Files 08, 09, 10; rule R-IN-05)
- જથ્થા, સ્ટાફની સંખ્યા, ટકાવારી અને શરૂઆતના સ્ટોકની રકમ ફક્ત કાર્યપત્રકમાં છે, આઠ ઇનપુટ ફાઇલમાં નથી. (સ્ત્રોત: Workings Qty., Control, Costing)

## K09. તફાવત અને તપાસવાની બાબતો

- શરૂઆતનો તૈયાર સ્ટોક 467.7 MT અને ટૅક્સ ઑડિટમાં 468 MT; વેચાણ માટે કાઢેલો જથ્થો 104,299.7 MT અને 104,300 MT. તફાવત 0.3 MT. (સ્ત્રોત: Costing G49:K50; Annexure B1 I55:I57)
- ગોધરા બિલેટ ખાતાનો જથ્થો 71,280.5 MT, સારાંશમાં 71,278.965 MT, પડતરમાં વેચાણ 71,217.325 MT. સારાંશ અને પડતર વચ્ચે 61.64 MT. (સ્ત્રોત: Qty. H38, H41)
- TMT ખાતાનો જથ્થો 18,545.34 MT, પડતરમાં વેચાણ 18,617.94 MT. તફાવત 72.6 MT. (સ્ત્રોત: TMT ledger; Costing K44)
- બોનસ: ટ્રાયલ બેલેન્સ ₹5,53,250, Control ₹5,53,350, તફાવત ₹100. (સ્ત્રોત: TB BONUS; Control C21)
- પ્રોફેશનલ ટૅક્સ: ટ્રાયલ બેલેન્સની બાકી ₹100, ઉધાર બાજુ ₹2,500 = Control. દંડ: VAT દંડ ₹15,500 + GST ફી ₹4,400 = Control ₹19,900. (સ્ત્રોત: TB; Control C49, C50)
- ગોધરાની સ્થાપિત ક્ષમતા કાર્યપત્રકમાં 66,000 MT, જોડાણમાં 2017-18 માટે 80,000 MT. (સ્ત્રોત: Billets-G E19; Annexure B1 A51)


# સ્ટીલ ઉદ્યોગનો પડતર knowledge base (મુસદ્દો)

આ કંપનીની નીતિ અને પત્રકોથી ટેકો મળતું સ્ટીલ, બિલેટ, કાસ્ટિંગ અને TMTનું પ્રક્રિયા પડતરનું જ્ઞાન, અને જ્યાં લાગુ પડે ત્યાં અગાઉનું સામાન્ય CMA પડતર જ્ઞાન. ઉદ્યોગના નિયમો ઉપજાવ્યા નથી.

## I01. સ્ટીલમાં પ્રક્રિયા પડતર

- [કંપનીની ફાઇલ] આ કંપનીમાં કાચો માલ સ્ટીલ સ્ક્રેપ છે, જે બિલેટ કે કાસ્ટિંગમાં ફેરવાય છે. મમસામાં બિલેટમાંથી TMT બને છે. (સ્ત્રોત: Policy A3 C19; Qty. J34 formula)
- [સામાન્ય જ્ઞાન] સામાન્ય જ્ઞાન: પ્રક્રિયા પડતરમાં દરેક પ્રક્રિયાની પડતર અલગ ભેગી થાય છે અને આગળની પ્રક્રિયામાં જાય છે. (સ્ત્રોત: Earlier general costing KB C05.3)

## I02. બર્નિંગ લૉસ અને ઉપજ

- [કંપનીની ફાઇલ] કાર્યપત્રક બર્નિંગ લૉસ = કાચા માલનો વપરાશ − ઉત્પાદન ગણે છે, અને તેને વપરાશની ટકાવારીમાં બતાવે છે. (સ્ત્રોત: Qty. rows 28-30)
- [સામાન્ય જ્ઞાન] સામાન્ય જ્ઞાન: પ્રક્રિયામાં સામાન્ય નુકસાન સારા ઉત્પાદનની પડતરમાં ભળે છે; અસામાન્ય નુકસાન અલગ બતાવાય છે. આ કંપનીએ નુકસાનને સામાન્ય કે અસામાન્ય એમ વહેંચ્યું નથી. (સ્ત્રોત: Earlier general costing KB C05.3)

## I03. પાવર અને સેવા કેન્દ્ર

- [કંપનીની ફાઇલ] પાવર સેવા કેન્દ્ર છે. તેનો ખર્ચ અંદાજિત વપરાશ પ્રમાણે વહેંચાય છે. (સ્ત્રોત: Policy A3 C12, C23)
- [કંપનીની ફાઇલ] પાવરના યુનિટ ઉત્પાદન પ્રમાણે ગણ્યા છે: ગોધરા ₹5.04 પ્રતિ યુનિટ, મમસા (4.7 + 7.76)/2. (સ્ત્રોત: Costing rows 53-60)

## I04. સહ-ઉત્પાદન અને વજન

- [કંપનીની ફાઇલ] ગોધરામાં એક જ કાચા માલમાંથી કાસ્ટિંગ અને બિલેટ બને છે. કાચા માલનો ખર્ચ વજન પ્રમાણે વહેંચાય છે, જે વેચાણના ભાવ સાથે જોડાયેલું છે. (સ્ત્રોત: Qty. B65)
- [કંપનીની ફાઇલ] નીતિ કહે છે કે સ્ક્રેપની રકમ મુખ્ય ઉત્પાદનની પડતરમાંથી બાદ થાય છે; આ વર્ષે runners & risers શૂન્ય છે. (સ્ત્રોત: Policy A3 C42; Summary C34)

## I05. પડતર પત્રકનો સામાન્ય ક્રમ

- [સામાન્ય જ્ઞાન] સામાન્ય ક્રમ: કાચો માલ + મજૂરી + સીધો ખર્ચ = પ્રાથમિક પડતર; + કારખાનાનો ઉપરી ખર્ચ = ઉત્પાદનની પડતર; ± તૈયાર સ્ટોક = વેચાયેલા માલની પડતર; + વહીવટ અને વેચાણ ખર્ચ = વેચાણની પડતર; વેચાણ − પડતર = નફો. (સ્ત્રોત: Earlier costing plan cma_india_costing.md section 1.1)
- [કંપનીની ફાઇલ] આ કંપનીના પત્રકમાં નાણાકીય ખર્ચ પણ વેચાણની પડતરમાં ઉમેરાય છે. (સ્ત્રોત: Costing O31:O46)

## I06. પડતર અને નાણાકીય નફાનો મેળ

- [સામાન્ય જ્ઞાન] સામાન્ય જ્ઞાન: એક હિસાબમાં લીધેલો અને બીજામાં ન લીધેલો ખર્ચ કે આવક, અને સ્ટોક મૂલ્યાંકનનો તફાવત મેળમાં બતાવાય છે. (સ્ત્રોત: Earlier costing plan cma_india_costing.md section 1.1)
- [કંપનીની ફાઇલ] આ કંપનીમાં સ્ટોકનો તફાવત એટલા માટે છે કે નાણાકીય હિસાબમાં તૈયાર માલ પડતર કે બજાર ભાવ, જે ઓછું હોય તે, અને પડતર હિસાબમાં ચાલુ વર્ષની સરેરાશ પડતર. (સ્ત્રોત: Policy A3 C46; Reco rows 40-44)

## I07. દરખાસ્તો

- [દરખાસ્ત] દરખાસ્ત: દર વર્ષે જથ્થા, સ્ટાફની સંખ્યા અને વહેંચણીની ટકાવારી અલગ ઇનપુટ ફાઇલમાં લેવી, જેથી agent કાર્યપત્રક વગર પડતર બનાવી શકે. (સ્ત્રોત: Proposal, not from company files)
- [દરખાસ્ત] દરખાસ્ત: 61.64 MT, અંતિમ સ્ટોકમાં ઉમેરેલી રકમ અને 0.3 MTના તફાવતની સમજૂતી knowledge baseમાં નોંધ તરીકે ઉમેરવી. (સ્ત્રોત: Proposal, not from company files)


# નિયમોની યાદી અને પરિણામ (મુસદ્દો)

| નિયમ | જૂથ | સ્થિતિ | તપાસ | સ્ત્રોત |
|---|---|---|---|---|
| R-IN-01 | inputs | PASS | બધી 11 સ્ત્રોત ફાઇલ હાજર છે અને વાંચી શકાય છે | data/company_source/ |
| R-IN-02 | inputs | PASS | ટ્રાયલ બેલેન્સ: કુલ ઉધાર = કુલ જમા | 04_input_trial_balance.xlsx, Trial Balance!C183:D183 |
| R-IN-03-godhra_billet | inputs | PASS | Godhra billet sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Billet Godhra grand total row 2612 |
| R-IN-03-casting | inputs | PASS | Casting sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales of Casting grand total row 24 |
| R-IN-03-awakhal_billet | inputs | PASS | Awakhal billet sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales Of Billet grand total row 451 |
| R-IN-03-noname_billet | inputs | PASS | Billet sales ledger, plant not named: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales Of Billet grand total row 129 |
| R-IN-03-combined_billet | inputs | PASS | Combined billet sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales Of Billet grand total row 3168 |
| R-IN-03-tmt | inputs | PASS | TMT sales ledger: લીટીઓનો સરવાળો Grand Total જથ્થા જેટલો છે | Sales of TMT grand total row 1257 |
| R-IN-04 | inputs | PASS | ગોધરાનું બિલેટ વેચાણ ખાતું બે વાર (ફાઇલ 06 અને 07) આપ્યું છે; બંને સરખાં છે, તેથી એક જ વાર ગણ્યું છે | 06_input_godhra_billet_and_casting_sales.xlsx / 07_input_godhra_billet_sales.xlsx |
| R-IN-05 | inputs | PASS | ભેગું બિલેટ ખાતું = ગોધરા + અવાખલ + નામ વગરનું ખાતું; Kothi Steel Ltd (Mamsa)ને થયેલું આંતર-એકમ વેચાણ એક જ વાર ગણાય છે | 10_input_combined..., 08_input_awakhal... row 78-79, 09_input_billet_sales_plant_not_named... row 45-46 |
| R-IN-06 | inputs | REVIEW | 2,808.74 MT જથ્થાવાળા બિલેટ વેચાણ ખાતાનો પ્લાન્ટ ફાઇલમાં લખેલો નથી | 09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet' |
| R-QTY-01-opening | quantity | PASS | કાચો માલ opening: પ્લાન્ટના જથ્થાનો સરવાળો કંપનીના કુલ જેટલો (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-purchases | quantity | PASS | કાચો માલ purchases: પ્લાન્ટના જથ્થાનો સરવાળો કંપનીના કુલ જેટલો (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-closing | quantity | PASS | કાચો માલ closing: પ્લાન્ટના જથ્થાનો સરવાળો કંપનીના કુલ જેટલો (Qty. check zero) | 01_costing_workings.xlsx, Qty.!L column |
| R-QTY-01-sales | quantity | PASS | કાચા માલનું વેચાણ: પ્લાન્ટના જથ્થાનો સરવાળો કુલ જેટલો | Qty.!L14 |
| R-QTY-02 | quantity | PASS | કુલ વપરાયેલો કાચો માલ = કંપનીનો કુલ વપરાશ (110,829.175 MT) | Qty.!K18, W24 |
| R-QTY-03 | quantity | PASS | ઉત્પાદન પ્રમાણે વહેંચેલો કાચા માલનો વપરાશ ફરી કુલ જેટલો થાય છે | Qty.!O25, U25 |
| R-QTY-04 | quantity | PASS | કુલ ઉત્પાદન = 105,725 MT (ટૅક્સ ઑડિટ રિપોર્ટમાં પણ આ જ) | Costing!E47, E49 |
| R-QTY-05-godhra | quantity | PASS | godhraનું બર્નિંગ લૉસ ધન છે (વપરાશ > ઉત્પાદન) | Qty.!C28:I28 |
| R-QTY-05-awakhal | quantity | PASS | awakhalનું બર્નિંગ લૉસ ધન છે (વપરાશ > ઉત્પાદન) | Qty.!C28:I28 |
| R-QTY-05-mamsa | quantity | PASS | mamsaનું બર્નિંગ લૉસ ધન છે (વપરાશ > ઉત્પાદન) | Qty.!C28:I28 |
| R-QTY-06-ingots | quantity | PASS | M.S. Ingots (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 31 |
| R-QTY-06-casting | quantity | PASS | Casting (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 32 |
| R-QTY-06-cimould | quantity | PASS | C.I. Mould (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 33 |
| R-QTY-06-billets_g | quantity | PASS | Billets (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 34 |
| R-QTY-06-ctd | quantity | PASS | CTD Bars (Godhra): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 38 |
| R-QTY-06-billets_a | quantity | PASS | Billets (Awakhal): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 40 |
| R-QTY-06-billets_m | quantity | PASS | Billets (Mamsa): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 42 |
| R-QTY-06-tmt | quantity | PASS | TMT Bars (Mamsa): ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાણ | Costing row 44 |
| R-QTY-07 | quantity | FAIL | તૈયાર માલનો શરૂઆતનો સ્ટોક: પડતરમાં 467.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 468 MT | Costing!G46 vs G49; annexure B1!I55:I57 |
| R-QTY-08 | quantity | FAIL | વેચાણ માટે કાઢેલો જથ્થો: પડતરમાં 104,299.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 104,300 MT | Costing!K46 vs K49; annexure B1!I55:I57 |
| R-QTY-09 | quantity | PASS | તૈયાર માલનો અંતિમ સ્ટોક: પડતર અને ટૅક્સ ઑડિટ રિપોર્ટ | Costing!I46 vs I49 |
| R-QTY-10 | quantity | PASS | જોડાણ B1નું બિલેટ ઉત્પાદન = ગોધરા + અવાખલ + મમસાનું બિલેટ ઉત્પાદન | 02_cost_audit_annexure.xlsx, B1!G23 |
| R-QTY-11-Godhra | quantity | INFO | Godhraનું ઉત્પાદન 71,542.182 MT, સ્થાપિત ક્ષમતા 80,000 MT = 89.43% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-11-Awakhal | quantity | INFO | Awakhalનું ઉત્પાદન 11,666.813 MT, સ્થાપિત ક્ષમતા 12,000 MT = 97.22% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-11-Mamsa | quantity | INFO | Mamsaનું ઉત્પાદન 22,516.005 MT, સ્થાપિત ક્ષમતા 25,200 MT = 89.35% | Annexure B1 note 1 and B1!N54:P57 |
| R-QTY-12 | quantity | REVIEW | ગોધરાની સ્થાપિત ક્ષમતા: કાર્યપત્રકના Proforma Bમાં 66,000 MT, જોડાણ B1ની નોંધ 1માં 2017-18 માટે 80,000 MT | Workings Billets-G!E19 vs annexure B1!A51 |
| R-SAL-01-casting | sales | PASS | Casting: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | Casting sales ledger |
| R-SAL-01-billets_g | sales | FAIL | Billets Godhra: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | Godhra billet sales ledger |
| R-SAL-01-billets_a | sales | PASS | Billets Awakhal: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | Awakhal billet sales ledger |
| R-SAL-01-billets_m | sales | REVIEW | Billets Mamsa: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | No ledger named Mamsa |
| R-SAL-01-tmt | sales | FAIL | TMT Bars: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | TMT sales ledger |
| R-SAL-02-godhra | sales | PASS | ગોધરા બિલેટ: સારાંશનો જથ્થો 71,278.965 - 61.64 = પડતરમાં વેચાણ 71,217.325 | Qty.!H41 formula '=71278.965-61.64-H40'; Qty.!H38 closing '=-264.247-61.64' |
| R-SAL-03-casting | sales | PASS | કાસ્ટિંગ ખાતાનું ચોખ્ખું વેચાણ = પડતરનું ચોખ્ખું વેચાણ | Casting ledger; Costing!R32 |
| R-SAL-03-awakhal | sales | PASS | અવાખલ ખાતાની રકમ = પડતરનું ચોખ્ખું વેચાણ | Awakhal ledger Grand Total Value; Costing!R40 |
| R-SAL-03-combined | sales | PASS | ભેગા બિલેટ ખાતાનું ચોખ્ખું વેચાણ (10,35,096 ઉધાર પછી) = પડતરમાં બધા બિલેટનું ચોખ્ખું વેચાણ | Combined ledger Grand Total 'Sales Of Billet' column; TB 'Sales Of Billet'; Proforma-E!J19 |
| R-SAL-03-tmt | sales | PASS | TMT ખાતાની રકમ + TMT IGST વેચાણ (ટ્રાયલ બેલેન્સ) = પડતરનું TMT ચોખ્ખું વેચાણ | TMT ledger; TB 'Sales of TMT IGST'; Costing!R44 |
| R-SAL-04 | sales | PASS | ટ્રાયલ બેલેન્સનું કુલ વેચાણ = સારાંશનું કુલ ચોખ્ખું વેચાણ | TB 'Sales Accounts' closing; summary G17 |
| R-SAL-05 | sales | INFO | ગોધરા બિલેટ ખાતાની રકમ અને પડતરનું ગોધરા બિલેટ ચોખ્ખું વેચાણ | Godhra ledger Grand Total; Costing!R34 |
| R-TB-17 | trial_balance | PASS | Controlના P&L ખાનામાં 'Salaries & Wages' = ટ્રાયલ બેલેન્સ (Salary, Wages) | Control!C17; 04_input_trial_balance.xlsx |
| R-TB-18 | trial_balance | PASS | Controlના P&L ખાનામાં 'Director Salary' = ટ્રાયલ બેલેન્સ (Directors Salary) | Control!C18; 04_input_trial_balance.xlsx |
| R-TB-19 | trial_balance | PASS | Controlના P&L ખાનામાં 'PF and Leave Encashments' = ટ્રાયલ બેલેન્સ (Employers Contribution to PF, Leave Encashment, Employers Contribution to ESIC) | Control!C19; 04_input_trial_balance.xlsx |
| R-TB-20 | trial_balance | PASS | Controlના P&L ખાનામાં 'Staff and Labour Welfare' = ટ્રાયલ બેલેન્સ (Staff Welfare) | Control!C20; 04_input_trial_balance.xlsx |
| R-TB-21 | trial_balance | FAIL | Controlના P&L ખાનામાં 'Bonus' = ટ્રાયલ બેલેન્સ (BONUS) | Control!C21; 04_input_trial_balance.xlsx |
| R-TB-22 | trial_balance | PASS | Controlના P&L ખાનામાં 'Gratuity' = ટ્રાયલ બેલેન્સ (Gratuity) | Control!C22; 04_input_trial_balance.xlsx |
| R-TB-26 | trial_balance | PASS | Controlના P&L ખાનામાં 'Power' = ટ્રાયલ બેલેન્સ (Power Charges) | Control!C26; 04_input_trial_balance.xlsx |
| R-TB-27 | trial_balance | PASS | Controlના P&L ખાનામાં 'Fuel - Diesel' = ટ્રાયલ બેલેન્સ (Diesel Expenses) | Control!C27; 04_input_trial_balance.xlsx |
| R-TB-28 | trial_balance | PASS | Controlના P&L ખાનામાં 'Labour Charges' = ટ્રાયલ બેલેન્સ (Labour Charges) | Control!C28; 04_input_trial_balance.xlsx |
| R-TB-29 | trial_balance | PASS | Controlના P&L ખાનામાં 'Donations & Gifts' = ટ્રાયલ બેલેન્સ (Gift & Donation) | Control!C29; 04_input_trial_balance.xlsx |
| R-TB-30 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rates & Taxes' = ટ્રાયલ બેલેન્સ (Rates & Taxes) | Control!C30; 04_input_trial_balance.xlsx |
| R-TB-31 | trial_balance | PASS | Controlના P&L ખાનામાં 'Legal & Professional Charges' = ટ્રાયલ બેલેન્સ (Legal & Professional Charges, Professional Fees) | Control!C31; 04_input_trial_balance.xlsx |
| R-TB-33 | trial_balance | PASS | Controlના P&L ખાનામાં 'Repairs & Maintenance - Plant' = ટ્રાયલ બેલેન્સ (Repairs To Others, Repairs to P&M) | Control!C33; 04_input_trial_balance.xlsx |
| R-TB-35 | trial_balance | PASS | Controlના P&L ખાનામાં 'Compensation Cess' = ટ્રાયલ બેલેન્સ (Compensation Cess (Exp)) | Control!C35; 04_input_trial_balance.xlsx |
| R-TB-36 | trial_balance | PASS | Controlના P&L ખાનામાં 'Water Exps.' = ટ્રાયલ બેલેન્સ (Water Exp) | Control!C36; 04_input_trial_balance.xlsx |
| R-TB-37 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rent of portacryo tank' = ટ્રાયલ બેલેન્સ (Rent of Portacryo Tank (Gas)) | Control!C37; 04_input_trial_balance.xlsx |
| R-TB-41 | trial_balance | PASS | Controlના P&L ખાનામાં 'Insurance Charges' = ટ્રાયલ બેલેન્સ (Insurance Charges) | Control!C41; 04_input_trial_balance.xlsx |
| R-TB-42 | trial_balance | PASS | Controlના P&L ખાનામાં 'Freight & Octroi on Sales' = ટ્રાયલ બેલેન્સ (Freight Outward to Sales) | Control!C42; 04_input_trial_balance.xlsx |
| R-TB-44 | trial_balance | PASS | Controlના P&L ખાનામાં 'Bank Charges & Commission' = ટ્રાયલ બેલેન્સ (Bank Charges) | Control!C44; 04_input_trial_balance.xlsx |
| R-TB-49 | trial_balance | FAIL | Controlના P&L ખાનામાં 'Professional Tax' = ટ્રાયલ બેલેન્સ (Professional Tax) | Control!C49; 04_input_trial_balance.xlsx |
| R-TB-50 | trial_balance | FAIL | Controlના P&L ખાનામાં 'Penalty' = ટ્રાયલ બેલેન્સ (VAT Penalty) | Control!C50; 04_input_trial_balance.xlsx |
| R-TB-51 | trial_balance | PASS | Controlના P&L ખાનામાં 'Swachh Bharat Cess & KKC' = ટ્રાયલ બેલેન્સ (Swachh Bharat Cess Tax 0.5%, Krishi Kalyan Cess Tax 0.5%) | Control!C51; 04_input_trial_balance.xlsx |
| R-TB-55 | trial_balance | PASS | Controlના P&L ખાનામાં 'Advt. Exps.' = ટ્રાયલ બેલેન્સ (Advertisement Exps.) | Control!C55; 04_input_trial_balance.xlsx |
| R-TB-56 | trial_balance | PASS | Controlના P&L ખાનામાં 'Income Tax exps.' = ટ્રાયલ બેલેન્સ (Incometax) | Control!C56; 04_input_trial_balance.xlsx |
| R-TB-58 | trial_balance | PASS | Controlના P&L ખાનામાં 'Security Expenses' = ટ્રાયલ બેલેન્સ (Security Expense) | Control!C58; 04_input_trial_balance.xlsx |
| R-TB-59 | trial_balance | PASS | Controlના P&L ખાનામાં 'Interest' = ટ્રાયલ બેલેન્સ (Interest  to Bank, Interest To Bank (LC), Interest on Term Loan, Interest on Vehicle Loan, Interest on Loan (Deposit), Interest on Income Tax, Interest on Servicetax, Interest on EPF) | Control!C59; 04_input_trial_balance.xlsx |
| R-TB-60 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rent - Shreejal Plant' = ટ્રાયલ બેલેન્સ (Rent of Shreejal Plant) | Control!C60; 04_input_trial_balance.xlsx |
| R-TB-61 | trial_balance | PASS | Controlના P&L ખાનામાં 'Rent - Narmada Plant' = ટ્રાયલ બેલેન્સ (Rent of Narmada Plant, Rent of Jamuna Plant) | Control!C61; 04_input_trial_balance.xlsx |
| R-TB-65 | trial_balance | PASS | Controlના P&L ખાનામાં 'Shortage Of Finished Goods' = ટ્રાયલ બેલેન્સ (Shortage of Finish Goods) | Control!C65; 04_input_trial_balance.xlsx |
| R-TB-40 | trial_balance | PASS | Controlના P&L ખાનામાં 'Telephone, Postage, Communication' = ટ્રાયલ બેલેન્સ (Telephone Exps., Postage & Telegramme) | Control!C40; 04_input_trial_balance.xlsx |
| R-TB-106 | trial_balance | PASS | Controlના P&L ખાનામાં 'Interest Receipt' = ટ્રાયલ બેલેન્સ (Interest Receipt A/C.) | Control!C106; 04_input_trial_balance.xlsx |
| R-TB-13 | trial_balance | INFO | Controlનો કાચા માલનો કુલ ખર્ચ અને ટ્રાયલ બેલેન્સની કાચા માલની ખરીદી + અંદરનું ભાડું | Control!C13; TB purchase accounts |
| R-TB-96 | trial_balance | PASS | Controlનું 'Sales Castings' ઓછું એક્સાઇઝ = ટ્રાયલ બેલેન્સ (Sales of Casting) | Control!C96 + C70; 04_input_trial_balance.xlsx |
| R-TB-99 | trial_balance | PASS | Controlનું 'Sales Billets' ઓછું એક્સાઇઝ = ટ્રાયલ બેલેન્સ (Sales Of Billet) | Control!C99 + C74; 04_input_trial_balance.xlsx |
| R-TB-100 | trial_balance | PASS | Controlનું 'Sales TMT Bars' ઓછું એક્સાઇઝ = ટ્રાયલ બેલેન્સ (Sales of TMT, Sales of TMT IGST) | Control!C100 + C75; 04_input_trial_balance.xlsx |
| R-TB-49b | trial_balance | PASS | પ્રોફેશનલ ટૅક્સ: Control = ટ્રાયલ બેલેન્સની ઉધાર બાજુ (જમા 2,400 પછી બાકી અલગ છે) | Control!C49; TB 'Professional Tax' debit |
| R-TB-50b | trial_balance | PASS | Controlનો દંડ = ટ્રાયલ બેલેન્સનો VAT દંડ + GST ફી | Control!C50; TB 'VAT Penalty', 'GST Fees' |
| R-TB-102 | trial_balance | PASS | Controlનું કાચા માલનું વેચાણ + અન્ય સ્ક્રેપ વેચાણ (P&M) = ટ્રાયલ બેલેન્સનાં કાચા માલ વેચાણ ખાતાં | Control!C101, C102; TB 'Sales Of Raw Material', 'Sales of Raw Material (NE)' |
| R-TB-25 | trial_balance | INFO | Controlનો સ્ટોર્સ અને સ્પેર્સ ખર્ચ અને ટ્રાયલ બેલેન્સની સ્ટોર્સ ખરીદી + ભાડું/ડ્યુટી | Control!C25; TB stores accounts |
| R-TB-79 | trial_balance | REVIEW | Controlનો ઘસારો ટ્રાયલ બેલેન્સમાં અલગ ખાતા તરીકે મળતો નથી | Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance |
| R-ALC-01 | allocation | PASS | ફરી કરેલી ખર્ચ કેન્દ્રની વહેંચણી કંપનીના Control પત્રક જેટલી છે (દરેક લીટી, ખાનું અને કુલ) | Control rows 13-130, columns C-O |
| R-ALC-02 | allocation | PASS | Controlનાં બધાં 'Check to Be Zero' ખાનાં શૂન્ય છે | Control!P column |
| R-ALC-03 | allocation | REVIEW | સ્ટોર્સ વપરાશની ટકાવારીનો સરવાળો 100% | Control!F11 = SUM(G11:N11); H11 = 81.8775-7 |
| R-ALC-04 | allocation | PASS | પાવર વહેંચણીની ટકાવારીનો સરવાળો 100% | Control!F121 |
| R-ALC-05 | allocation | PASS | વહેંચેલો પાવર = પાવર ખર્ચ કેન્દ્રનો કુલ ખર્ચ | Control!F123 |
| R-ALC-06 | allocation | PASS | વહેંચેલો કારખાનાનો ઉપરી ખર્ચ = પાવર વહેંચણી પછીનો કારખાનાના ઉપરી ખર્ચનો કુલ | Control!F128 |
| R-ALC-07 | allocation | REVIEW | નીતિ: કારખાનાનો ઉપરી ખર્ચ રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે. ગોધરાનાં ઉત્પાદનો માટે કાર્યપત્રકનું સૂત્ર કાચા માલનો ખર્ચ પણ ગણે છે | Policy A3 (c) C29; Costing!N8 formula =(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13 |
| R-ALC-08 | allocation | REVIEW | કાચા માલના ખર્ચનું વજન: લેબલમાં 'કાચા માલની ગુણવત્તા પર આધારિત' લખ્યું છે, પણ 'ખરેખર વેચાણના ભાવ પર આધારિત' પણ લખ્યું છે | Qty.!B65 |
| R-ALC-09 | allocation | REVIEW | તૈયાર માલનો અંતિમ સ્ટોક ચાલુ વર્ષની સરેરાશ પડતર ઉપરાંત સૂત્રમાં ઉમેરેલી વધારાની રકમે ગણ્યો છે | Costing!J34, J40, J42, J44; policy A3 (f) C46 |
| R-PRD-01 | product_costing | PASS | ફરી કરેલી ઉત્પાદન પડતર કંપનીના Costing પત્રક જેટલી છે (બધાં ઉત્પાદન, બધા ખર્ચ) | Costing rows 7-21 and 31-44 |
| R-PRD-02 | product_costing | PASS | Costingની લીટી 25 'Check to be Zero' (ઉત્પાદનનો કુલ અને Control તથા Qty) બધાં શૂન્ય | Costing!E25:P25 |
| R-PRD-03 | product_costing | PASS | Costingની લીટી 48 'Check to be Zero' બધાં શૂન્ય | Costing!E48:R48 |
| R-PRD-04 | product_costing | PASS | જોડાણ D1નો કુલ નફો = ફરી ગણેલો પડતર નફો | Annexure D1!E20 |
| R-PRD-05 | product_costing | PASS | જોડાણ D1નો બિલેટ નફો = ગોધરા + અવાખલ + મમસા બિલેટનો નફો | Annexure D1!E17 |
| R-PRD-06 | product_costing | PASS | Proforma-Eનો કુલ નફો = Costingનો કુલ નફો | Proforma-E!K23, K25 |
| R-REC-01 | reconciliation | PASS | ફરી કરેલો મેળ નાણાકીય નફા ₹2,83,61,126 સુધી પહોંચે છે | Reco!E47, E49; Control!C114 |
| R-REC-02 | reconciliation | PASS | કંપનીના Reco મુજબ પડતર નફો ₹2,03,98,617 | Reco!E19 |
| R-REC-03 | reconciliation | PASS | જોડાણ D2નો નાણાકીય હિસાબ મુજબ નફો = Controlનો નાણાકીય નફો | Annexure D2!D34, D35 |
| R-REC-04 | reconciliation | PASS | સ્ટોક મૂલ્યાંકનનો તફાવત = જોડાણ D2 | Annexure D2!D25; Reco!E44 |
| R-YR-01 | year | FAIL | કાર્યપત્રકનાં પત્રકો પર 2016-17 લખ્યું છે, જ્યારે જોડાણ અને નીતિ 1 એપ્રિલ 2017થી 31 માર્ચ 2018 માટે છે | Reco!C5; Proforma-A!B8; B&C Ingots!C12; B&C Ingots!C99; Castings!C12; Castings!C99; C.I.Mould!C12; C.I.Mould!C99; B&C CTD Bars!C12; B&C CTD Bars!C99; Billets-G!C12; Billets-G!C99; Billets-A!C12; Billets-A!C99; Billets-M!C12; Billets-M!C99; TMT Bars-M!C12; TMT Bars-M!C99; Proforma-D!C4; Proforma-E!C4; List!B4 |
| R-POL-01 | policy | INFO | નીતિ: કાચા માલનું મૂલ્ય FIFO અને લૅન્ડેડ કૉસ્ટ પર | Policy A3 (b) C19 |
| R-POL-02 | policy | REVIEW | કાચા માલની ખરીદીનું રજિસ્ટર / FIFO કાર્યપત્રક આપ્યું નથી, તેથી ઇનપુટમાંથી કાચા માલનું મૂલ્ય ફરી બનાવી શકાતું નથી | Input files 04-11 |
| R-POL-03 | policy | INFO | સારાંશની નોંધ: કાચા માલની ખરીદી બધા પ્લાન્ટ માટે એકસાથે નોંધાઈ છે, તેથી ખરીદીની નોંધમાંથી પ્લાન્ટ પ્રમાણે વપરાશ મળતો નથી | 05_input_sales_excise_vat_rm_summary.xlsx, C39 |
| R-POL-04 | policy | PASS | સારાંશમાં અવાખલના કાચા માલના વપરાશની રકમ = Controlનો અવાખલનો કાચો માલ | Summary H26; Control!I13 |
| R-POL-05 | policy | PASS | સારાંશમાં મમસાના કાચા માલના વપરાશની રકમ = Controlનો મમસાનો કાચો માલ | Summary H27; Control!J13 |


# Kothi Steel Limited, Godhra - પડતરનું પરિણામ (CMAની તપાસ માટે મુસદ્દો)

સમયગાળો: 1 એપ્રિલ 2017થી 31 માર્ચ 2018. Specialist costing agent દ્વારા તૈયાર. આ મુસદ્દો છે. તેના પર સહી કરી નથી, તે ફાઇલ કર્યો નથી અને ક્યાંય મોકલ્યો નથી.

## કામનો ક્રમ

1. ઇનપુટ: ટ્રાયલ બેલેન્સ, વેચાણ/એક્સાઇઝ/VAT/કાચા માલનો સારાંશ, વેચાણ ખાતાં, અને કંપનીનું કાર્યપત્રક (ઇનપુટ ફાઇલોમાં ન હોય તેવા જથ્થા અને વહેંચણીના આધાર માટે).
2. તપાસના નિયમો: 114 નિયમ ચલાવ્યા. PASS 89, FAIL 8, REVIEW 9, INFO 8.
3. P&L ખાના અને વહેંચણીના આધાર પરથી ખર્ચ કેન્દ્રની વહેંચણી ફરી કરી: કંપનીના Control પત્રકથી 0 ખાનાં જુદાં છે.
4. ઉત્પાદનની પડતર ફરી ગણીને કંપનીના Costing પત્રક સાથે સરખાવી: 184 આંકડા સરખાવ્યા, 0માં ₹1થી વધુ તફાવત છે.
5. પડતરના નફા અને નાણાકીય નફાનો મેળ.
6. આ મુસદ્દા અહેવાલ અને CMA માટે તપાસની યાદી.

## ઉત્પાદનની પડતર (ફરી ગણેલી)

| ઉત્પાદન | ઉત્પાદન MT | ઉત્પાદન પડતર ₹ | વેચાયેલ MT | વેચાણની પડતર ₹ | ચોખ્ખું વેચાણ ₹ | નફો ₹ |
|---|---:|---:|---:|---:|---:|---:|
| M.S. Ingots (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Casting (Godhra) | 173.480 | 60,28,658.52 | 173.480 | 61,37,935.95 | 61,56,951.00 | 19,015.05 |
| C.I. Mould (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Godhra) | 71,368.702 | 2,08,01,57,103.27 | 71,217.325 | 2,11,05,46,354.95 | 2,12,60,20,108.00 | 1,54,73,753.05 |
| CTD Bars (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Awakhal) | 11,666.813 | 33,80,79,039.89 | 11,577.570 | 34,04,75,844.55 | 34,35,89,931.00 | 31,14,086.45 |
| Billets (Mamsa) | 2,673.775 | 7,62,56,047.66 | 2,713.385 | 7,84,40,135.37 | 7,87,88,807.00 | 3,48,671.63 |
| TMT Bars (Mamsa) | 19,842.230 | 64,04,89,890.62 | 18,617.940 | 60,58,52,765.82 | 60,72,95,857.00 | 14,43,091.18 |
| કુલ | 1,05,725.000 | 3,14,10,10,739.96 | 1,04,299.700 | 3,14,14,53,036.64 | 3,16,18,51,654.00 | 2,03,98,617.36 |

## મેળ

| વિગત | ₹ |
|---|---:|
| પડતર હિસાબ મુજબ નફો | 2,03,98,617.36 |
| ઉમેરો: પડતર હિસાબમાં ન લીધેલી આવક | 22,84,583.00 |
| બાદ: પડતર હિસાબમાં ન લીધેલો ખર્ચ | -13,85,634.00 |
| સ્ટોક મૂલ્યાંકનનો તફાવત (નાણાકીય - પડતર) | 70,63,559.64 |
| નાણાકીય હિસાબ મુજબ નફો (ફરી ગણેલો) | 2,83,61,126.00 |
| નાણાકીય હિસાબ મુજબ નફો (ચોપડા) | 2,83,61,126.00 |
| તફાવત | 0.00 |

## નિષ્ફળ અને તપાસવાના નિયમો

| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલ | તફાવત |
|---|---|---|---:|---:|---:|
| R-IN-06 | REVIEW | 2,808.74 MT જથ્થાવાળા બિલેટ વેચાણ ખાતાનો પ્લાન્ટ ફાઇલમાં લખેલો નથી | Mamsa (assumed earlier) | not stated | - |
| R-QTY-07 | FAIL | તૈયાર માલનો શરૂઆતનો સ્ટોક: પડતરમાં 467.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 468 MT | 468.000 | 467.700 | -0.300 |
| R-QTY-08 | FAIL | વેચાણ માટે કાઢેલો જથ્થો: પડતરમાં 104,299.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 104,300 MT | 1,04,300.000 | 1,04,299.700 | -0.300 |
| R-QTY-12 | REVIEW | ગોધરાની સ્થાપિત ક્ષમતા: કાર્યપત્રકના Proforma Bમાં 66,000 MT, જોડાણ B1ની નોંધ 1માં 2017-18 માટે 80,000 MT | 80,000.000 | 66,000.000 | -14,000.000 |
| R-SAL-01-billets_g | FAIL | Billets Godhra: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | 71,217.325 | 71,280.500 | 63.175 |
| R-SAL-01-billets_m | REVIEW | Billets Mamsa: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | 2,713.385 | - | - |
| R-SAL-01-tmt | FAIL | TMT Bars: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | 18,617.940 | 18,545.340 | -72.600 |
| R-TB-21 | FAIL | Controlના P&L ખાનામાં 'Bonus' = ટ્રાયલ બેલેન્સ (BONUS) | 5,53,250.000 | 5,53,350.000 | 100.000 |
| R-TB-49 | FAIL | Controlના P&L ખાનામાં 'Professional Tax' = ટ્રાયલ બેલેન્સ (Professional Tax) | 100.000 | 2,500.000 | 2,400.000 |
| R-TB-50 | FAIL | Controlના P&L ખાનામાં 'Penalty' = ટ્રાયલ બેલેન્સ (VAT Penalty) | 15,500.000 | 19,900.000 | 4,400.000 |
| R-TB-79 | REVIEW | Controlનો ઘસારો ટ્રાયલ બેલેન્સમાં અલગ ખાતા તરીકે મળતો નથી | - | 3,36,37,873.000 | - |
| R-ALC-03 | REVIEW | સ્ટોર્સ વપરાશની ટકાવારીનો સરવાળો 100% | 100.000 | 100.377 | 0.377 |
| R-ALC-07 | REVIEW | નીતિ: કારખાનાનો ઉપરી ખર્ચ રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે. ગોધરાનાં ઉત્પાદનો માટે કાર્યપત્રકનું સૂત્ર કાચા માલનો ખર્ચ પણ ગણે છે | conversion cost | includes RM | - |
| R-ALC-08 | REVIEW | કાચા માલના ખર્ચનું વજન: લેબલમાં 'કાચા માલની ગુણવત્તા પર આધારિત' લખ્યું છે, પણ 'ખરેખર વેચાણના ભાવ પર આધારિત' પણ લખ્યું છે | - | - | - |
| R-ALC-09 | REVIEW | તૈયાર માલનો અંતિમ સ્ટોક ચાલુ વર્ષની સરેરાશ પડતર ઉપરાંત સૂત્રમાં ઉમેરેલી વધારાની રકમે ગણ્યો છે | 0 | 79,59,339.000 | - |
| R-YR-01 | FAIL | કાર્યપત્રકનાં પત્રકો પર 2016-17 લખ્યું છે, જ્યારે જોડાણ અને નીતિ 1 એપ્રિલ 2017થી 31 માર્ચ 2018 માટે છે | 2017-18 | 2016-17 | - |
| R-POL-02 | REVIEW | કાચા માલની ખરીદીનું રજિસ્ટર / FIFO કાર્યપત્રક આપ્યું નથી, તેથી ઇનપુટમાંથી કાચા માલનું મૂલ્ય ફરી બનાવી શકાતું નથી | - | - | - |

## જે ઇનપુટ મળ્યા નથી

- કાચા માલની ખરીદીનું રજિસ્ટર / FIFO મૂલ્યાંકનનું કાર્યપત્રક: કાચા માલના વપરાશની રકમ સ્વતંત્ર રીતે ફરી બનાવવા જોઈએ. પ્લાન્ટ પ્રમાણેની રકમ કંપનીના Control પત્રક અને સારાંશમાંથી લીધી છે.
- પ્લાન્ટ પ્રમાણે કાચા માલના સ્ટોકના જથ્થા (શરૂઆત, ખરીદી, વેચાણ, અંત) અલગ ઇનપુટ તરીકે: ફક્ત કાર્યપત્રકના Qty. પત્રકમાં છે ('As per data provided by Co.'). સારાંશની નોંધ મુજબ ખરીદી બધા પ્લાન્ટ માટે એકસાથે નોંધાઈ છે.
- ઉત્પાદન અને તૈયાર માલના સ્ટોકના જથ્થા અલગ ઇનપુટ તરીકે: ફક્ત કાર્યપત્રકના Qty. પત્રકમાં છે.
- ખર્ચ કેન્દ્ર પ્રમાણે સ્ટાફ અને કામદારોની સંખ્યા, સ્ટોર્સ વપરાશની ટકાવારી, પાવરના યુનિટ અને પાવર વહેંચણીની ટકાવારી: વહેંચણીના આધાર ફક્ત Controlની લીટી 9-11 અને 120-121માં છે.
- ઘસારાનું પત્રક / કાયમી મિલકત રજિસ્ટર: ટ્રાયલ બેલેન્સમાં ઘસારો અલગ ખાતા તરીકે નથી.
- તૈયાર માલના શરૂઆતના સ્ટોકની રકમ (ગયા વર્ષના પડતર રેકોર્ડ): કાર્યપત્રકના Costingના H ખાનામાંથી લીધી છે.
- મમસા નામ સાથેનું મમસાનું બિલેટ વેચાણ ખાતું: નામ વગરનું ખાતું (2,808.74 MT) મમસાના પડતર વેચાણ (2,713.385 MT) સાથે મળતું નથી.
- ગોધરા બિલેટના જથ્થામાં 61.64 MT અને અંતિમ સ્ટોકની રકમમાં ઉમેરેલી વધારાની રકમની સમજૂતી: CMA આ ગોઠવણો સ્વીકારે તે પહેલાં જોઈએ.
- ટૅક્સ ઑડિટ રિપોર્ટ (ફક્ત કાર્યપત્રક અને જોડાણમાં ટાંકેલા આંકડા મળે છે): 0.3 MTનો તફાવત મૂળ રિપોર્ટ સુધી તપાસી શકાતો નથી.

## CMAની તપાસ

CMAએ દરેક FAIL અને REVIEW બાબત તપાસવી, તેની ગણતરી નક્કી કરવી, અને પછી જ મંજૂરી આપવી. Agent સહી કરતો નથી કે ફાઇલ કરતો નથી.


# CMA માટે તપાસની યાદી (મુસદ્દો)

| નિયમ | સ્થિતિ | તપાસ | નોંધ | સ્ત્રોત |
|---|---|---|---|---|
| R-IN-06 | REVIEW | 2,808.74 MT જથ્થાવાળા બિલેટ વેચાણ ખાતાનો પ્લાન્ટ ફાઇલમાં લખેલો નથી | 2,808.74 MT જથ્થો મમસાના પડતર વેચાણ 2,713.385 MT જેટલો નથી. CMAની ખાતરી વગર આ ખાતાને મમસાનું ન ગણવું. | 09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet' |
| R-QTY-07 | FAIL | તૈયાર માલનો શરૂઆતનો સ્ટોક: પડતરમાં 467.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 468 MT | તફાવત 0.3 MT છે, જે પત્રકની પોતાની 'Check to be zero' લીટીમાં પણ દેખાય છે. | Costing!G46 vs G49; annexure B1!I55:I57 |
| R-QTY-08 | FAIL | વેચાણ માટે કાઢેલો જથ્થો: પડતરમાં 104,299.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 104,300 MT | તફાવત 0.3 MT છે. | Costing!K46 vs K49; annexure B1!I55:I57 |
| R-QTY-12 | REVIEW | ગોધરાની સ્થાપિત ક્ષમતા: કાર્યપત્રકના Proforma Bમાં 66,000 MT, જોડાણ B1ની નોંધ 1માં 2017-18 માટે 80,000 MT | 66,000 MT એ જોડાણ B1ની નોંધ 2 મુજબ 2016-17ની ગોધરાની ક્ષમતા છે. કાર્યપત્રકમાં ગયા વર્ષની ક્ષમતા રહી ગઈ લાગે છે. | Workings Billets-G!E19 vs annexure B1!A51 |
| R-SAL-01-billets_g | FAIL | Billets Godhra: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | સારાંશ પત્રકમાં જથ્થો 71278.965 MT. | Godhra billet sales ledger |
| R-SAL-01-billets_m | REVIEW | Billets Mamsa: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | મમસા નામનું કોઈ ખાતું નથી. નામ વગરના ખાતામાં 2808.74 MT છે. સારાંશ પત્રકમાં જથ્થો 2713.385 MT છે. | No ledger named Mamsa |
| R-SAL-01-tmt | FAIL | TMT Bars: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | સારાંશ પત્રકમાં જથ્થો 18617.94 MT. | TMT sales ledger |
| R-TB-21 | FAIL | Controlના P&L ખાનામાં 'Bonus' = ટ્રાયલ બેલેન્સ (BONUS) |  | Control!C21; 04_input_trial_balance.xlsx |
| R-TB-49 | FAIL | Controlના P&L ખાનામાં 'Professional Tax' = ટ્રાયલ બેલેન્સ (Professional Tax) |  | Control!C49; 04_input_trial_balance.xlsx |
| R-TB-50 | FAIL | Controlના P&L ખાનામાં 'Penalty' = ટ્રાયલ બેલેન્સ (VAT Penalty) |  | Control!C50; 04_input_trial_balance.xlsx |
| R-TB-79 | REVIEW | Controlનો ઘસારો ટ્રાયલ બેલેન્સમાં અલગ ખાતા તરીકે મળતો નથી | ઘસારાનું પત્રક / કાયમી મિલકત રજિસ્ટર આપ્યું નથી. | Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance |
| R-ALC-03 | REVIEW | સ્ટોર્સ વપરાશની ટકાવારીનો સરવાળો 100% | કુલ 100.3775% છે. પત્રક આ કુલથી ભાગે છે, તેથી આખી રકમ વહેંચાય છે. | Control!F11 = SUM(G11:N11); H11 = 81.8775-7 |
| R-ALC-07 | REVIEW | નીતિ: કારખાનાનો ઉપરી ખર્ચ રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે. ગોધરાનાં ઉત્પાદનો માટે કાર્યપત્રકનું સૂત્ર કાચા માલનો ખર્ચ પણ ગણે છે | વપરાયેલો આધાર લખેલી નીતિ સાથે મળે છે કે નહીં તે CMAએ નક્કી કરવાનું છે. | Policy A3 (c) C29; Costing!N8 formula =(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13 |
| R-ALC-08 | REVIEW | કાચા માલના ખર્ચનું વજન: લેબલમાં 'કાચા માલની ગુણવત્તા પર આધારિત' લખ્યું છે, પણ 'ખરેખર વેચાણના ભાવ પર આધારિત' પણ લખ્યું છે | RM Cost Weightage based on quality of RM Input. But this is actually dependent/based on sales realisation rate | Qty.!B65 |
| R-ALC-09 | REVIEW | તૈયાર માલનો અંતિમ સ્ટોક ચાલુ વર્ષની સરેરાશ પડતર ઉપરાંત સૂત્રમાં ઉમેરેલી વધારાની રકમે ગણ્યો છે | વધારાની રકમ: billets_g 1,890,000.00, billets_a 850,000.00, billets_m 200,000.00, tmt 5,019,339.00. નીતિ મુજબ પડતર હિસાબમાં તૈયાર માલ ચાલુ વર્ષની સરેરાશ પડતરે ગણાય છે. આ રકમ ઉમેરવાનું કારણ ફાઇલોમાં નથી. | Costing!J34, J40, J42, J44; policy A3 (f) C46 |
| R-YR-01 | FAIL | કાર્યપત્રકનાં પત્રકો પર 2016-17 લખ્યું છે, જ્યારે જોડાણ અને નીતિ 1 એપ્રિલ 2017થી 31 માર્ચ 2018 માટે છે | 21 ખાનાંમાં 2016-17 લખ્યું છે. Qty., Control અને Costing પર 2017-18 છે, અને આંકડા 2017-18ના જોડાણ સાથે મળે છે. | Reco!C5; Proforma-A!B8; B&C Ingots!C12; B&C Ingots!C99; Castings!C12; Castings!C99; C.I.Mould!C12; C.I.Mould!C99; B&C CTD Bars!C12; B&C CTD Bars!C99; Billets-G!C12; Billets-G!C99; Billets-A!C12; Billets-A!C99; Billets-M!C12; Billets-M!C99; TMT Bars-M!C12; TMT Bars-M!C99; Proforma-D!C4; Proforma-E!C4; List!B4 |
| R-POL-02 | REVIEW | કાચા માલની ખરીદીનું રજિસ્ટર / FIFO કાર્યપત્રક આપ્યું નથી, તેથી ઇનપુટમાંથી કાચા માલનું મૂલ્ય ફરી બનાવી શકાતું નથી | પ્લાન્ટ પ્રમાણે કાચા માલના વપરાશની રકમ Control (કંપનીનું કાર્યપત્રક) અને સારાંશ પત્રકમાંથી લીધી છે. | Input files 04-11 |

## જે ઇનપુટ મળ્યા નથી

- કાચા માલની ખરીદીનું રજિસ્ટર / FIFO મૂલ્યાંકનનું કાર્યપત્રક: કાચા માલના વપરાશની રકમ સ્વતંત્ર રીતે ફરી બનાવવા જોઈએ. પ્લાન્ટ પ્રમાણેની રકમ કંપનીના Control પત્રક અને સારાંશમાંથી લીધી છે.
- પ્લાન્ટ પ્રમાણે કાચા માલના સ્ટોકના જથ્થા (શરૂઆત, ખરીદી, વેચાણ, અંત) અલગ ઇનપુટ તરીકે: ફક્ત કાર્યપત્રકના Qty. પત્રકમાં છે ('As per data provided by Co.'). સારાંશની નોંધ મુજબ ખરીદી બધા પ્લાન્ટ માટે એકસાથે નોંધાઈ છે.
- ઉત્પાદન અને તૈયાર માલના સ્ટોકના જથ્થા અલગ ઇનપુટ તરીકે: ફક્ત કાર્યપત્રકના Qty. પત્રકમાં છે.
- ખર્ચ કેન્દ્ર પ્રમાણે સ્ટાફ અને કામદારોની સંખ્યા, સ્ટોર્સ વપરાશની ટકાવારી, પાવરના યુનિટ અને પાવર વહેંચણીની ટકાવારી: વહેંચણીના આધાર ફક્ત Controlની લીટી 9-11 અને 120-121માં છે.
- ઘસારાનું પત્રક / કાયમી મિલકત રજિસ્ટર: ટ્રાયલ બેલેન્સમાં ઘસારો અલગ ખાતા તરીકે નથી.
- તૈયાર માલના શરૂઆતના સ્ટોકની રકમ (ગયા વર્ષના પડતર રેકોર્ડ): કાર્યપત્રકના Costingના H ખાનામાંથી લીધી છે.
- મમસા નામ સાથેનું મમસાનું બિલેટ વેચાણ ખાતું: નામ વગરનું ખાતું (2,808.74 MT) મમસાના પડતર વેચાણ (2,713.385 MT) સાથે મળતું નથી.
- ગોધરા બિલેટના જથ્થામાં 61.64 MT અને અંતિમ સ્ટોકની રકમમાં ઉમેરેલી વધારાની રકમની સમજૂતી: CMA આ ગોઠવણો સ્વીકારે તે પહેલાં જોઈએ.
- ટૅક્સ ઑડિટ રિપોર્ટ (ફક્ત કાર્યપત્રક અને જોડાણમાં ટાંકેલા આંકડા મળે છે): 0.3 MTનો તફાવત મૂળ રિપોર્ટ સુધી તપાસી શકાતો નથી.

