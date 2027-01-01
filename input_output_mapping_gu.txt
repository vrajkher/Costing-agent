# Kothi Steel Limited, Godhra — ઇનપુટ અને પરિણામની જોડણી

વર્ષ 2017-18 (1 એપ્રિલ 2017થી 31 માર્ચ 2018). CMAની તપાસ માટે મુસદ્દો. આ દસ્તાવેજમાં કંપનીનો ગોપનીય ડેટા છે.

પડતર ફક્ત પહેલેથી આપેલા કંપનીના ડેટા પરથી ગણી છે. ખૂટતો કોઈ આંકડો ભર્યો નથી અને CMAનો કોઈ નિર્ણય ઉમેર્યો નથી. 8 FAIL અને 9 REVIEW બાબતો આપેલા ડેટા મુજબ જેમ નોંધાઈ છે તેમ જ રાખી છે.

આ જોડણી `agent/costing_agent.py`, `rule_engine/rule_engine.py`, મૂળ પત્રકો અને હાલની પરિણામ ફાઇલો પરથી બનાવી છે. `Control!C17` એટલે Control પત્રકનું C17 ખાનું. ખાલી ખાનું **ખાલી** તરીકે બતાવ્યું છે; નોંધાયેલ શૂન્ય **0** તરીકે બતાવ્યું છે. પ્રોગ્રામ ખાલી અથવા સંખ્યા ન હોય તેવી રકમને 0 ગણે છે.

## વિષયસૂચિ

1. આપેલી ઇનપુટ ફાઇલો
2. ડેટા કેવી રીતે ભરવો અને પરિણામ કેવી રીતે મેળવવું
3. 01_costing_workings.xlsxમાંથી ગણતરીના ઇનપુટ
4. ફાઇલ 04થી 11ના તપાસ માટેના ઇનપુટ
5. તપાસ માટેના સંદર્ભ ઇનપુટ
6. પરિણામની ફાઇલો અને હાલનાં પરિણામ
7. ખુલ્લી FAIL અને REVIEW બાબતો
8. જે ઇનપુટ આપ્યા નથી

## 1. આપેલી ઇનપુટ ફાઇલો

બધી ઇનપુટ ફાઇલો `data/company_source/`માં છે. પડતરની મુખ્ય ગણતરી ફાઇલ 01 વાંચે છે. ફાઇલ 02થી 11 તે ગણતરી તપાસવા વપરાય છે. તેથી ફક્ત ટ્રાયલ બેલેન્સ કે વેચાણ ખાતું બદલવાથી ગણેલો પડતરનો નફો બદલાતો નથી.

| ફાઇલ | હાજર પત્રકો | વપરાયેલી વિગતો | પરિણામ |
|---|---|---|---|
| `01_costing_workings.xlsx` | `Qty.`, `Control`, `Costing`, `Reco`, `Proforma-A`, `B&C Ingots`, `Castings`, `C.I.Mould`, `B&C CTD Bars`, `Billets-G`, `Billets-A`, `Billets-M`, `TMT Bars-M`, `Proforma-D`, `Proforma-E`, `List` | Qty.: કાચા માલ અને ઉત્પાદનનો જથ્થો, કાચા માલનું વજન, રનર અને રાઇઝરની રકમ. Control: ખર્ચ, વેચાણ, ઘસારો અને વહેંચણીના આધાર. Costing: શરૂઆતના સ્ટોકની રકમ અને અંતિમ સ્ટોકનાં સૂત્રો. Reco, Proforma-E અને Billets-G: સંદર્ભ તપાસ. દરેક પત્રકમાં વર્ષનું લેબલ જોવાય છે. | `03_cost_centre_allocation_rebuilt.csv`, `04_product_costing_rebuilt.csv`, `05_comparison_with_company_costing.csv`, `06_reconciliation.csv`, `07_rule_results.csv` |
| `02_cost_audit_annexure.xlsx` | `A4`, `B1`, `B2 Ingots`, `B2 Casting`, `B2 CTD Bar`, `B2 C I Mould`, `B2 Billets`, `B2 TMT`, `Part-C NA`, `C1`, `Part C (2)`, `Part C (2A,B,C)`, `D1`, `D2`, `D3`, `D4`, `D5`, `D6` | B1: ઉત્પાદન અને પ્લાન્ટના આંકડા. D1: નફો. D2: નાણાકીય નફો અને સ્ટોકનો તફાવત. | `07_rule_results.csv` |
| `03_cost_accounting_policy_converted.xlsx` | `A1`, `A2`, `A3` | A3: FIFO દ્વારા કાચા માલની નીતિનું લખાણ. અન્ય નીતિનું લખાણ સંદર્ભ તરીકે ટાંક્યું છે. | `07_rule_results.csv` |
| `03_cost_accounting_policy.xls` | નીતિનું મૂળ પત્રક | સાચવેલી મૂળ ફાઇલ. પ્રોગ્રામ તેની બનાવેલી .xlsx નકલ વાંચે છે. | સીધું કોઈ પરિણામ નથી |
| `04_input_trial_balance.xlsx` | `Trial Balance` | A: ખાતાનું નામ; B: શરૂઆતની બાકી; C: ઉધાર; D: જમા; E: અંતિમ બાકી. | `02_trial_balance_vs_control.csv`, `07_rule_results.csv` |
| `05_input_sales_excise_vat_rm_summary.xlsx` | `Print` | C: ઉત્પાદન અને નોંધ; F: જથ્થો; G: ચોખ્ખું વેચાણ; H: એક્સાઇઝ અને કાચા માલનો વપરાશ. | `07_rule_results.csv` |
| `06_input_godhra_billet_and_casting_sales.xlsx` | `Billet Godhra`, `Sales of Casting` | A–E અને H–K કૉલમમાં વેચાણના વ્યવહાર; ભાગ 4.2 જુઓ. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `07_input_godhra_billet_sales.xlsx` | `Billet Godhra` | A–E અને H–K કૉલમમાં વેચાણના વ્યવહાર; ભાગ 4.2 જુઓ. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `08_input_awakhal_billet_sales.xlsx` | `Sales Of Billet` | A–E અને H–K કૉલમમાં વેચાણના વ્યવહાર; ભાગ 4.2 જુઓ. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `09_input_billet_sales_plant_not_named.xlsx` | `Sales Of Billet` | A–E અને H–K કૉલમમાં વેચાણના વ્યવહાર; ભાગ 4.2 જુઓ. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `10_input_combined_billet_sales.xlsx` | `Sales Of Billet` | A–E અને H–K કૉલમમાં વેચાણના વ્યવહાર; ભાગ 4.2 જુઓ. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `11_input_tmt_sales.xlsx` | `Sales of TMT` | A–E અને H–K કૉલમમાં વેચાણના વ્યવહાર; ભાગ 4.2 જુઓ. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |

`data/company_source/SHA256SUMS`માં મૂળ ફાઇલોની ચકાસણીની કિંમતો છે. એજન્ટ પોતે આવી કિંમતો ગણીને `08_costing_result.json`માં લખે છે; તે SHA256SUMS સાથે સરખાવતો નથી. સિસ્ટમ સાથે જ્ઞાન સંગ્રહ અને નિયમોનાં દસ્તાવેજો છે, પણ એજન્ટ Excel પત્રકો અને `rule_engine/rule_engine.py`માં લખેલી તપાસ પરથી ગણતરી કરે છે.

## 2. ડેટા કેવી રીતે ભરવો અને પરિણામ કેવી રીતે મેળવવું

1. `data/company_source/`ની મૂળ ફાઇલો બદલશો નહીં. બીજો કે વધારાનો ડેટા વાપરવા બધી 11 .xlsx ફાઇલો એ જ નામ સાથે અલગ ફોલ્ડરમાં નકલ કરો.
2. ભાગ 3–5માં લખેલાં ખાનાં ભરો. પત્રકનાં નામ, કૉલમ અને લીટી નંબર એ જ રાખો; મોટા ભાગનાં ખાનાં અને વહેંચણીની રીત પ્રોગ્રામમાં નક્કી છે.
3. જથ્થો મેટ્રિક ટન (MT)માં અને રકમ રૂપિયામાં લખો. ટકાવારીમાં 6% માટે 6 લખો, 0.06 નહીં. દરેક પત્રક માટે બતાવેલું ધન કે ઋણ ચિહ્ન રાખો.
4. Excelનાં સૂત્રો કે તેની સાથે જોડાયેલા આંકડા બદલાય તો પત્રક Excel કે LibreOfficeમાં ખોલીને ફરી ગણતરી કરો અને સાચવો. પ્રોગ્રામ સૂત્ર સાથે સાચવેલી કિંમત વાંચે છે; તે પોતે Excelનાં સૂત્રોની ફરી ગણતરી કરતો નથી.
5. `/workspace/kothi-steel-costing-system/`માંથી નીચેનો એક આદેશ ચલાવો.

આપેલા ડેટા સાથે ચલાવવા:

```bash
python3 agent/costing_agent.py
```

ડેટાની અલગ નકલ સાથે ચલાવવા અને અલગ ફોલ્ડરમાં પરિણામ લખવા:

```bash
python3 agent/costing_agent.py --data /path/to/copied_data --out /path/to/new_outputs
```

કેટલાક સરખામણીના આંકડા અને ગોઠવણો પ્રોગ્રામમાં નક્કી લખેલા છે, જેમ કે કુલ ઉત્પાદન 105,725 MT, સ્થાપિત ક્ષમતા અને ગોધરા બિલેટની 61.64 MTની ગોઠવણ. Excel પત્રક બદલવાથી પ્રોગ્રામના આ આંકડા બદલાતા નથી.

## 3. 01_costing_workings.xlsxમાંથી ગણતરીના ઇનપુટ

આ ભાગનું દરેક પત્રક `data/company_source/01_costing_workings.xlsx`માં છે.

### 3.1 કાચા માલનો જથ્થો — Qty.

એકમ: MT. શરૂઆતનો સ્ટોક અને ખરીદી ધન સંખ્યામાં લખો. આપેલા પત્રકની જેમ કાચા માલનું વેચાણ અને અંતિમ સ્ટોક ઋણ સંખ્યામાં લખો.

| પ્લાન્ટ | શરૂઆતનો સ્ટોક, લીટી 11 | ખરીદી, લીટી 13 | વેચાણ, લીટી 14 (ઋણ) | અંતિમ સ્ટોક, લીટી 16 (ઋણ) | પરિણામ |
|---|---|---|---|---|---|
| ગોધરા | `C11`: 9,498.02 | `C13`: 72,679.57 | `C14`: -1,548.6 | `C16`: -6,121.45 | `08_costing_result.json`: `quantities.rm_consumed`, `rm_consumed_by_product`, `burning_loss`; `07_rule_results.csv` |
| CTD Bars | `G11`: 0 | `G13`: 0 | `G14`: ખાલી (વાંચાતું નથી) | `G16`: 0 (વાંચાતું નથી) | `08_costing_result.json`: CTD વપરાશ = G11 + G13; `07_rule_results.csv` |
| અવાખલ | `H11`: 970.295 | `H13`: 12,144.01 | `H14`: -134.805 | `H16`: -944.02 | `08_costing_result.json`: `quantities.rm_consumed`, `rm_consumed_by_product`, `burning_loss`; `07_rule_results.csv` |
| મમસા | `I11`: 840.81 | `I13`: 24,483.64 | `I14`: -20.79 | `I16`: -1,017.505 | `08_costing_result.json`: `quantities.rm_consumed`, `rm_consumed_by_product`, `burning_loss`; `07_rule_results.csv` |
| કંપનીનું કુલ | `K11`: 11,309.125 | `K13`: 1,09,307.22 | `K14`: -1,704.195 | `K16`: -8,082.975 | `07_rule_results.csv`: R-QTY-01, R-QTY-02, R-QTY-03; `08_costing_result.json`: `quantities.rm_consumed.company` |

વપરાયેલો કાચો માલ = શરૂઆત + ખરીદી − વેચાણ − અંતિમ સ્ટોક. ગોધરા અને મમસાનો વપરાશ ઉત્પાદનના જથ્થા પ્રમાણે ઉત્પાદનોમાં વહેંચાય છે. બર્નિંગ લૉસ = વપરાયેલો કાચો માલ − ઉત્પાદન. ગણેલો કાચા માલનો જથ્થો 08માં સચવાય છે; તે 05માં ખાને ખાનું સરખાવાતો નથી.

### 3.2 ઉત્પાદન, તૈયાર માલનો સ્ટોક અને કાચા માલનું વજન — Qty.

| ઉત્પાદન | ઉત્પાદન MT, લીટી 34 | શરૂઆતનો સ્ટોક MT, લીટી 36 | અંતિમ સ્ટોક MT, લીટી 38 (ઋણ) | કાચા માલના ખર્ચનું વજન, લીટી 65 | પરિણામ |
|---|---|---|---|---|---|
| M.S. Ingots (Godhra) | `D34`: 0 | `D36`: 0 | `D38`: 0 | `D65`: 1 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| Casting (Godhra) | `E34`: 173.48 | `E36`: 0 | `E38`: 0 | `E65`: 1.085 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| C.I. Mould (Godhra) | `F34`: 0 | `F36`: 0.6 | `F38`: -0.6 | `F65`: 1.2 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| Billets (Godhra) | `H34`: 71,368.702 | `H36`: 174.51 | `H38`: -325.887 | `H65`: 0.867 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| CTD Bars (Godhra) | `G34`: 0 | `G36`: 10.28 | `G38`: -10.28 | `G65`: 0.75 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; આ ઉત્પાદનના કાચા માલના ખર્ચમાં વજનથી ફેર પડતો નથી |
| Billets (Awakhal) | `I34`: 11,666.813 | `I36`: 37.39 | `I38`: -126.633 | `I65`: 1 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; આ ઉત્પાદનના કાચા માલના ખર્ચમાં વજનથી ફેર પડતો નથી |
| Billets (Mamsa) | `J34`: 2,673.775 | `J36`: 67.165 | `J38`: -27.555 | `J65`: 0.979 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| TMT Bars (Mamsa) | `K34`: 19,842.23 | `K36`: 177.755 | `K38`: -1,402.045 | `K65`: 1.16 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |

વેચાયેલો જથ્થો = ઉત્પાદન + શરૂઆતનો સ્ટોક − અંતિમ સ્ટોક. અંતિમ સ્ટોક H38માં `-264.247-61.64` છે; 61.64 MTનું કારણ આપ્યું નથી.

ગોધરા અને મમસાનો કાચા માલનો ખર્ચ ઉત્પાદન × વજન પ્રમાણે વહેંચાય છે. વજનનું લેબલ: `Qty.!B65` = RM Cost Weightage based on quality of RM Input. But this is actually dependent/based on sales realisation rate → `07_rule_results.csv`: R-ALC-08.

### 3.3 વહેંચણીના આધાર — Control

| ખર્ચ કેન્દ્ર | સ્ટાફ, લીટી 9 | કામદાર, લીટી 10 | સ્ટોર્સ વપરાશ %, લીટી 11 | પરિણામ |
|---|---|---|---|---|
| G — ગોધરા રોલિંગ મિલ (CTD Bars) | `G9`: 0 | `G10`: 0 | `G11`: 0 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Rolling Mill (CTD Bars); `04_product_costing_rebuilt.csv` |
| H — ગોધરા પ્લાન્ટ | `H9`: 15 | `H10`: 18 | `H11`: 74.8775 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Plant (Ingots, CI Mould, Casting, Billets); `04_product_costing_rebuilt.csv` |
| I — શ્રીજલ પ્લાન્ટ, અવાખલ | `I9`: 2 | `I10`: 6 | `I11`: 6 | `03_cost_centre_allocation_rebuilt.csv`: Shreejal Plant, Awakhal (Billets); `04_product_costing_rebuilt.csv` |
| J — નર્મદા પ્લાન્ટ, મમસા | `J9`: 2 | `J10`: 7 | `J11`: 4 | `03_cost_centre_allocation_rebuilt.csv`: Narmada Plant, Mamsa (Billets & TMT); `04_product_costing_rebuilt.csv` |
| K — ગોધરા પાવર | `K9`: 5 | `K10`: 2 | `K11`: 4.5 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Power; `04_product_costing_rebuilt.csv` |
| L — ગોધરા કારખાનાનો ઉપરી ખર્ચ | `L9`: 10 | `L10`: 3 | `L11`: 11 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Factory Overheads; `04_product_costing_rebuilt.csv` |
| M — સામાન્ય વહીવટી ઉપરી ખર્ચ | `M9`: 15 | `M10`: 0 | `M11`: 0 | `03_cost_centre_allocation_rebuilt.csv`: Common Admin Overheads; `04_product_costing_rebuilt.csv` |
| N — સામાન્ય વેચાણ અને વિતરણનો ઉપરી ખર્ચ | `N9`: 2 | `N10`: 0 | `N11`: 0 | `03_cost_centre_allocation_rebuilt.csv`: Common Selling & Distribution Overheads; `04_product_costing_rebuilt.csv` |
| O — સામાન્ય નાણાકીય ઉપરી ખર્ચ | `O9`: ખાલી | `O10`: ખાલી | `O11`: ખાલી | `03_cost_centre_allocation_rebuilt.csv`: Common Financial Overheads; `04_product_costing_rebuilt.csv` |

કુલ: સ્ટાફ 51, કામદાર 36, સ્ટોર્સ 100.3775%. Controlની લીટી 17 અને 19 સ્ટાફની સંખ્યા વાપરે છે. લીટી 20 અને 21 સ્ટાફ + કામદાર વાપરે છે; તેમાં મમસાનો ભાગ મમસાના પગારના ભાગ પ્રમાણે છે. સ્ટોર્સ (લીટી 25) સ્ટોર્સની ટકાવારીના ખરેખર કુલથી વહેંચાય છે.

| Controlમાં સ્થાન | શું ભરવું | હાલની કિંમત | પરિણામ ફાઇલ અને અસર |
|---|---|---|---|
| `F120` | ખરીદેલા અને પોતે બનાવેલા કુલ પાવર યુનિટ | 7,16,17,200 | પ્રોગ્રામ વાંચે છે, પણ કોઈ ગણતરીમાં વાપરતો નથી અને કોઈ પરિણામમાં લખતો નથી. |
| `G121, L121, M121` | ગોધરા રોલિંગ મિલ, કારખાનાનો ઉપરી ખર્ચ અને વહીવટમાં પાવર વહેંચણી % | `G121` = 0; `L121` = 2.05; `M121` = 0.5351 | `04_product_costing_rebuilt.csv`: `power`, `factory_oh`, `admin`; `07_rule_results.csv`: R-ALC-04, R-ALC-05 |
| `H121` | ગોધરા પ્લાન્ટનો પાવર %, ગણતરીથી | 97.4149 | પ્રોગ્રામ 100 − G121 − L121 − M121 ગણે છે; તે H121માંથી આ કિંમત લેતો નથી. |

### 3.4 ખર્ચ, ઘસારો, વેચાણ અને અન્ય આવક — Control

કૉલમ Cમાં નફા-નુકસાન ખાતાની કુલ રકમ, કૉલમ Dમાં પડતરમાં ન લેવાનો ભાગ અને કૉલમ Eમાં સીધી રીતે ગણવાની રકમ ભરો. ખર્ચ ધન છે; વેચાણ અને અન્ય આવક ઋણ છે. લીટી 13ના કાચા માલ સિવાય પ્રોગ્રામ F = C − D − E ગણે છે. નીચે બતાવેલાં વહેંચણીનાં સ્થાન પ્રોગ્રામમાં નક્કી છે. નીચેની દરેક લીટી `03_cost_centre_allocation_rebuilt.csv`માં લખાય છે.

| લીટી | વિગત | C — નફા-નુકસાન ₹ | D — પડતરમાં નહીં ₹ | E — સીધી ગણતરી ₹ | વહેંચણી | આગળનાં પરિણામ (ફાઇલ નંબર) |
|---|---|---|---|---|---|---|
| 13 | Raw Materials - Total | 2,41,37,10,135 | ખાલી (અહીં ઇનપુટ નથી) | 1,60,15,23,643.5 (અહીં ઇનપુટ નથી) | ગોધરા E13 = C13 − I13 − J13; `I13` = 27,97,88,989; `J13` = 53,23,97,502.5 | 04 `rm_cost`; 07 R-TB-13, R-POL-04, R-POL-05 |
| 15 | Share Trading | 0 | 0 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 03 વહેંચણી; ઉત્પાદનમાં અલગ સીધું ખાનું નથી |
| 17 | Salaries & Wages | 83,65,966 | ખાલી | ખાલી | સ્ટાફની સંખ્યા; બાકીનું Hમાં | 04 `salaries`; K → પાવર G/H/L/Mમાં; 04; L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-17 |
| 18 | Director Salary | 3,60,000 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-18 |
| 19 | PF and Leave Encashments | 11,58,971 | ખાલી | ખાલી | સ્ટાફની સંખ્યા; બાકીનું Hમાં | 04 `salaries`; K → પાવર G/H/L/Mમાં; 04; L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-19 |
| 20 | Staff and Labour Welfare | 17,002 | ખાલી | ખાલી | સ્ટાફ + કામદાર; J પગારના પ્રમાણે; બાકીનું Hમાં | 04 `salaries`; K → પાવર G/H/L/Mમાં; 04; L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-20 |
| 21 | Bonus | 5,53,350 | ખાલી | ખાલી | સ્ટાફ + કામદાર; J પગારના પ્રમાણે; બાકીનું Hમાં | 04 `salaries`; K → પાવર G/H/L/Mમાં; 04; L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-21 |
| 22 | Gratuity | 60,688 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-22 |
| 25 | Stores & Spares | 12,63,59,641 | ખાલી | ખાલી | સ્ટોર્સ વપરાશ % | 04 `stores`; K → પાવર G/H/L/Mમાં; 04; L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 04 `admin`; 04 `selling`; 07 R-TB-25 |
| 26 | Power | 54,21,51,921 | ખાલી | ખાલી | `I26` = 4,75,29,764; `J26` = 13,38,12,165; બાકીનું Kમાં | 04 `power`; K → પાવર G/H/L/Mમાં; 04; 02; 07 R-TB-26 |
| 27 | Fuel - Furnace Oil / Diesel (Truck) | 30,50,005 | ખાલી | ખાલી | 50% L, 50% N | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 04 `selling`; 02; 07 R-TB-27 |
| 28 | Labour Charges # (Godhra Plant) | 6,13,920 | ખાલી | ખાલી | H | 04 `salaries` (ગોધરા), `direct_expenses` (CTD); 02; 07 R-TB-28 |
| 29 | Donations & Gifts | 1,06,800 | 1,06,800 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `expenses_not_in_cost`; 02; 07 R-TB-29 |
| 30 | Rates & Taxes | 8,84,364 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-30 |
| 31 | Legal & Professional Charges | 8,27,921 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-31 |
| 32 | Hire charges of lifting crane | 0 | ખાલી | ખાલી | L | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh` |
| 33 | Repairs & Maintenance - Plant | 8,20,665 | ખાલી | ખાલી | H | 04 `repairs`; 02; 07 R-TB-33 |
| 34 | Repairs & Maintenance - Others | 0 | ખાલી | ખાલી | M | 04 `admin` |
| 35 | Copensation Cess | 4,24,632 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-35 |
| 36 | Water Exps. | 3,28,370 | ખાલી | ખાલી | L | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 02; 07 R-TB-36 |
| 37 | Rent of portacryo tank - Godhra | 2,96,815 | ખાલી | ખાલી | L | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 02; 07 R-TB-37 |
| 38 | Travelling Exps. | 0 | ખાલી | ખાલી | M | 04 `admin` |
| 39 | Audiror's Remuneration | 29,500 | ખાલી | ખાલી | M | 04 `admin` |
| 40 | Telephone, Postage, Communication | 1,53,638 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-40 |
| 41 | Insurance Charges | 7,61,347 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-41 |
| 42 | Freight & Octroi on Sales | 71,91,354 | ખાલી | ખાલી | N | 04 `selling`; 02; 07 R-TB-42 |
| 43 | Loss on Sale of Vehicles & Fixed Asstes | 8,54,105 | 8,54,105 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `expenses_not_in_cost` |
| 44 | Bank Charges & Commission | 30,77,195 | ખાલી | ખાલી | O | 04 `finance`; 02; 07 R-TB-44 |
| 45 | Misc. Exps. | 0 | ખાલી | ખાલી | M | 04 `admin` |
| 46 | Insurance Charges - Marine | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 03 વહેંચણી; ઉત્પાદનમાં અલગ સીધું ખાનું નથી |
| 47 | Discount & Commission | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 03 વહેંચણી; ઉત્પાદનમાં અલગ સીધું ખાનું નથી |
| 48 | Freight - Misc. | 0 | ખાલી | ખાલી | N | 04 `selling` |
| 49 | Professional Tax | 2,500 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-49, R-TB-49b |
| 50 | Penalty | 19,900 | ખાલી | ખાલી | M | 04 `admin`; 06: D → `expenses_not_in_cost`; 02; 07 R-TB-50, R-TB-50b |
| 51 | Swachh Bharat Cess 0.5% & KKC | 1,84,628 | ખાલી | ખાલી | M | 04 `admin`; 02; 07 R-TB-51 |
| 52 | Rent - Land | 5,000 | ખાલી | ખાલી | L | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh` |
| 53 | Sales Tax - Purchase | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 03 વહેંચણી; ઉત્પાદનમાં અલગ સીધું ખાનું નથી |
| 54 | Vat Exps. | 0 | ખાલી | ખાલી | N | 04 `selling` |
| 55 | Advt. Exps. | 15,000 | ખાલી | ખાલી | N | 04 `selling`; 02; 07 R-TB-55 |
| 56 | Income Tax exps. | 22,860 | 22,860 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `expenses_not_in_cost`; 02; 07 R-TB-56 |
| 57 | Interest on Excise duty & Income tax | 0 | ખાલી | ખાલી | O | 04 `finance`; 06: D → `expenses_not_in_cost` |
| 58 | Security Expenses | 27,26,321 | ખાલી | ખાલી | `I58` = 3,42,000; `J58` = 1,71,000; બાકીનું Lમાં | 04 `factory_oh` (અવાખલ, મમસા); L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 02; 07 R-TB-58 |
| 59 | Interest | 3,15,34,935 | ખાલી | ખાલી | O | 04 `finance`; 02; 07 R-TB-59 |
| 60 | Rent - Shreejal Plant - Awakhal | 60,15,000 | ખાલી | ખાલી | I | 04 `direct_expenses`; 02; 07 R-TB-60 |
| 61 | Rent - Narmada Plant - Mamsa | 4,49,34,000 | ખાલી | ખાલી | J | 04 `direct_expenses`; 02; 07 R-TB-61 |
| 62 | Vehicle Exps. | 0 | ખાલી | ખાલી | M | 04 `admin` |
| 63 | Bed Debt  /  Balance W/Off | 0 | 0 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 03 વહેંચણી; ઉત્પાદનમાં અલગ સીધું ખાનું નથી |
| 64 | Preliminary Expenses Written Off | 0 | 0 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 03 વહેંચણી; ઉત્પાદનમાં અલગ સીધું ખાનું નથી |
| 65 | Shortage Of Finished Goods | 1,89,015 | ખાલી | ખાલી | N | 04 `selling`; 02; 07 R-TB-65 |
| 66 | Service Tax on Freight Outward | 0 | ખાલી | ખાલી | N | 04 `selling` |
| 69 | Excise on Ingots | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales` |
| 70 | Excise on Castings | 1,43,235 | ખાલી | 1,43,235 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales`; 07 R-TB-96 |
| 71 | Excise on CI Moulds | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales` |
| 72 | Excise on CTD Bars | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales` |
| 73 | Excise Expenses | 0 | ખાલી | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 03 વહેંચણી; ઉત્પાદનમાં અલગ સીધું ખાનું નથી |
| 74 | Excise on Billets | 6,89,45,351 | ખાલી | 5,63,57,675 | `I74` = 89,23,521; `J74` = 36,64,155 | 04 `net_sales`; 07 R-TB-99 |
| 75 | Excise on TMT Bars (Mamsa Plant) | 2,08,41,348 | ખાલી | ખાલી | J | 04 `net_sales`; 07 R-TB-100 |
| 76 | Excise on RM Sales | 0 | ખાલી | 0 | `I76` = 0 | 04 `rm_cost` |
| 80 | ઘસારો Building Shed | 22,55,328 | ખાલી | ખાલી | L | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 07 R-TB-79 |
| 81 | ઘસારો Plant & Machinery | 2,04,48,995 | ખાલી | ખાલી | H | 04 `depreciation`; 07 R-TB-79 |
| 82 | ઘસારો Furniture | 142 | ખાલી | ખાલી | M | 04 `admin`; 07 R-TB-79 |
| 83 | ઘસારો Electrical Installations | 64,45,840 | ખાલી | ખાલી | K | K → પાવર G/H/L/Mમાં; 04; 07 R-TB-79 |
| 84 | ઘસારો Office Equipments | 3,48,209 | ખાલી | ખાલી | M | 04 `admin`; 07 R-TB-79 |
| 85 | ઘસારો Vehicles | 26,44,593 | ખાલી | ખાલી | M | 04 `admin`; 07 R-TB-79 |
| 86 | ઘસારો Tractor, Crane | 9,18,504 | ખાલી | ખાલી | N | 04 `selling`; 07 R-TB-79 |
| 87 | ઘસારો Weighing Scales | 70,362 | ખાલી | ખાલી | N | 04 `selling`; 07 R-TB-79 |
| 88 | ઘસારો Security Equipments | 967 | ખાલી | ખાલી | L | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 07 R-TB-79 |
| 89 | ઘસારો Laboratory Equipments | 71,537 | ખાલી | ખાલી | L | L → કારખાનાનો ઉપરી ખર્ચ; 04 `factory_oh`; 07 R-TB-79 |
| 90 | ઘસારો Computer | 31,527 | ખાલી | ખાલી | M | 04 `admin`; 07 R-TB-79 |
| 91 | ઘસારો Rolling Mill | 4,01,869 | 4,01,869 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `expenses_not_in_cost`; 07 R-TB-79 |
| 95 | Ingots | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales` |
| 96 | Castings | -63,00,186 | ખાલી | -63,00,186 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales`; 02; 07 R-TB-96 |
| 97 | C.I.Mould | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales` |
| 98 | CTD Bars | 0 | ખાલી | 0 | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 04 `net_sales` |
| 99 | Billets | -2,61,73,44,197 | ખાલી | -2,18,23,77,783 | `I99` = -35,25,13,452; `J99` = -8,24,52,962; બાકીનું Hમાં | 04 `net_sales`; 02; 07 R-TB-99 |
| 100 | TMT Bars | -62,81,37,205 | ખાલી | ખાલી | J = C100 | 04 `net_sales`; 02; 07 R-TB-100 |
| 101 | Others Scrap sales (P&M) | -19,94,075 | -19,94,075 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `incomes_not_in_cost`; 07 R-TB-102 |
| 102 | Raw Materials | -3,25,06,835 | ખાલી | -2,89,31,083.15 | `I102` = -35,75,751.85; `J102` = 0; બાકીનું Hમાં (હાલનું I102 એ C102ના 11% છે) | 04 `rm_cost`; 07 R-TB-102 |
| 106 | Interest Receipt | -5,78,314 | ખાલી | ખાલી | O | 04 `finance`; 02; 07 R-TB-106 |
| 107 | VAT Refund | 0 | 0 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `incomes_not_in_cost` |
| 108 | Amt written off | -2,90,508 | -2,90,508 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `incomes_not_in_cost` |
| 109 | Profit on Sale of Vehicles/Assets | 0 | 0 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `incomes_not_in_cost` |
| 110 | Interest Others | 0 | ખાલી | ખાલી | O | 04 `finance` |
| 111 | Misc. Income | 0 | 0 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `incomes_not_in_cost` |
| 112 | Stock Increase / Decrease (-/+) | -6,25,85,077 | -6,25,85,077 | ખાલી | કોઈ ખર્ચ કેન્દ્રમાં વહેંચણી નથી | 06: D → `stock_increase_finance` |

ઉત્પાદનની પડતરમાં દરેક ખર્ચ કેન્દ્રની દરેક રકમ સીધી અલગ ખર્ચ તરીકે લેવાતી નથી. ગોધરાનાં કેન્દ્રો વચ્ચે કારખાનાનો ઉપરી ખર્ચ વહેંચવા વહેંચેલી બધી લીટીઓનો કુલ પણ વપરાય છે. લીટી 23 (કર્મચારી ખર્ચ) અને 92 (ઘસારો) પ્રોગ્રામે ગણેલા પેટા સરવાળા છે; તેમને અલગ ખર્ચ તરીકે ભરશો નહીં. કંપનીની હાલની Control વહેંચણી સરખામણી માટે વાંચાય છે (R-ALC-01).

કાચા માલના ખર્ચ માટે Controlની ફરી ગણેલી લીટીઓ વપરાય છે: ગોધરા = E13 + E102 + E76; અવાખલ = I13 + I102 + I76; મમસા = J13 + J102 + J76.

### 3.5 ઉત્પાદનનું ચોખ્ખું વેચાણ — Control

| ઉત્પાદન | વેચાણ ₹ | એક્સાઇઝ ₹ | ચોખ્ખું વેચાણ = −(વેચાણ + એક્સાઇઝ) ₹ | પરિણામ |
|---|---|---|---|---|
| M.S. Ingots (Godhra) | `Control!C95`: 0 | `Control!C69`: 0 | 0.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R31` |
| Casting (Godhra) | `Control!C96`: -63,00,186 | `Control!C70`: 1,43,235 | 61,56,951.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R32` |
| C.I. Mould (Godhra) | `Control!C97`: 0 | `Control!C71`: 0 | 0.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R33` |
| Billets (Godhra) | `Control!E99`: -2,18,23,77,783 | `Control!E74`: 5,63,57,675 | 2,12,60,20,108.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R34` |
| CTD Bars (Godhra) | `Control!C98`: 0 | `Control!C72`: 0 | 0.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R38` |
| Billets (Awakhal) | `Control!I99`: -35,25,13,452 | `Control!I74`: 89,23,521 | 34,35,89,931.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R40` |
| Billets (Mamsa) | `Control!J99`: -8,24,52,962 | `Control!J74`: 36,64,155 | 7,87,88,807.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R42` |
| TMT Bars (Mamsa) | `Control!J100`: -62,81,37,205 | `Control!J75`: 2,08,41,348 | 60,72,95,857.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R44` |

ગોધરા બિલેટનું ચોખ્ખું વેચાણ સીધું Control E99 અને E74ની સાચવેલી કિંમત વાંચે છે. બિલેટનું વેચાણ કે એક્સાઇઝ બદલાય તો તે Excel સૂત્રોની પણ ફરી ગણતરી કરીને સાચવો.

### 3.6 તૈયાર માલના સ્ટોકની રકમ — Costing

| ઉત્પાદન | શરૂઆતના સ્ટોકની રકમ ₹ | અંતિમ સ્ટોકનું ખાનું | હાલનું અંતિમ સ્ટોકનું સૂત્ર | વાંચેલી વધારાની રકમ ₹ | પરિણામ |
|---|---|---|---|---|---|
| M.S. Ingots (Godhra) | `Costing!H31`: 0 | `Costing!J31` | 0 | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Casting (Godhra) | `Costing!H32`: 0 | `Costing!J32` | `=(F32+H32)/(E32+G32)*I32` | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| C.I. Mould (Godhra) | `Costing!H33`: 18,903.9535 | `Costing!J33` | `=(F33+H33)/(E33+G33)*I33` | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Billets (Godhra) | `Costing!H34`: 41,69,246.2392 | `Costing!J34` | `=(F34+H34)/(E34+G34)*I34+1890000` | 18,90,000.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| CTD Bars (Godhra) | `Costing!H38`: 3,23,815.7657 | `Costing!J38` | `=(F38+H38)/(E38+G38)*I38` | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Billets (Awakhal) | `Costing!H40`: 8,45,399.192 | `Costing!J40` | `=(F40+H40)/(E40+G40)*I40+850000` | 8,50,000.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Billets (Mamsa) | `Costing!H42`: 17,71,649.0074 | `Costing!J42` | `=(F42+H42)/(E42+G42)*I42+200000` | 2,00,000.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| TMT Bars (Mamsa) | `Costing!H44`: 47,87,494.0766 | `Costing!J44` | `=(F44+H44)/(E44+G44)*I44+(3580*1402.05)` | 50,19,339.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |

દર MT સરેરાશ પડતર = (ઉત્પાદનની પડતર + શરૂઆતના સ્ટોકની રકમ) ÷ (ઉત્પાદન + શરૂઆતના સ્ટોકનો જથ્થો). અંતિમ સ્ટોકની રકમ = સરેરાશ પડતર × અંતિમ જથ્થો + વધારાની રકમ. વેચેલા માલની પડતર = ઉત્પાદનની પડતર + શરૂઆતના સ્ટોકની રકમ − અંતિમ સ્ટોકની રકમ.

પ્રોગ્રામ J કૉલમના સૂત્રના લખાણમાંથી ફક્ત વધારાની ઉમેરાયેલી રકમ વાંચે છે. હાલનું સ્વરૂપ રાખો, જેમ કે `=(F34+H34)/(E34+G34)*I34+1890000`. કુલ વધારાની રકમ ₹79,59,339 છે. તે આપેલી છે તેમ લીધી છે; R-ALC-09 REVIEW જ રહે છે.

ત્યાર પછીની વહેંચણી: વહીવટી ઉપરી ખર્ચ વેચેલા માલની પડતર પ્રમાણે; વેચાણનો ઉપરી ખર્ચ ચોખ્ખા વેચાણ પ્રમાણે; નાણાકીય ઉપરી ખર્ચ વેચેલા માલની પડતર + વહીવટ + વેચાણના ખર્ચ પ્રમાણે. વેચાણની પડતર = વેચેલા માલની પડતર + વહીવટ + વેચાણ + નાણાકીય ખર્ચ. નફો = ચોખ્ખું વેચાણ − વેચાણની પડતર.

### 3.7 મેળ માટેના ઇનપુટ

| સ્થાન | અર્થ | હાલની કિંમત ₹ | પરિણામ |
|---|---|---|---|
| `Qty.!D45` | રનર અને રાઇઝર: D કૉલમમાં શરૂઆતની રકમ | `D45` = 0 | `06_reconciliation.csv` `stock_increase_costing` |
| `Qty.!D51` | રનર અને રાઇઝર: D કૉલમમાં અંતિમ રકમ | `D51` = 0 | `06_reconciliation.csv` `stock_increase_costing` |
| `Qty.!H45` | રનર અને રાઇઝર: H કૉલમમાં શરૂઆતની રકમ | `H45` = 1,21,380 | `06_reconciliation.csv` `stock_increase_costing` |
| `Qty.!H51` | રનર અને રાઇઝર: H કૉલમમાં અંતિમ રકમ | `H51` = 1,21,380 | `06_reconciliation.csv` `stock_increase_costing` |
| `Control!D107, D108, D101, D109, D111` | પડતરમાં ન લીધેલી આવક | `D107` = 0; `D108` = -2,90,508; `D101` = -19,94,075; `D109` = 0; `D111` = 0 | `06_reconciliation.csv` `incomes_not_in_cost` |
| `Control!D29, D43, D56, D57, D91, D50` | પડતરમાં ન લીધેલો ખર્ચ | `D29` = 1,06,800; `D43` = 8,54,105; `D56` = 22,860; `D57` = ખાલી; `D91` = 4,01,869; `D50` = ખાલી | `06_reconciliation.csv` `expenses_not_in_cost` |
| `Control!D112` | નાણાકીય હિસાબ મુજબ સ્ટોકમાં વધારો/ઘટાડો | `D112` = -6,25,85,077 | `06_reconciliation.csv` `stock_increase_finance`, `stock_valuation_difference` |
| `Control!C114` | ચોપડા મુજબ નાણાકીય નફો; પત્રકમાં સાચવેલું પરિણામ | `C114` = 2,83,61,126 | `06_reconciliation.csv` `financial_profit_books`, `difference`; `07_rule_results.csv` R-REC-01, R-REC-03 |

ફરી ગણેલો નાણાકીય નફો = પડતરનો નફો + પડતરમાં ન લીધેલી આવક − પડતરમાં ન લીધેલો ખર્ચ + (નાણાકીય હિસાબમાં સ્ટોકનો વધારો − પડતર હિસાબમાં સ્ટોકનો વધારો).

## 4. ફાઇલ 04થી 11ના તપાસ માટેના ઇનપુટ

### 4.1 ટ્રાયલ બેલેન્સ — 04_input_trial_balance.xlsx, Trial Balance

લીટી 11થી ખાતાં ભરો: A = ખાતાનું નામ, B = શરૂઆતની બાકી, C = ઉધાર, D = જમા, E = અંતિમ બાકી. ઉધાર બાકી ધન છે અને જમા બાકી ઋણ છે. ખાતાનાં નામ આપેલાં છે તેમ જ રાખો. ખાતું નામથી શોધાય છે; નામ ફરી આવે તો પહેલું જ વપરાય છે. કુલ સરવાળાની તપાસ C183 અને D183 વાંચે છે.

| ટ્રાયલ બેલેન્સનું ખાતું | હાલની કિંમત ₹ | કોની સાથે સરખાવાય છે | પરિણામ |
|---|---|---|---|
| `A173`: Salary | `E173`: 14,59,234 | `Control!C17` | `02_trial_balance_vs_control.csv`: Control row 17; `07_rule_results.csv`: R-TB-17 |
| `A180`: Wages | `E180`: 69,06,732 | `Control!C17` | `02_trial_balance_vs_control.csv`: Control row 17; `07_rule_results.csv`: R-TB-17 |
| `A138`: Directors Salary | `E138`: 3,60,000 | `Control!C18` | `02_trial_balance_vs_control.csv`: Control row 18; `07_rule_results.csv`: R-TB-18 |
| `A141`: Employers Contribution to PF | `E141`: 7,62,939 | `Control!C19` | `02_trial_balance_vs_control.csv`: Control row 19; `07_rule_results.csv`: R-TB-19 |
| `A159`: Leave Encashment | `E159`: 1,86,624 | `Control!C19` | `02_trial_balance_vs_control.csv`: Control row 19; `07_rule_results.csv`: R-TB-19 |
| `A140`: Employers Contribution to ESIC | `E140`: 2,09,408 | `Control!C19` | `02_trial_balance_vs_control.csv`: Control row 19; `07_rule_results.csv`: R-TB-19 |
| `A176`: Staff Welfare | `E176`: 17,002 | `Control!C20` | `02_trial_balance_vs_control.csv`: Control row 20; `07_rule_results.csv`: R-TB-20 |
| `A135`: BONUS | `E135`: 5,53,250 | `Control!C21` | `02_trial_balance_vs_control.csv`: Control row 21; `07_rule_results.csv`: R-TB-21 |
| `A144`: Gratuity | `E144`: 60,688 | `Control!C22` | `02_trial_balance_vs_control.csv`: Control row 22; `07_rule_results.csv`: R-TB-22 |
| `A128`: Power Charges | `E128`: 54,21,51,921 | `Control!C26` | `02_trial_balance_vs_control.csv`: Control row 26; `07_rule_results.csv`: R-TB-26 |
| `A137`: Diesel Expenses | `E137`: 30,50,005 | `Control!C27` | `02_trial_balance_vs_control.csv`: Control row 27; `07_rule_results.csv`: R-TB-27 |
| `A158`: Labour Charges | `E158`: 6,13,920 | `Control!C28` | `02_trial_balance_vs_control.csv`: Control row 28; `07_rule_results.csv`: R-TB-28 |
| `A143`: Gift & Donation | `E143`: 1,06,800 | `Control!C29` | `02_trial_balance_vs_control.csv`: Control row 29; `07_rule_results.csv`: R-TB-29 |
| `A165`: Rates & Taxes | `E165`: 8,84,363.95 | `Control!C30` | `02_trial_balance_vs_control.csv`: Control row 30; `07_rule_results.csv`: R-TB-30 |
| `A160`: Legal & Professional Charges | `E160`: 2,20,800 | `Control!C31` | `02_trial_balance_vs_control.csv`: Control row 31; `07_rule_results.csv`: R-TB-31 |
| `A163`: Professional Fees | `E163`: 6,07,121 | `Control!C31` | `02_trial_balance_vs_control.csv`: Control row 31; `07_rule_results.csv`: R-TB-31 |
| `A170`: Repairs To Others | `E170`: 5,40,738 | `Control!C33` | `02_trial_balance_vs_control.csv`: Control row 33; `07_rule_results.csv`: R-TB-33 |
| `A171`: Repairs to P&M | `E171`: 2,79,927 | `Control!C33` | `02_trial_balance_vs_control.csv`: Control row 33; `07_rule_results.csv`: R-TB-33 |
| `A136`: Compensation Cess (Exp) | `E136`: 4,24,632 | `Control!C35` | `02_trial_balance_vs_control.csv`: Control row 35; `07_rule_results.csv`: R-TB-35 |
| `A181`: Water Exp | `E181`: 3,28,370 | `Control!C36` | `02_trial_balance_vs_control.csv`: Control row 36; `07_rule_results.csv`: R-TB-36 |
| `A168`: Rent of Portacryo Tank (Gas) | `E168`: 2,96,815 | `Control!C37` | `02_trial_balance_vs_control.csv`: Control row 37; `07_rule_results.csv`: R-TB-37 |
| `A147`: Insurance Charges | `E147`: 7,61,347 | `Control!C41` | `02_trial_balance_vs_control.csv`: Control row 41; `07_rule_results.csv`: R-TB-41 |
| `A142`: Freight Outward to Sales | `E142`: 71,91,354 | `Control!C42` | `02_trial_balance_vs_control.csv`: Control row 42; `07_rule_results.csv`: R-TB-42 |
| `A134`: Bank Charges | `E134`: 30,77,195.18 | `Control!C44` | `02_trial_balance_vs_control.csv`: Control row 44; `07_rule_results.csv`: R-TB-44 |
| `A164`: Professional Tax | `E164`: 100 | `Control!C49` | `02_trial_balance_vs_control.csv`: Control row 49; `07_rule_results.csv`: R-TB-49, R-TB-49b |
| `A179`: VAT Penalty | `E179`: 15,500 | `Control!C50` | `02_trial_balance_vs_control.csv`: Control row 50; `07_rule_results.csv`: R-TB-50, R-TB-50b |
| `A177`: Swachh Bharat Cess Tax 0.5% | `E177`: 92,314 | `Control!C51` | `02_trial_balance_vs_control.csv`: Control row 51; `07_rule_results.csv`: R-TB-51 |
| `A157`: Krishi Kalyan Cess Tax 0.5% | `E157`: 92,314 | `Control!C51` | `02_trial_balance_vs_control.csv`: Control row 51; `07_rule_results.csv`: R-TB-51 |
| `A133`: Advertisement Exps. | `E133`: 15,000 | `Control!C55` | `02_trial_balance_vs_control.csv`: Control row 55; `07_rule_results.csv`: R-TB-55 |
| `A146`: Incometax | `E146`: 22,860 | `Control!C56` | `02_trial_balance_vs_control.csv`: Control row 56; `07_rule_results.csv`: R-TB-56 |
| `A174`: Security Expense | `E174`: 27,26,320.55 | `Control!C58` | `02_trial_balance_vs_control.csv`: Control row 58; `07_rule_results.csv`: R-TB-58 |
| `A155`: Interest  to Bank | `E155`: 1,50,56,732 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A156`: Interest To Bank (LC) | `E156`: 7,06,048 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A152`: Interest on Term Loan | `E152`: 1,29,79,764 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A154`: Interest on Vehicle Loan | `E154`: 14,59,403.44 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A150`: Interest on Loan (Deposit) | `E150`: 10,85,481 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A149`: Interest on Income Tax | `E149`: 2,32,590 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A151`: Interest on Servicetax | `E151`: 12,398 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A148`: Interest on EPF | `E148`: 2,519 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A169`: Rent of Shreejal Plant | `E169`: 60,15,000 | `Control!C60` | `02_trial_balance_vs_control.csv`: Control row 60; `07_rule_results.csv`: R-TB-60 |
| `A167`: Rent of Narmada Plant | `E167`: 4,21,62,000 | `Control!C61` | `02_trial_balance_vs_control.csv`: Control row 61; `07_rule_results.csv`: R-TB-61 |
| `A166`: Rent of Jamuna Plant | `E166`: 27,72,000 | `Control!C61` | `02_trial_balance_vs_control.csv`: Control row 61; `07_rule_results.csv`: R-TB-61 |
| `A175`: Shortage of Finish Goods | `E175`: 1,89,014.94 | `Control!C65` | `02_trial_balance_vs_control.csv`: Control row 65; `07_rule_results.csv`: R-TB-65 |
| `A178`: Telephone Exps. | `E178`: 1,37,365 | `Control!C40` | `02_trial_balance_vs_control.csv`: Control row 40; `07_rule_results.csv`: R-TB-40 |
| `A162`: Postage & Telegramme | `E162`: 16,273 | `Control!C40` | `02_trial_balance_vs_control.csv`: Control row 40; `07_rule_results.csv`: R-TB-40 |
| `A131`: Interest Receipt A/C. | `E131`: 5,78,314 | `Control!C106` | `02_trial_balance_vs_control.csv`: Control row 106; `07_rule_results.csv`: R-TB-106 |
| `A107`: Sales of Casting | `E107`: 61,56,951 | `Control!C96 + C70` | `02_trial_balance_vs_control.csv`: Control row 96; `07_rule_results.csv`: R-TB-96 |
| `A106`: Sales Of Billet | `E106`: 2,54,83,98,846 | `Control!C99 + C74` | `02_trial_balance_vs_control.csv`: Control row 99; `07_rule_results.csv`: R-TB-99 |
| `A110`: Sales of TMT | `E110`: 60,69,24,195 | `Control!C100 + C75` | `02_trial_balance_vs_control.csv`: Control row 100; `07_rule_results.csv`: R-TB-100 |
| `A111`: Sales of TMT IGST | `E111`: 3,71,662 | `Control!C100 + C75` | `02_trial_balance_vs_control.csv`: Control row 100; `07_rule_results.csv`: R-TB-100, R-SAL-03-tmt |
| `A121`: Raw Material 18% | `E121`: 1,77,49,17,416.01 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A122`: Raw Material Purchase | `E122`: 56,15,23,413 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A126`: Freight Inward to R/M | `E126`: 3,37,57,588 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A124`: Clearing Charges (Import Mat.) | `E124`: 1,31,865 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A105`: Sales Accounts | `E105`: 3,19,63,52,564 | `05 Print!G17` | `07_rule_results.csv`: R-SAL-04 |
| `A145`: GST Fees | `E145`: 4,400 | `Control!C50` | `07_rule_results.csv`: R-TB-50b |
| `A108`: Sales Of Raw Material | `E108`: 2,60,22,981 | `Control!C101, C102` | `07_rule_results.csv`: R-TB-102 |
| `A109`: Sales of Raw Material (NE) | `E109`: 84,77,929 | `Control!C101, C102` | `07_rule_results.csv`: R-TB-102 |
| `A113`: Consumable Stores | `E113`: 1,64,68,920 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A114`: General Purchase Multiple | `E114`: 4,11,433 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A115`: General Stores | `E115`: 1,03,20,403 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A116`: General Stores 12 % | `E116`: 9,54,580.1 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A117`: General Stores 18 % | `E117`: 8,31,97,891.5 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A118`: General Stores 28 % | `E118`: 52,50,950.5 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A119`: General Stores 3% | `E119`: 28,869 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A120`: General Stores 5 % | `E120`: 83,31,362 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A125`: Custom Duty (Stores) | `E125`: 1,83,880 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A127`: Freight Inward to Stores | `E127`: 21,95,718 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A164`: Professional Tax — ઉધાર | `C164`: 2,500 | `Control!C49` | `07_rule_results.csv`: R-TB-49b |
| `A164`: Professional Tax — જમા | `D164`: 2,400 | `Control!C49` | ખાતા સાથે વાંચાય છે; અલગ ગણતરી નથી. R-TB-49bના વર્ણનમાં ઉલ્લેખ છે. |
| `A183`: Grand Total — ઉધાર અને જમા | `C183` = 15,75,98,08,428.57; `D183` = 15,75,98,08,428.57 | કુલ ઉધારની કુલ જમા સાથે સરખામણી | `07_rule_results.csv`: R-IN-02 |

ટ્રાયલ બેલેન્સની અન્ય લીટીઓમાં A કૉલમમાં નામ હોય તો તે વાંચાય છે, પણ કોઈ નામવાળી તપાસમાં વપરાતી નથી. ઉત્પાદનની પડતર ફાઇલ 01માંથી ગણાય છે, સીધી ટ્રાયલ બેલેન્સમાંથી નહીં.

### 4.2 વેચાણ ખાતાં — ફાઇલ 06થી 11

પ્રોગ્રામ `Date` લખેલી મથાળાની લીટી શોધે છે (હાલમાં દરેક ખાતામાં લીટી 10). ત્યાર પછીની લીટી ત્યારે જ વ્યવહાર ગણાય છે જ્યારે A કૉલમમાં Excel તારીખ હોય. કુલ સરવાળાની લીટીમાં A કે B કૉલમમાં `Grand Total` હોવું જોઈએ. ફાઇલ 07–11માં પહેલું પત્રક વાંચાય છે; ફાઇલ 06માં `Billet Godhra` અને `Sales of Casting` નામનાં પત્રકો વાંચાય છે.

| કૉલમ | ભરવાની વિગત | પરિણામ અને ઉપયોગ |
|---|---|---|
| A | તારીખ — વ્યવહાર ઓળખે છે | `01_inputs_sales_ledgers.csv`: `lines`, `date_from`, `date_to`; `07_rule_results.csv`: R-IN-04, R-IN-05 |
| B | વિગત — પક્ષકારનું નામ | `07_rule_results.csv`: R-IN-04, R-IN-05 |
| C | વાઉચરનો પ્રકાર | `01_inputs_sales_ledgers.csv`: `voucher_types`; `07_rule_results.csv`: R-IN-04, R-IN-05 |
| D | Vch No. — વાઉચર નંબર | `07_rule_results.csv`: R-IN-04, R-IN-05 |
| E | જથ્થો MTમાં | `01_inputs_sales_ledgers.csv`: `qty_mt`; `07_rule_results.csv`: R-IN-03, R-IN-04, R-IN-05, R-SAL-01 |
| F, G | Alt. Units અને ભાવ | વાંચાતું નથી |
| H | રકમ ₹ | `01_inputs_sales_ledgers.csv`: `value_rs`; `07_rule_results.csv`: R-IN-04, R-IN-05, R-SAL-03, R-SAL-05 |
| I | કુલ રકમ ₹ | ફક્ત વાંચાય છે; પરિણામમાં લખાતું નથી |
| J | Sales Of Billet / Sales of Casting / Sales of TMT ₹ | `01_inputs_sales_ledgers.csv`: `net_sales_col_total` Grand Total લીટીમાંથી; ભેગું ખાતું 10, J3168, વધુમાં `07_rule_results.csv`: R-SAL-03-combined |
| K | વેચાણની મૂળ એક્સાઇઝ ₹ | `01_inputs_sales_ledgers.csv`: `excise` |
| L અને તે પછી | અન્ય કર અને રાઉન્ડિંગ | વાંચાતું નથી |
| Grand Total લીટી | E, H, I, J, Kના કુલ સરવાળા | E વ્યવહારના જથ્થાના સરવાળાને તપાસે છે; J 01માં જાય છે. H, I અને Kના કુલ વાંચાય છે પણ અલગ પરિણામ તરીકે લખાતા નથી. |

| ફાઇલ અને પત્રક | વ્યવહારની લીટીઓ | લીટીઓની સંખ્યા | Grand Total જથ્થો MT | લીટીઓનો સરવાળો MT | રકમનો સરવાળો ₹ | પરિણામ |
|---|---|---|---|---|---|---|
| `06_input_godhra_billet_and_casting_sales.xlsx` — `Billet Godhra` | 11–2611 | 2601 | `E2612`: 71,280.500 | 71,280.500 | 2,12,53,21,468.00 | `01_inputs_sales_ledgers.csv` `godhra_billet_dup`; `07_rule_results.csv`: ફાઇલ 07ની નકલ; નકલની તપાસ R-IN-04 |
| `06_input_godhra_billet_and_casting_sales.xlsx` — `Sales of Casting` | 11–23 | 13 | `E24`: 173.480 | 173.480 | 61,56,951.00 | `01_inputs_sales_ledgers.csv` `casting`; `07_rule_results.csv`: R-IN-03-casting, R-SAL-01-casting, R-SAL-03-casting |
| `07_input_godhra_billet_sales.xlsx` — `Billet Godhra` | 11–2611 | 2601 | `E2612`: 71,280.500 | 71,280.500 | 2,12,53,21,468.00 | `01_inputs_sales_ledgers.csv` `godhra_billet`; `07_rule_results.csv`: R-IN-03-godhra_billet, R-IN-04, R-IN-05, R-SAL-01-billets_g, R-SAL-05 |
| `08_input_awakhal_billet_sales.xlsx` — `Sales Of Billet` | 11–450 | 440 | `E451`: 11,577.570 | 11,577.570 | 34,35,89,931.00 | `01_inputs_sales_ledgers.csv` `awakhal_billet`; `07_rule_results.csv`: R-IN-03-awakhal_billet, R-IN-05, R-SAL-01-billets_a, R-SAL-03-awakhal |
| `09_input_billet_sales_plant_not_named.xlsx` — `Sales Of Billet` | 11–128 | 118 | `E129`: 2,808.740 | 2,808.740 | 8,15,57,639.00 | `01_inputs_sales_ledgers.csv` `noname_billet`; `07_rule_results.csv`: R-IN-03-noname_billet, R-IN-05, R-IN-06, R-SAL-01-billets_m |
| `10_input_combined_billet_sales.xlsx` — `Sales Of Billet` | 11–3167 | 3157 | `E3168`: 85,628.755 | 85,628.755 | 2,54,94,33,942.00 | `01_inputs_sales_ledgers.csv` `combined_billet`; `07_rule_results.csv`: R-IN-03-combined_billet, R-IN-05, R-SAL-03-combined |
| `11_input_tmt_sales.xlsx` — `Sales of TMT` | 11–1256 | 1246 | `E1257`: 18,545.340 | 18,545.340 | 60,69,24,195.00 | `01_inputs_sales_ledgers.csv` `tmt`; `07_rule_results.csv`: R-IN-03-tmt, R-SAL-01-tmt, R-SAL-03-tmt |

ફાઇલ 06 અને 07માં ગોધરાનું એક જ બિલેટ ખાતું છે; ફાઇલ 06ની નકલ ફક્ત સરખામણી અને નકલની તપાસ માટે વપરાય છે. ફાઇલ 09માં પ્લાન્ટનું નામ નથી, તેથી તેને અલગ રાખી છે. ખાતાનો જથ્થો પડતરના જથ્થા સાથે સરખાવાય છે; પડતરમાં વેચાયેલો જથ્થો ફાઇલ 01માંથી આવે છે.

### 4.3 વેચાણ, એક્સાઇઝ, VAT અને કાચા માલનો સારાંશ — 05_input_sales_excise_vat_rm_summary.xlsx, Print

| ઉત્પાદન, કૉલમ C | જથ્થો MT | ચોખ્ખું વેચાણ ₹ | એક્સાઇઝ ₹ | જથ્થાનું પરિણામ |
|---|---|---|---|---|
| M.S.Ingots | `F7` = 0 | `G7` = 0 | `H7` = 0 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| CTD Bars | `F8` = 0 | `G8` = 0 | `H8` = 0 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| Casting | `F9` = 173.48 | `G9` = 61,56,951 | `H9` = 1,43,235 | `07_rule_results.csv`: R-SAL-01-casting |
| C.I.Mould | `F10` = 0 | `G10` = 0 | `H10` = 0 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| Billets (Godhra Plant) | `F11` = 71,278.965 | `G11` = 2,12,60,20,107.81 | `H11` = 5,63,57,675 | `07_rule_results.csv`: R-SAL-01-billets_g, R-SAL-02-godhra |
| Billets (Awakhal Plant) | `F12` = 11,577.57 | `G12` = 34,35,89,931 | `H12` = 89,23,521 | `07_rule_results.csv`: R-SAL-01-billets_a |
| Billets (Mamsa Plant) | `F13` = 2,713.385 | `G13` = 7,87,88,807.19 | `H13` = 36,64,155 | `07_rule_results.csv`: R-SAL-01-billets_m |
| TMT Bars (Mamsa Plant) | `F14` = 18,617.94 | `G14` = 60,72,95,857 | `H14` = 2,08,41,348 | `07_rule_results.csv`: R-SAL-01-tmt |
| RM Sales (Scrap) (NE) | `F15` = ખાલી | `G15` = 3,25,06,835 | `H15` = 0 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| Other Scrap (P&M) | `F16` = ખાલી | `G16` = 19,94,075 | `H16` = ખાલી | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |

C7:C16નાં ઉત્પાદનનાં નામ, G7:G16નું ચોખ્ખું વેચાણ અને H7:H16ની એક્સાઇઝ વાંચાય છે, પણ આગળ વપરાતાં નથી.

| સ્થાન | અર્થ | હાલની કિંમત | પરિણામ |
|---|---|---|---|
| `Print!C1` | વર્ષ | 2017-18 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `Print!G17` | કુલ ચોખ્ખું વેચાણ ₹ | 3,19,63,52,564 | `07_rule_results.csv`: R-SAL-04 ટ્રાયલ બેલેન્સના Sales Accounts સાથે |
| `Print!H17` | કુલ એક્સાઇઝ ₹ | 8,99,29,934 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `Print!E21` | ખરીદી પર VAT ₹ | 3,19,67,734 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `Print!E22` | વેચાણ પર VAT ₹ | 4,08,92,311 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `Print!E23` | ચૂકવેલ VAT ₹ | -89,24,577 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `Print!E26`, `Print!F26`, `Print!G26` | અવાખલનો કાચો માલ: શરૂઆત, ખરીદી, અંત ₹ | 2,13,46,490; 28,58,19,079; 2,73,76,580 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `Print!H26` | અવાખલમાં વપરાયેલો કાચો માલ ₹ | 27,97,88,989 | `07_rule_results.csv`: R-POL-04 → Control!I13 |
| `Print!E27`, `Print!F27`, `Print!G27` | મમસાનો કાચો માલ: શરૂઆત, ખરીદી, અંત ₹ | 1,93,38,630; 54,30,75,270; 3,00,16,397.5 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `Print!H27` | મમસામાં વપરાયેલો કાચો માલ ₹ | 53,23,97,502.5 | `07_rule_results.csv`: R-POL-05 → Control!J13 |
| `Print!C39` | સારાંશની છેલ્લી નોંધ | Raw Materials purchase entry entered in single for all plant. So, plant wise rm cosumption is not available. | `07_rule_results.csv`: R-POL-03 C31:C39માંની છેલ્લી ભરેલી નોંધ લખે છે |

## 5. તપાસ માટેના સંદર્ભ ઇનપુટ

આ ખાનાં પરિણામ તપાસવા માટેના સંદર્ભ છે. તે ઉત્પાદનની ગણાતી પડતર નક્કી કરતાં નથી.

| સ્થાન | અર્થ | હાલની કિંમત | પરિણામ |
|---|---|---|---|
| `01_costing_workings.xlsx` — `Costing!G49` | ટૅક્સ ઑડિટ રિપોર્ટમાંથી ટાંકેલો તૈયાર માલનો શરૂઆતનો સ્ટોક, MT | 468 | `07_rule_results.csv`: R-QTY-07 |
| `01_costing_workings.xlsx` — `Costing!K49` | ટૅક્સ ઑડિટ રિપોર્ટમાંથી ટાંકેલો વેચાણ માટે કાઢેલો જથ્થો, MT | 1,04,300 | `07_rule_results.csv`: R-QTY-08 |
| `01_costing_workings.xlsx` — `Costing!I49` | ટૅક્સ ઑડિટ રિપોર્ટમાંથી ટાંકેલો તૈયાર માલનો અંતિમ સ્ટોક, MT | 1,893 | `07_rule_results.csv`: R-QTY-09 |
| `01_costing_workings.xlsx` — `Billets-G!E19` | ગોધરાની સ્થાપિત ક્ષમતા, MT | 66,000 | `07_rule_results.csv`: R-QTY-12 |
| `01_costing_workings.xlsx` — `Costing!N8` | ગોધરા કાસ્ટિંગના કારખાનાના ઉપરી ખર્ચનું સૂત્ર; કાચા માલનો ખર્ચ F8 સામેલ છે કે નહીં તે તપાસાય છે | `=(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13` | `07_rule_results.csv`: R-ALC-07 |
| `01_costing_workings.xlsx` — `Proforma-E!K23` | કંપનીનો કુલ નફો ₹ | 2,03,98,617.3603 | `07_rule_results.csv`: R-PRD-06 |
| `01_costing_workings.xlsx` — `Reco!E19` | કંપનીનો પડતર નફો ₹ | 2,03,98,617.3603 | `07_rule_results.csv`: R-REC-02 |
| `02_cost_audit_annexure.xlsx` — `B1!G23` | જોડાણમાં બિલેટનું ઉત્પાદન, MT | 85,709.29 | `07_rule_results.csv`: R-QTY-10 |
| `02_cost_audit_annexure.xlsx` — `B1!N56` | ગોધરાનું ઉત્પાદન, MT | 71,542.182 | `07_rule_results.csv`: R-QTY-11-Godhra |
| `02_cost_audit_annexure.xlsx` — `B1!O56` | અવાખલનું ઉત્પાદન, MT | 11,666.813 | `07_rule_results.csv`: R-QTY-11-Awakhal |
| `02_cost_audit_annexure.xlsx` — `B1!P56` | મમસાનું ઉત્પાદન, MT | 22,516.005 | `07_rule_results.csv`: R-QTY-11-Mamsa |
| `02_cost_audit_annexure.xlsx` — `D1!E17` | જોડાણમાં બિલેટનો નફો ₹ | 1,89,36,511.1296 | `07_rule_results.csv`: R-PRD-05 |
| `02_cost_audit_annexure.xlsx` — `D1!E20` | જોડાણમાં કુલ નફો ₹ | 2,03,98,617.3603 | `07_rule_results.csv`: R-PRD-04 |
| `02_cost_audit_annexure.xlsx` — `D1!E14` | જોડાણમાં કાસ્ટિંગનો નફો ₹ | 19,015.0496 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `02_cost_audit_annexure.xlsx` — `D1!E18` | જોડાણમાં TMTનો નફો ₹ | 14,43,091.1812 | ફક્ત વાંચાય છે; આગળ વપરાતું નથી |
| `02_cost_audit_annexure.xlsx` — `D2!D25` | જોડાણમાં સ્ટોક મૂલ્યાંકનનો તફાવત ₹ | 70,63,559.6397 | `07_rule_results.csv`: R-REC-04 |
| `02_cost_audit_annexure.xlsx` — `D2!D34` | જોડાણમાં નાણાકીય નફો ₹ | 2,83,61,126 | `07_rule_results.csv`: R-REC-03 |
| `03_cost_accounting_policy_converted.xlsx` — `A3!C19` | કાચા માલના મૂલ્યાંકનની નીતિ | The Company purchases the steel scrap and it is converted into billets or casting. The valuation of Raw material is done on FIFO at the landed cost. | `07_rule_results.csv`: R-POL-01 |
| `01_costing_workings.xlsx` — `Control!P13:P130` | શૂન્ય હોવા જોઈતાં સૂત્રનાં ખાનાં | PASS: 96 તપાસ ખાનાં જોયાં. | `07_rule_results.csv`: R-ALC-02 |
| `01_costing_workings.xlsx` — `Costing!E25:P25` | ઉત્પાદનના કુલની Control અને Qty. સાથે તપાસ | બધાં શૂન્ય | `07_rule_results.csv`: R-PRD-02 |
| `01_costing_workings.xlsx` — `Costing!E48, G48, H48, I48, K48, M48, N48, O48, R48` | શૂન્ય હોવા જોઈતી તપાસ | બધાં શૂન્ય | `07_rule_results.csv`: R-PRD-03 |
| `01_costing_workings.xlsx` — બધાં પત્રકો | વર્ષનું લેબલ | FAIL: 21 ખાનાંમાં 2016-17 લખ્યું છે. Qty., Control અને Costing પર 2017-18 છે, અને આંકડા 2017-18ના જોડાણ સાથે મળે છે. | `07_rule_results.csv`: R-YR-01 |
| `03_cost_accounting_policy_converted.xlsx` — `A3!C29, C46` | કારખાનાના ઉપરી ખર્ચ અને તૈયાર માલના મૂલ્યાંકનની નીતિ | દસ્તાવેજી સંદર્ભ તરીકે ટાંક્યા છે; પ્રોગ્રામ આ ખાનાં વાંચતો નથી | `07_rule_results.csv`: R-ALC-07, R-ALC-09 (સ્રોત સંદર્ભ) |

### 5.1 સરખામણી માટે વપરાતી કંપનીની ઉત્પાદન પડતર

| ઉત્પાદન | ઉત્પાદન પડતરની લીટી | સ્ટોક અને વેચાણની લીટી | પરિણામ |
|---|---|---|---|
| M.S. Ingots (Godhra) | `Costing!F7:P7` | `Costing!G31:S31` | `05_comparison_with_company_costing.csv`: M.S. Ingots (Godhra) |
| Casting (Godhra) | `Costing!F8:P8` | `Costing!G32:S32` | `05_comparison_with_company_costing.csv`: Casting (Godhra) |
| C.I. Mould (Godhra) | `Costing!F9:P9` | `Costing!G33:S33` | `05_comparison_with_company_costing.csv`: C.I. Mould (Godhra) |
| Billets (Godhra) | `Costing!F10:P10` | `Costing!G34:S34` | `05_comparison_with_company_costing.csv`: Billets (Godhra) |
| CTD Bars (Godhra) | `Costing!F15:P15` | `Costing!G38:S38` | `05_comparison_with_company_costing.csv`: CTD Bars (Godhra) |
| Billets (Awakhal) | `Costing!F17:P17` | `Costing!G40:S40` | `05_comparison_with_company_costing.csv`: Billets (Awakhal) |
| Billets (Mamsa) | `Costing!F19:P19` | `Costing!G42:S42` | `05_comparison_with_company_costing.csv`: Billets (Mamsa) |
| TMT Bars (Mamsa) | `Costing!F21:P21` | `Costing!G44:S44` | `05_comparison_with_company_costing.csv`: TMT Bars (Mamsa) |

સરખાવાતા ઉત્પાદન પડતરના કૉલમ: F → `rm_cost`, G → `production_qty`, H → `salaries`, I → `power`, J → `stores`, K → `direct_expenses`, L → `repairs`, M → `depreciation`, N → `factory_oh`, O → `recoveries`, P → `cost_of_production`.

સરખાવાતા સ્ટોક અને વેચાણના કૉલમ: G → `opening_qty`, H → `opening_value`, I → `closing_qty`, J → `closing_value`, K → `sold_qty`, L → `cogs`, M → `admin`, N → `selling`, O → `finance`, Q → `cost_of_sales`, R → `net_sales`, S → `margin`.

પરિણામ `05_comparison_with_company_costing.csv` અને R-PRD-01માં જાય છે. ઉત્પાદનની લીટીઓનો E કૉલમ (કાચા માલનો જથ્થો) આ સરખામણીમાં સામેલ નથી. પ્રોગ્રામ દરેક ઉત્પાદન માટે `recoveries` 0 રાખે છે.

## 6. પરિણામની ફાઇલો અને હાલનાં પરિણામ

| પરિણામ ફાઇલ | સમાવિષ્ટ વિગત | ક્યાંથી આવે છે |
|---|---|---|
| `outputs/01_inputs_sales_ledgers.csv` | દરેક વેચાણ ખાતાના કુલ આંકડા: લીટીઓ, જથ્થો, રકમ, ચોખ્ખા વેચાણના કૉલમનો સરવાળો, એક્સાઇઝ અને તારીખ | ફાઇલ 06–11 |
| `outputs/02_trial_balance_vs_control.csv` | ટ્રાયલ બેલેન્સનાં ખાતાં અને Controlની રકમની સરખામણી | ફાઇલ 01 અને 04 |
| `outputs/03_cost_centre_allocation_rebuilt.csv` | Controlની દરેક લીટીની ખર્ચ કેન્દ્ર G–Oમાં વહેંચણી | 01 Control |
| `outputs/04_product_costing_rebuilt.csv` | દરેક ઉત્પાદન અને કુલ માટે પડતર, સ્ટોક, વેચાણ અને નફો | 01 Qty., Control, Costing |
| `outputs/05_comparison_with_company_costing.csv` | ગણેલા આંકડાની કંપનીના Costing પત્રક સાથે સરખામણી | 01 Costing અને ગણેલી ઉત્પાદન પડતર |
| `outputs/06_reconciliation.csv` | પડતરના નફાને નાણાકીય નફા સાથે મેળવવો | ઉત્પાદનની પડતર અને મેળના ઇનપુટ |
| `outputs/07_rule_results.csv` | બધી 114 તપાસની સ્થિતિ અને વિગત | વાંચેલાં પત્રકો અને ગણેલાં પરિણામ |
| `outputs/08_costing_result.json` | ભેગા કુલ આંકડા, જથ્થા, મેળ, નિયમોની સંખ્યા, ખૂટતા ઇનપુટ અને મૂળ ફાઇલોની ચકાસણી | બધાં ગણેલાં પરિણામ |
| `outputs/09_draft_report_gu.md`, `outputs/09_draft_report_en.md` | ગુજરાતી અને અંગ્રેજીમાં મુસદ્દા અહેવાલ | ઉત્પાદનની પડતર, મેળ અને નિયમો |
| `outputs/10_cma_review_list_gu.md`, `outputs/10_cma_review_list_en.md` | FAIL અને REVIEW બાબતો અને ન આપેલા ઇનપુટ | નિયમોનાં પરિણામ અને ખૂટતા ઇનપુટની યાદી |

### 6.1 ઉત્પાદનનાં હાલનાં પરિણામ

| ઉત્પાદન | ઉત્પાદન MT | ઉત્પાદન પડતર ₹ | વેચાયેલ MT | વેચાણની પડતર ₹ | ચોખ્ખું વેચાણ ₹ | નફો ₹ |
|---|---|---|---|---|---|---|
| M.S. Ingots (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Casting (Godhra) | 173.480 | 60,28,658.52 | 173.480 | 61,37,935.95 | 61,56,951.00 | 19,015.05 |
| C.I. Mould (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Godhra) | 71,368.702 | 2,08,01,57,103.27 | 71,217.325 | 2,11,05,46,354.95 | 2,12,60,20,108.00 | 1,54,73,753.05 |
| CTD Bars (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Awakhal) | 11,666.813 | 33,80,79,039.89 | 11,577.570 | 34,04,75,844.55 | 34,35,89,931.00 | 31,14,086.45 |
| Billets (Mamsa) | 2,673.775 | 7,62,56,047.66 | 2,713.385 | 7,84,40,135.37 | 7,87,88,807.00 | 3,48,671.63 |
| TMT Bars (Mamsa) | 19,842.230 | 64,04,89,890.62 | 18,617.940 | 60,58,52,765.82 | 60,72,95,857.00 | 14,43,091.18 |
| કુલ | 1,05,725.000 | 3,14,10,10,739.96 | 1,04,299.700 | 3,14,14,53,036.64 | 3,16,18,51,654.00 | 2,03,98,617.36 |

### 6.2 જથ્થાનાં હાલનાં પરિણામ

| પ્લાન્ટ | વપરાયેલો કાચો માલ MT | બર્નિંગ લૉસ MT |
|---|---|---|
| ગોધરા | 74,507.540 | 2,965.358 |
| અવાખલ | 12,035.480 | 368.667 |
| મમસા | 24,286.155 | 1,770.150 |
| CTD | 0.000 | — |
| કંપનીનું કુલ | 1,10,829.175 | — |

### 6.3 હાલનો નફો અને મેળ

| પરિણામ | રકમ ₹ | પરિણામનું ખાનું |
|---|---|---|
| પડતરનો નફો | ₹2,03,98,617.36 | `outputs/06_reconciliation.csv: cost_profit` |
| ઉમેરો: પડતરમાં ન લીધેલી આવક | ₹22,84,583.00 | `outputs/06_reconciliation.csv: incomes_not_in_cost` |
| બાદ: પડતરમાં ન લીધેલો ખર્ચ | ₹-13,85,634.00 | `outputs/06_reconciliation.csv: expenses_not_in_cost` |
| સ્ટોક મૂલ્યાંકનનો તફાવત (નાણાકીય − પડતર) | ₹70,63,559.64 | `outputs/06_reconciliation.csv: stock_valuation_difference` |
| નાણાકીય નફો, ફરી ગણેલો | ₹2,83,61,126.00 | `outputs/06_reconciliation.csv: financial_profit_rebuilt` |
| નાણાકીય નફો, ચોપડા મુજબ | ₹2,83,61,126.00 | `outputs/06_reconciliation.csv: financial_profit_books` |
| તફાવત | ₹0.00 | `outputs/06_reconciliation.csv: difference` |

Control સાથે ખર્ચ કેન્દ્રની વહેંચણીના તફાવત: 0. સરખાવેલા ઉત્પાદનના આંકડા: 184; તફાવત: 0.

| નિયમની સ્થિતિ | સંખ્યા |
|---|---|
| PASS — તપાસ પાસ | 89 |
| FAIL — તફાવત મળ્યો | 8 |
| REVIEW — CMAની તપાસ જોઈએ | 9 |
| INFO — માહિતી | 8 |
| કુલ | 114 |

ફરી ચલાવેલાં પરિણામ પહેલાંનાં પરિણામ સાથે મળે છે.

## 7. ખુલ્લી FAIL અને REVIEW બાબતો

આ બાબતો આપેલા ડેટા મુજબ નોંધી છે. કોઈ ગોઠવણ કે CMAનો નિર્ણય કર્યો નથી.

### 7.1 FAIL — 8 બાબતો

| નિયમ | નોંધાયેલી બાબત | અપેક્ષિત | મળેલ | તફાવત | નોંધ | સ્રોત |
|---|---|---|---|---|---|---|
| `R-QTY-07` | તૈયાર માલનો શરૂઆતનો સ્ટોક: પડતરમાં 467.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 468 MT | 468 | 467.7 | -0.3 | તફાવત 0.3 MT છે, જે પત્રકની પોતાની 'Check to be zero' લીટીમાં પણ દેખાય છે. | Costing!G46 vs G49; annexure B1!I55:I57 |
| `R-QTY-08` | વેચાણ માટે કાઢેલો જથ્થો: પડતરમાં 104,299.7 MT, ટૅક્સ ઑડિટ રિપોર્ટમાં 104,300 MT | 1,04,300 | 1,04,299.7 | -0.3 | તફાવત 0.3 MT છે. | Costing!K46 vs K49; annexure B1!I55:I57 |
| `R-SAL-01-billets_g` | Billets Godhra: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | 71,217.325 | 71,280.5 | 63.175 | સારાંશ પત્રકમાં જથ્થો 71278.965 MT. | Godhra billet sales ledger |
| `R-SAL-01-tmt` | TMT Bars: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | 18,617.94 | 18,545.34 | -72.6 | સારાંશ પત્રકમાં જથ્થો 18617.94 MT. | TMT sales ledger |
| `R-TB-21` | Controlના P&L ખાનામાં 'Bonus' = ટ્રાયલ બેલેન્સ (BONUS) | 5,53,250 | 5,53,350 | 100 | — | Control!C21; 04_input_trial_balance.xlsx |
| `R-TB-49` | Controlના P&L ખાનામાં 'Professional Tax' = ટ્રાયલ બેલેન્સ (Professional Tax) | 100 | 2,500 | 2,400 | — | Control!C49; 04_input_trial_balance.xlsx |
| `R-TB-50` | Controlના P&L ખાનામાં 'Penalty' = ટ્રાયલ બેલેન્સ (VAT Penalty) | 15,500 | 19,900 | 4,400 | — | Control!C50; 04_input_trial_balance.xlsx |
| `R-YR-01` | કાર્યપત્રકનાં પત્રકો પર 2016-17 લખ્યું છે, જ્યારે જોડાણ અને નીતિ 1 એપ્રિલ 2017થી 31 માર્ચ 2018 માટે છે | 2017-18 | 2016-17 | — | 21 ખાનાંમાં 2016-17 લખ્યું છે. Qty., Control અને Costing પર 2017-18 છે, અને આંકડા 2017-18ના જોડાણ સાથે મળે છે. | Reco!C5; Proforma-A!B8; B&C Ingots!C12; B&C Ingots!C99; Castings!C12; Castings!C99; C.I.Mould!C12; C.I.Mould!C99; B&C CTD Bars!C12; B&C CTD Bars!C99; Billets-G!C12; Billets-G!C99; Billets-A!C12; Billets-A!C99; Billets-M!C12; Billets-M!C99; TMT Bars-M!C12; TMT Bars-M!C99; Proforma-D!C4; Proforma-E!C4; List!B4 |

### 7.2 REVIEW — 9 બાબતો

| નિયમ | નોંધાયેલી બાબત | અપેક્ષિત | મળેલ | તફાવત | નોંધ | સ્રોત |
|---|---|---|---|---|---|---|
| `R-IN-06` | 2,808.74 MT જથ્થાવાળા બિલેટ વેચાણ ખાતાનો પ્લાન્ટ ફાઇલમાં લખેલો નથી | Mamsa (assumed earlier) | not stated | — | 2,808.74 MT જથ્થો મમસાના પડતર વેચાણ 2,713.385 MT જેટલો નથી. CMAની ખાતરી વગર આ ખાતાને મમસાનું ન ગણવું. | 09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet' |
| `R-QTY-12` | ગોધરાની સ્થાપિત ક્ષમતા: કાર્યપત્રકના Proforma Bમાં 66,000 MT, જોડાણ B1ની નોંધ 1માં 2017-18 માટે 80,000 MT | 80,000 | 66,000 | -14,000 | 66,000 MT એ જોડાણ B1ની નોંધ 2 મુજબ 2016-17ની ગોધરાની ક્ષમતા છે. કાર્યપત્રકમાં ગયા વર્ષની ક્ષમતા રહી ગઈ લાગે છે. | Workings Billets-G!E19 vs annexure B1!A51 |
| `R-SAL-01-billets_m` | Billets Mamsa: વેચાણ ખાતાનો જથ્થો અને પડતરમાં વેચાયેલો જથ્થો | 2,713.385 | — | — | મમસા નામનું કોઈ ખાતું નથી. નામ વગરના ખાતામાં 2808.74 MT છે. સારાંશ પત્રકમાં જથ્થો 2713.385 MT છે. | No ledger named Mamsa |
| `R-TB-79` | Controlનો ઘસારો ટ્રાયલ બેલેન્સમાં અલગ ખાતા તરીકે મળતો નથી | — | 3,36,37,873 | — | ઘસારાનું પત્રક / કાયમી મિલકત રજિસ્ટર આપ્યું નથી. | Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance |
| `R-ALC-03` | સ્ટોર્સ વપરાશની ટકાવારીનો સરવાળો 100% | 100 | 100.3775 | 0.3775 | કુલ 100.3775% છે. પત્રક આ કુલથી ભાગે છે, તેથી આખી રકમ વહેંચાય છે. | Control!F11 = SUM(G11:N11); H11 = 81.8775-7 |
| `R-ALC-07` | નીતિ: કારખાનાનો ઉપરી ખર્ચ રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે. ગોધરાનાં ઉત્પાદનો માટે કાર્યપત્રકનું સૂત્ર કાચા માલનો ખર્ચ પણ ગણે છે | conversion cost | includes RM | — | વપરાયેલો આધાર લખેલી નીતિ સાથે મળે છે કે નહીં તે CMAએ નક્કી કરવાનું છે. | Policy A3 (c) C29; Costing!N8 formula =(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13 |
| `R-ALC-08` | કાચા માલના ખર્ચનું વજન: લેબલમાં 'કાચા માલની ગુણવત્તા પર આધારિત' લખ્યું છે, પણ 'ખરેખર વેચાણના ભાવ પર આધારિત' પણ લખ્યું છે | — | — | — | RM Cost Weightage based on quality of RM Input. But this is actually dependent/based on sales realisation rate | Qty.!B65 |
| `R-ALC-09` | તૈયાર માલનો અંતિમ સ્ટોક ચાલુ વર્ષની સરેરાશ પડતર ઉપરાંત સૂત્રમાં ઉમેરેલી વધારાની રકમે ગણ્યો છે | 0 | 79,59,339 | — | વધારાની રકમ: billets_g 1,890,000.00, billets_a 850,000.00, billets_m 200,000.00, tmt 5,019,339.00. નીતિ મુજબ પડતર હિસાબમાં તૈયાર માલ ચાલુ વર્ષની સરેરાશ પડતરે ગણાય છે. આ રકમ ઉમેરવાનું કારણ ફાઇલોમાં નથી. | Costing!J34, J40, J42, J44; policy A3 (f) C46 |
| `R-POL-02` | કાચા માલની ખરીદીનું રજિસ્ટર / FIFO કાર્યપત્રક આપ્યું નથી, તેથી ઇનપુટમાંથી કાચા માલનું મૂલ્ય ફરી બનાવી શકાતું નથી | — | — | — | પ્લાન્ટ પ્રમાણે કાચા માલના વપરાશની રકમ Control (કંપનીનું કાર્યપત્રક) અને સારાંશ પત્રકમાંથી લીધી છે. | Input files 04-11 |

## 8. જે ઇનપુટ આપ્યા નથી

| ઇનપુટ | કિંમત | હાલમાં વપરાતો આપેલો ડેટા | પરિણામ (ફાઇલ નંબર) |
|---|---|---|---|
| કાચા માલની ખરીદીનું રજિસ્ટર / FIFO મૂલ્યાંકનનું કાર્યપત્રક | આપ્યું નથી | પ્લાન્ટ પ્રમાણે કાચા માલની રકમ 01 Control!C13, I13 અને J13માંથી લીધી છે; તપાસ માટે સારાંશ 05ના H26 અને H27 વપરાય છે. | 04 `rm_cost`; 07 R-POL-02 |
| પ્લાન્ટ પ્રમાણે કાચા માલના સ્ટોકના જથ્થા (શરૂઆત, ખરીદી, વેચાણ, અંત) અલગ ઇનપુટ તરીકે | આપ્યું નથી | 01 `Qty.!C11:K16` | 08 `quantities` |
| ઉત્પાદન અને તૈયાર માલના સ્ટોકના જથ્થા અલગ ઇનપુટ તરીકે | આપ્યું નથી | 01 `Qty.!D34:K38` | 04, 08 |
| ખર્ચ કેન્દ્ર પ્રમાણે સ્ટાફ અને કામદારોની સંખ્યા, સ્ટોર્સ વપરાશની ટકાવારી, પાવરના યુનિટ અને પાવર વહેંચણીની ટકાવારી | આપ્યું નથી | 01 `Control!G9:O11, F120, G121:M121` | 03, 04 |
| ઘસારાનું પત્રક / કાયમી મિલકત રજિસ્ટર | આપ્યું નથી | 01 `Control!C80:E91` | 03, 04 `depreciation`; 07 R-TB-79 |
| તૈયાર માલના શરૂઆતના સ્ટોકની રકમ (ગયા વર્ષના પડતર રેકોર્ડ) | આપ્યું નથી | 01 `Costing!H31, H32, H33, H34, H38, H40, H42, H44` | 04 `opening_value` |
| મમસા નામ સાથેનું મમસાનું બિલેટ વેચાણ ખાતું | આપ્યું નથી | બદલે કોઈ ખાતું ગણ્યું નથી. ફાઇલ 09 અલગ રહે છે. | 07 R-IN-06, R-SAL-01-billets_m |
| ગોધરા બિલેટના જથ્થામાં 61.64 MT અને અંતિમ સ્ટોકની રકમમાં ઉમેરેલી વધારાની રકમની સમજૂતી | આપ્યું નથી | 01 `Qty.!H38`, `Costing!J34, J40, J42, J44` આપેલા મુજબ વપરાય છે | 04, 07 R-ALC-09 |
| ટૅક્સ ઑડિટ રિપોર્ટ (ફક્ત કાર્યપત્રક અને જોડાણમાં ટાંકેલા આંકડા મળે છે) | આપ્યું નથી | ફક્ત કાર્યપત્રક અને જોડાણમાં ટાંકેલા આંકડા, જેમ કે 01 Costing!G49, I49 અને K49. | 07 R-QTY-07, R-QTY-08, R-QTY-09 |

સ્ટોર્સના સ્ટોકમાં થયેલો ફેરફાર પણ ઇનપુટમાં નથી. તેથી R-TB-25માં Controlનો સ્ટોર્સ ખર્ચ C25 ટ્રાયલ બેલેન્સની સ્ટોર્સ ખરીદી સાથે ફક્ત માહિતી તરીકે સરખાવાય છે.

આ ખૂટતા દસ્તાવેજો માટે પ્રોગ્રામમાં અલગ ઇનપુટ સ્થાન નથી. આવો ડેટા વાપરવા પત્રકોની નકલમાં ઉપર બતાવેલાં ખાનાં બદલવાં પડે અથવા પ્રોગ્રામ બદલવો પડે. બધાં પરિણામ CMAની તપાસ માટેનો મુસદ્દો જ છે.
