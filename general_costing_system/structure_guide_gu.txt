# સામાન્ય પડતર સિસ્ટમ - રચનાની સમજૂતી

આ સિસ્ટમ Kothi Steelની પડતર સિસ્ટમને એવા ભાગોમાં વહેંચે છે જે સામાન્ય છે, જે એક ઉદ્યોગ માટે છે, અને જે એક કંપની માટે છે. બધાં પરિણામ CMAની તપાસ માટે મુસદ્દો છે. કશા પર સહી કરી નથી, કશું ફાઇલ કર્યું નથી કે મોકલ્યું નથી.

## કેવી રીતે ચલાવવું

    cd /workspace/costing-system-general
    python3 run.py --company kothi_steel

પરિણામ outputs/kothi_steel/માં આવે છે.

## ફોલ્ડરની રચના

    costing-system-general/
      run.py                              એક કંપની માટે agent ચલાવે છે
      specialist_costing_agent/           1. બધી પડતર માટે specialist costing agent
        costing_agent.py
        methods/control_sheet_process_costing.py
      knowledge_base/                     2. બધી પડતર માટેનું જ્ઞાન
      industry_knowledge_base/steel/      3. સ્ટીલ ઉદ્યોગનું જ્ઞાન
      rule_engine/                        4. rule engineનો સામાન્ય ભાગ
      companies/                          5. ઉમેરેલો ભાગ: દરેક કંપની માટે એક ફોલ્ડર
        kothi_steel/
          company_profile.json
          mapping.json
          knowledge_base/
          rules/
          data/company_source/
        _template/
      outputs/kothi_steel/                Kothi Steelના પરિણામ
      legacy_kothi/                       પહેલાંની Kothi Steel સિસ્ટમની વગર બદલેલી નકલ

## 1. બધી પડતર માટે specialist costing agent

ફાઇલ: specialist_costing_agent/costing_agent.py અને specialist_costing_agent/methods/control_sheet_process_costing.py

Agentને કંપનીનું નામ અપાય છે, જેમ કે --company kothi_steel. તે એ કંપનીનું profile, મેપિંગ, જ્ઞાન અને નિયમો વાંચે છે, પડતરની રીત ચલાવે છે, rule engine ચલાવે છે, અને પરિણામ લખે છે.

Agent અને પડતરની રીતમાં Kothi Steelની ફાઇલનાં નામ, પત્રકનાં નામ, ખાનાં, પ્લાન્ટ, ઉત્પાદન કે વર્ષ લખેલાં નથી. તે બધું companies/kothi_steel/mapping.jsonમાં છે.

પડતરની રીતમાં ગણતરી છે: Control પત્રક (Proforma F) પરથી ખર્ચ કેન્દ્રની વહેંચણી, જથ્થો, ઉત્પાદનની પડતર, કંપનીના પડતર પત્રક સાથે સરખામણી, અને મેળ. જે કંપનીનું કાર્યપત્રક આ Control પત્રકની રચના પ્રમાણે હોય તેના માટે તે ચાલે છે. જુદી રચના હોય તો નવી રીતની ફાઇલ જોઈએ.

## 2. બધી પડતર માટે knowledge base

ફોલ્ડર: knowledge_base/

અહીં કોઈ પણ કંપની માટે લાગુ પડતું સામાન્ય પડતર જ્ઞાન છે. પહેલાંના industry knowledge baseમાં સામાન્ય જ્ઞાન તરીકે નોંધેલી 4 હકીકતો અહીં છે: પ્રક્રિયા પડતરનો પ્રવાહ, સામાન્ય અને અસામાન્ય પ્રોસેસ લૉસ, પ્રાઇમ પડતરથી નફા સુધીનો ક્રમ, અને મેળમાં બતાવવાની બાબતો.

પહેલાંના knowledge baseમાં Kothi Steel વિશેની 59 હકીકતો હતી. તે હવે companies/kothi_steel/knowledge_base/માં છે.

## 3. કંપનીના ઉદ્યોગ માટે industry knowledge base

ફોલ્ડર: industry_knowledge_base/steel/

Kothi Steelનો ઉદ્યોગ સ્ટીલ છે. આ ફોલ્ડરમાં પહેલાંનો સ્ટીલ ઉદ્યોગનો knowledge base છે, 14 હકીકતો, વગર બદલે. દરેક હકીકત પર તે કોના માટે છે તેની નોંધ છે. બીજા ઉદ્યોગ માટે અલગ ફોલ્ડર બને, જેમ કે industry_knowledge_base/<ઉદ્યોગ>/. કંપનીના profileમાં ઉદ્યોગ લખેલો છે, તેથી agent સાચું ફોલ્ડર લે છે.

## 4. દરેક કંપની માટે rule engine

સામાન્ય ભાગ: rule_engine/rule_engine.py અને rule_engine/general_checks.json

સામાન્ય ભાગમાં નિયમનાં સાધનો અને 12 સામાન્ય તપાસની યાદી છે. જેમ કે ટ્રાયલ બેલેન્સની ઉધાર અને જમા સરખી હોય, ખાતાની લીટીઓનો સરવાળો ખાતાના કુલ જેટલો હોય, ઉત્પાદન વત્તા શરૂઆતનો સ્ટોક બાદ અંતિમ સ્ટોક વેચાણ જેટલું હોય, અને વહેંચણીની ટકાવારીનો સરવાળો 100% હોય.

કંપનીનો ભાગ: companies/kothi_steel/rules/

Kothi Steelના હાલના 114 નિયમ અહીં વગર બદલે છે. Engine આ કંપનીના નિયમ ચલાવે છે અને દરેક પરિણામને સામાન્ય કે કંપનીનું એવું નામ આપે છે. Kothi Steelના પરિણામમાં 86 સામાન્ય તપાસ છે અને 28 કંપનીની તપાસ છે. સ્થિતિ પહેલાં જેવી જ છે.

## 5. ઉમેરેલો ભાગ: કંપનીનું profile અને મેપિંગ

ફોલ્ડર: companies/<કંપની>/

- company_profile.json: કંપનીનું નામ, સમયગાળો, વર્ષ, ઉદ્યોગ, પડતરની રીત, અને મેપિંગ, ડેટા, જ્ઞાન અને નિયમ ક્યાં છે તે.
- mapping.json: ફાઇલનાં નામ, પત્રકનાં નામ, ખાનાં, લીટીઓ, કૉલમ, ખર્ચ કેન્દ્ર, પ્લાન્ટ, ઉત્પાદન, અને વહેંચણીની યોજના.
- knowledge_base/: આ કંપની વિશેની હકીકતો.
- rules/: આ કંપનીના નિયમ.
- data/company_source/: આ કંપનીની ફાઇલો, જે ફક્ત વંચાય છે.

આ ભાગ એક કંપનીના ઇનપુટને સામાન્ય agent સાથે જોડે છે.

## શું સામાન્ય છે, શું ઉદ્યોગનું છે, શું કંપનીનું છે

| ભાગ | સામાન્ય | ઉદ્યોગ | કંપની |
|---|---|---|---|
| Specialist costing agent અને પડતરની રીત | હા | ના | ના |
| Knowledge base | હા | ના | ના |
| Industry knowledge base | ના | હા, દરેક ઉદ્યોગનું અલગ ફોલ્ડર | ના |
| Rule engineનાં સાધનો અને સામાન્ય તપાસ | હા | ના | ના |
| કંપનીના નિયમ | ના | ના | હા |
| કંપનીનું profile, મેપિંગ, કંપનીનું જ્ઞાન, કંપનીનો ડેટા | ના | ના | હા |

## બીજી કંપની કેવી રીતે ઉમેરવી

1. companies/_template/ની નકલ કરીને companies/<કંપનીનું નામ>/ બનાવો.
2. company_profile.jsonમાં નામ, સમયગાળો, વર્ષ અને ઉદ્યોગ ભરો.
3. કંપનીની ફાઇલો companies/<કંપનીનું નામ>/data/company_source/માં મૂકો.
4. તે કંપનીની ફાઇલ, પત્રક, ખાનાં, પ્લાન્ટ, ઉત્પાદન અને વહેંચણીની યોજના પ્રમાણે mapping.json લખો. ઉદાહરણ માટે companies/kothi_steel/mapping.json જુઓ.
5. કંપનીની હકીકતો companies/<કંપનીનું નામ>/knowledge_base/facts.jsonlમાં મૂકો.
6. કંપનીના નિયમ companies/<કંપનીનું નામ>/rules/company_rules.pyમાં મૂકો, જેમાં run_rules(ctx) નામનું કાર્ય હોય.
7. ઉદ્યોગ નવો હોય તો industry_knowledge_base/<ઉદ્યોગ>/ ઉમેરો.
8. ચલાવો: python3 run.py --company <કંપનીનું નામ>
9. CMA મુસદ્દાનાં પરિણામ તપાસે.

## નવી રચનામાં Kothi Steel ફરી ચલાવ્યું

- પડતરનો નફો: ₹2,03,98,617.36
- મેળ પછી નાણાકીય નફો: ₹2,83,61,126
- નિયમ: 89 PASS, 8 FAIL, 9 REVIEW, 8 INFO
- Controlની વહેંચણીમાં તફાવત: 0
- ઉત્પાદનની પડતર: 184 આંકડા સરખાવ્યા, 0માં તફાવત

પરિણામની CSV ફાઇલો અને મુસદ્દા રિપોર્ટ પહેલાંની Kothi Steel સિસ્ટમ જેવા જ છે. 08_costing_result.jsonમાં આંકડા એ જ છે, અને ઉદ્યોગ, પડતરની રીત, વપરાયેલા knowledge base અને નિયમ કોના છે તેની નવી વિગત ઉમેરાઈ છે. તેમાં કાચા માલના જૂથ પ્રમાણે ઉત્પાદન પણ છે, જેમાં awakhal_production અને ctd_production છે.

## મર્યાદા

- પડતરની રીત Kothi Steel જેવી Control પત્રક (Proforma F)ની રચના માટે છે. બીજી રચના માટે નવી રીતની ફાઇલ જોઈએ.
- સામાન્ય knowledge base નાનો છે. તેમાં ફક્ત પહેલેથી સામાન્ય જ્ઞાન તરીકે નોંધેલી 4 હકીકતો છે. નવું પડતર જ્ઞાન ઉમેર્યું નથી.
- Kothi Steelના કંપનીના નિયમોમાં હજી Kothi Steelની ફાઇલનાં નામ, ખાનાં અને આંકડા છે. તે કંપનીના નિયમ છે, તેથી તે બરાબર છે.
- ખૂટતા ઇનપુટ હજી ખૂટે છે: કાચા માલની ખરીદીનું રજિસ્ટર કે FIFO કાર્યપત્રક, ઘસારાનું પત્રક, અને મમસાનું બિલેટ વેચાણ ખાતું. કંઈ ભર્યું નથી, અને 8 નિષ્ફળ તથા 9 તપાસ માગતા નિયમો પર CMAનો કોઈ નિર્ણય ઉમેર્યો નથી.
- પહેલાંની Kothi Steel સિસ્ટમ legacy_kothi/માં વગર બદલે રાખી છે. data/company_source/ની મૂળ ફાઇલો બદલી નથી.
