#!/usr/bin/env python3
"""Builds the knowledge bases, rule catalogue, agent spec and combined write-ups (Gujarati and English)."""
import csv, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "outputs")
F = "~~~"

KB = [
 ("K01", "કંપની અને સમયગાળો", "Company and period", [
  ("કંપની Kothi Steel Limited, Godhra. પડતર હિસાબનો સમયગાળો 1 એપ્રિલ 2017થી 31 માર્ચ 2018.",
   "Company: Kothi Steel Limited, Godhra. Costing period: 1 April 2017 to 31 March 2018.", "Policy A1 B2, C29, C33; Annexure A4 A3"),
  ("ત્રણ પ્લાન્ટ: ગોધરા (Godhra), શ્રીજલ પ્લાન્ટ અવાખલ (ભાડે), નર્મદા પ્લાન્ટ મમસા (ભાડે).",
   "Three plants: Godhra; Shreejal plant at Awakhal (on lease); Narmada plant at Mamsa (on lease).", "Policy A3 C9, E9-E13"),
  ("ઉત્પાદનો: M.S. Ingots, Casting, CTD Bars, C.I. Mould, Billets, TMT Bars. 2017-18માં M.S. Ingots અને CTD Barsનું ઉત્પાદન બંધ છે.",
   "Products: M.S. Ingots, Casting, CTD Bars, C.I. Mould, Billets, TMT Bars. Production of M.S. Ingots and CTD Bars was discontinued in 2017-18.", "Policy A2 C45; Summary C31"),
  ("ગોધરાની રોલિંગ મિલ બંધ છે; તેનો ઘસારો પડતરમાં લીધો નથી.",
   "The rolling mill at Godhra is closed; its depreciation is not taken into cost.", "Summary C32; Control D91"),
  ("કાર્યપત્રકનાં Reco, Proforma A-E, ઉત્પાદનનાં પત્રકો અને List પર 2016-17 લખ્યું છે, પણ આંકડા 2017-18ના જોડાણ સાથે મળે છે.",
   "Reco, Proforma A-E, the product sheets and List in the workings say 2016-17, but the figures agree with the 2017-18 annexure.", "Workings Reco C5, List B4; rule R-YR-01"),
 ]),
 ("K02", "પડતર નીતિ", "Cost accounting policy", [
  ("પદ્ધતિ પ્રક્રિયા પડતર (process costing) છે. રૂપાંતરનો ખર્ચ પહેલાં પ્રક્રિયામાં લઈ જવાય છે, પછી પ્રક્રિયાની અંદર ઉત્પાદન જૂથ પ્રમાણે યોગ્ય આધારે વહેંચાય છે.",
   "The method is process costing. Conversion costs are first traced to process activities, then allocated within each process to product groups on a suitable basis.", "Policy A3 C15"),
  ("કંપની સ્ટીલ સ્ક્રેપ ખરીદે છે અને તેમાંથી બિલેટ કે કાસ્ટિંગ બનાવે છે. કાચા માલનું મૂલ્ય FIFO અને લૅન્ડેડ કૉસ્ટ પર ગણાય છે.",
   "The company buys steel scrap and converts it into billets or castings. Raw material is valued on FIFO at landed cost.", "Policy A3 C19"),
  ("પગાર અને મજૂરી, સ્ટોર્સ અને સ્પેર્સ, રિપેર અને જાળવણી શક્ય ત્યાં ખર્ચ કેન્દ્રને સીધા ઓળખાય છે. બીજા ખર્ચ કારખાના, વહીવટ, વેચાણ-વિતરણ અને નાણાકીય ઉપરી ખર્ચ તરીકે ભેગા થાય છે.",
   "Salaries and wages, stores and spares, repairs and maintenance are identified to cost centres where reasonable. Other expenses are collected as factory, administrative, selling and distribution, and financial overheads.", "Policy A3 C21"),
  ("પાવર જેવી સેવાનો ખર્ચ અંદાજિત વપરાશ પ્રમાણે બીજાં ખર્ચ કેન્દ્રોમાં વહેંચાય છે.",
   "Utility (power) expenses are recovered from other cost centres on the basis of estimated consumption.", "Policy A3 C23"),
  ("ઉત્પાદન ખર્ચ કેન્દ્રનો ખર્ચ તે કેન્દ્રના ઉત્પાદન પ્રમાણે ઉત્પાદનોમાં વહેંચાય છે.",
   "Production cost centre expenses are recovered on products on the basis of production at each centre.", "Policy A3 C25"),
  ("કારખાનાનો ઉપરી ખર્ચ, પાવર વહેંચ્યા પછી, ઉત્પાદન કેન્દ્રોના રૂપાંતર ખર્ચ પ્રમાણે વહેંચાય છે.",
   "Factory overheads are allocated on the basis of conversion cost of production cost centres after allocation of power.", "Policy A3 C29"),
  ("વહીવટી ખર્ચ, આ ખર્ચ ઉમેરતાં પહેલાંની વેચાણની પડતર પ્રમાણે વહેંચાય છે.",
   "Administration overheads are allocated on the basis of cost of sales before allocation of these overheads.", "Policy A3 C31"),
  ("નાણાકીય ખર્ચ વેચાણની પડતર પ્રમાણે વહેંચાય છે. સીધો વેચાણ ખર્ચ વેચાયેલા ઉત્પાદનને અને સામાન્ય વેચાણ ખર્ચ વેચાણની આવક પ્રમાણે વહેંચાય છે.",
   "Financial overheads are charged on the basis of cost of sales. Direct selling expenses go to the products sold; common selling expenses are charged on the basis of sales realisation.", "Policy A3 C33"),
  ("ઘસારો મિલકતના ઉપયોગ પ્રમાણે ઉત્પાદન, વહીવટ કે વેચાણ ખર્ચમાં લેવાય છે.",
   "Depreciation is absorbed as manufacturing, administrative or selling overhead depending on the nature and use of the asset.", "Policy A3 C38"),
  ("સ્ક્રેપ અને બગાડની રકમ વસૂલ થયેલા ભાવ પર ગણીને મુખ્ય ઉત્પાદનની પડતરમાંથી બાદ થાય છે.",
   "Scrap and wastage are valued at realisation value and credited to the cost of the main products.", "Policy A3 C42"),
  ("નાણાકીય હિસાબમાં તૈયાર માલ પડતર અથવા બજાર ભાવ, બેમાંથી ઓછા ભાવે; પડતર હિસાબમાં ચાલુ વર્ષની સરેરાશ પડતરે.",
   "In financial records finished goods are valued at cost or market value, whichever is lower; in cost accounts at the current year's average cost.", "Policy A3 C46"),
  ("આંતર-એકમ વ્યવહાર પડતરે ગણાય છે. સંબંધિત પક્ષના વ્યવહાર Part D5 મુજબ.",
   "Inter-unit transactions are valued at cost for costing. Related party transactions follow Part D5.", "Policy A3 C50, C52"),
  ("અસામાન્ય, એક વખતના અને પડતરમાં ન ગણાતા ખર્ચ પડતરમાં લેવાતા નથી; તે મેળના પત્રકમાં અલગ બતાવાય છે.",
   "Abnormal, non-recurring and non-cost items are not included in costing; they are shown in the reconciliation statement.", "Policy A3 C56"),
  ("પડતરના પત્રક વર્ષના અંતે બને છે, અને નાણાકીય રેકોર્ડની આવક-ખર્ચ તેનો આધાર છે.",
   "Cost statements are prepared at the end of the year, based on incomes and expenses in the financial records.", "Policy A3 C62, C64"),
 ]),
 ("K03", "ખર્ચ કેન્દ્રો", "Cost centres", [
  ("Control પત્રક (Proforma F)નાં ખાનાં: G ગોધરા રોલિંગ મિલ (CTD), H ગોધરા પ્લાન્ટ, I શ્રીજલ (અવાખલ), J નર્મદા (મમસા), K ગોધરા પાવર, L ગોધરા કારખાના ઉપરી ખર્ચ, M વહીવટ, N વેચાણ-વિતરણ, O નાણાકીય ખર્ચ.",
   "Control sheet (Proforma F) columns: G Godhra rolling mill (CTD), H Godhra plant, I Shreejal (Awakhal), J Narmada (Mamsa), K Godhra power, L Godhra factory overheads, M admin, N selling and distribution, O financial.", "Workings Control G4:O6"),
  ("D ખાનું 'Not for Costing': દાન, વાહન વેચવાનું નુકસાન, ઇન્કમ ટૅક્સ, બંધ રોલિંગ મિલનો ઘસારો, P&M સ્ક્રેપ વેચાણ, રકમ પાછી લખેલી, સ્ટોકનો ફેરફાર.",
   "Column D 'Not for costing': donations, loss on sale of vehicles, income tax, depreciation of the closed rolling mill, P&M scrap sales, amount written back, stock change.", "Control D29, D43, D56, D91, D101, D108, D112"),
  ("E ખાનું 'Direct Treatment': કાચો માલ (ગોધરા), એક્સાઇઝ અને ઉત્પાદનનું વેચાણ.",
   "Column E 'Direct treatment': raw material (Godhra), excise and product sales.", "Control E13, E69:E76, E95:E102"),
 ]),
 ("K04", "વહેંચણીના આધાર", "Allocation bases", [
  ("પગાર અને PF: સ્ટાફની સંખ્યા પ્રમાણે. કુલ સ્ટાફ 51.", "Salaries and PF: by staff numbers. Total staff 51.", "Control row 9, 17, 19"),
  ("સ્ટાફ કલ્યાણ અને બોનસ: સ્ટાફ + કામદાર પ્રમાણે. કુલ કામદાર 36.", "Staff welfare and bonus: by staff + workers. Total workers 36.", "Control row 10, 20, 21"),
  ("મમસા (J) માટે PF, કલ્યાણ અને બોનસ પગારના પ્રમાણમાં (J17/F17) વહેંચ્યા છે.", "For Mamsa (J), PF, welfare and bonus are split in the salary ratio (J17/F17).", "Control J19, J20, J21"),
  ("ડિરેક્ટરનો પગાર અને ગ્રૅચ્યુઇટી પૂરા વહીવટમાં.", "Director salary and gratuity go fully to admin.", "Control M18, M22"),
  ("સ્ટોર્સ અને સ્પેર્સ: સ્ટોર્સ વપરાશની ટકાવારી પ્રમાણે. ટકાવારીનો સરવાળો 100.3775% છે.", "Stores and spares: by stores consumption %. The percentages add to 100.3775%.", "Control row 11, 25"),
  ("પાવર: અવાખલ અને મમસાનો પાવર સીધો આપેલો; બાકી ગોધરા પાવર કેન્દ્રમાં. પછી ગોધરા પાવર ટકાવારી પ્રમાણે વહેંચાય છે: ગોધરા પ્લાન્ટ 97.4149%, કારખાના ઉપરી ખર્ચ 2.05%, વહીવટ 0.5351%.",
   "Power: Awakhal and Mamsa power given directly; the balance goes to the Godhra power centre. Godhra power is then split by percentage: Godhra plant 97.4149%, factory overheads 2.05%, admin 0.5351%.", "Control row 26, 120-123"),
  ("કારખાનાનો ઉપરી ખર્ચ પાવર પછી ગોધરા પ્લાન્ટમાં જાય છે (રોલિંગ મિલ શૂન્ય).", "Factory overheads after power go to the Godhra plant (rolling mill is zero).", "Control row 127-128"),
  ("ગોધરાનાં ઉત્પાદનોમાં પગાર, પાવર, સ્ટોર્સ, રિપેર અને ઘસારો ઉત્પાદનના જથ્થા પ્રમાણે વહેંચાય છે. કારખાનાનો ઉપરી ખર્ચ કાચો માલ સહિતના ખર્ચ પ્રમાણે વહેંચાય છે.",
   "Within Godhra, salaries, power, stores, repairs and depreciation are split by production quantity. Factory overhead is split in proportion to cost including raw material.", "Costing H7:N10"),
  ("મમસાનો ખર્ચ બિલેટ અને TMTમાં ઉત્પાદનના પ્રમાણમાં વહેંચાય છે.", "Mamsa costs are split between billets and TMT in proportion to production.", "Costing row 19, 21"),
  ("કાચા માલનો ખર્ચ ગોધરામાં કાસ્ટિંગ અને બિલેટ વચ્ચે વજન પ્રમાણે વહેંચાય છે: કાસ્ટિંગ 1.085, બિલેટ 0.867. મમસામાં બિલેટ 0.979, TMT 1.16.",
   "Raw material cost at Godhra is split between casting and billets by weights: casting 1.085, billets 0.867. At Mamsa: billets 0.979, TMT 1.16.", "Qty. D65:K65, D73:K73"),
 ]),
 ("K05", "જથ્થાનું પત્રક", "Quantity statement", [
  ("કાચા માલનો વપરાશ = શરૂઆતનો સ્ટોક + ખરીદી − કાચા માલનું વેચાણ − અંતિમ સ્ટોક. કુલ 110,829.175 MT.",
   "RM consumed = opening stock + purchases − RM sales − closing stock. Total 110,829.175 MT.", "Qty. rows 11-18"),
  ("ગોધરા વપરાશ 74,507.54 MT, અવાખલ 12,035.48 MT, મમસા 24,286.155 MT.", "Godhra consumption 74,507.54 MT, Awakhal 12,035.48 MT, Mamsa 24,286.155 MT.", "Qty. C18, H18, I18"),
  ("બર્નિંગ લૉસ = વપરાશ − ઉત્પાદન. ગોધરા 2,965.358 MT (3.98%), અવાખલ 368.667 MT (3.06%), મમસા 1,770.15 MT (7.29%).",
   "Burning loss = consumption − production. Godhra 2,965.358 MT (3.98%), Awakhal 368.667 MT (3.06%), Mamsa 1,770.15 MT (7.29%).", "Qty. rows 28-30"),
  ("કુલ ઉત્પાદન 105,725 MT. વેચાણ = ઉત્પાદન + શરૂઆતનો તૈયાર સ્ટોક − અંતિમ તૈયાર સ્ટોક.",
   "Total production 105,725 MT. Sales = production + opening finished stock − closing finished stock.", "Qty. rows 34-40"),
  ("Runners & Risersનું ઉત્પાદન અને વપરાશ આ વર્ષે શૂન્ય છે.", "Runners and risers generation and consumption are nil this year.", "Qty. rows 21-22; Summary C34"),
 ]),
 ("K06", "ઉત્પાદનનાં પત્રકો", "Product statements", [
  ("ઉત્પાદનની પડતર = કાચો માલ + પગાર + પાવર + સ્ટોર્સ + સીધો ખર્ચ + રિપેર + ઘસારો + કારખાનાનો ઉપરી ખર્ચ − વસૂલાત.",
   "Cost of production = raw material + salaries + power + stores + direct expenses + repairs + depreciation + factory overheads − recoveries.", "Costing P7:P21"),
  ("અવાખલ અને મમસાના સીધા ખર્ચમાં પ્લાન્ટનું ભાડું છે; કારખાનાના ઉપરી ખર્ચના ખાનામાં સુરક્ષા ખર્ચ છે.",
   "Direct expenses of Awakhal and Mamsa include plant rent; their factory overhead column holds security expenses.", "Costing K17, K19, N17, N19"),
  ("વેચાયેલા માલની પડતર = ઉત્પાદનની પડતર + શરૂઆતનો સ્ટોક − અંતિમ સ્ટોક. પછી વહીવટ, વેચાણ અને નાણાકીય ખર્ચ ઉમેરીને વેચાણની પડતર.",
   "Cost of goods sold = cost of production + opening stock − closing stock. Admin, selling and finance overheads are then added to get cost of sales.", "Costing rows 31-46"),
  ("અંતિમ સ્ટોકની રકમમાં સૂત્રમાં વધારાની રકમ ઉમેરી છે: ગોધરા બિલેટ 18,90,000; અવાખલ 8,50,000; મમસા બિલેટ 2,00,000; TMT 3,580 × 1,402.05.",
   "Extra amounts are added in the closing stock formulas: Godhra billets 18,90,000; Awakhal 8,50,000; Mamsa billets 2,00,000; TMT 3,580 × 1,402.05.", "Costing J34, J40, J42, J44"),
  ("Proforma B અને C દરેક ઉત્પાદન માટે ઉત્પાદનની પડતર અને વેચાણની પડતર બતાવે છે. Proforma D તૈયાર માલની હેરફેર, Proforma E વેચાણની પડતર અને નફો.",
   "Proforma B and C show cost of production and cost of sales for each product. Proforma D shows finished goods movement, Proforma E cost of sales and margin.", "Workings B&C sheets, Proforma-D, Proforma-E"),
  ("જોડાણ B2 દરેક ઉત્પાદનનું સંક્ષિપ્ત પડતર પત્રક છે, જે કાર્યપત્રકના Costing પત્રકમાંથી આંકડા લે છે. D1 ઉત્પાદન પ્રમાણે નફો બતાવે છે.",
   "Annexure B2 is the abridged cost statement for each product, taking figures from the workings Costing sheet. D1 shows product-wise margin.", "Annexure B2 sheets, D1"),
 ]),
 ("K07", "નફાનો મેળ", "Profit reconciliation", [
  ("પડતર હિસાબ મુજબ નફો ₹2,03,98,617.", "Profit as per cost accounts ₹2,03,98,617.", "Reco E19; Costing S46"),
  ("ઉમેરો: રકમ પાછી લખેલી ₹2,90,508 અને P&M સ્ક્રેપ વેચાણ ₹19,94,075.", "Add: amount written back ₹2,90,508 and P&M scrap sales ₹19,94,075.", "Reco D25, D26"),
  ("બાદ: દાન ₹1,06,800, વાહન વેચવાનું નુકસાન ₹8,54,105, ઇન્કમ ટૅક્સ ₹22,860, બંધ રોલિંગ મિલનો ઘસારો ₹4,01,869.",
   "Less: donations ₹1,06,800, loss on sale of vehicles ₹8,54,105, income tax ₹22,860, rolling mill depreciation ₹4,01,869.", "Reco D33:D37"),
  ("સ્ટોક મૂલ્યાંકનનો તફાવત ₹70,63,560 (નાણાકીય સ્ટોક વધારો ₹6,25,85,077 − પડતર સ્ટોક વધારો ₹5,55,21,517).",
   "Stock valuation difference ₹70,63,560 (finance stock increase ₹6,25,85,077 − costing stock increase ₹5,55,21,517).", "Reco D42:E44"),
  ("નાણાકીય હિસાબ મુજબ નફો ₹2,83,61,126.", "Profit as per financial accounts ₹2,83,61,126.", "Reco E47; Control C114; Annexure D2 D34"),
 ]),
 ("K08", "કંપનીના ઇનપુટ", "Company inputs", [
  ("ટ્રાયલ બેલેન્સ 1 એપ્રિલ 2017થી 31 માર્ચ 2018. કુલ વેચાણ ₹3,19,63,52,564.", "Trial balance 1 April 2017 to 31 March 2018. Total sales ₹3,19,63,52,564.", "TB A6, Sales Accounts"),
  ("સારાંશ પત્રકમાં ઉત્પાદન પ્રમાણે વેચાણ, એક્સાઇઝ, VAT, અને અવાખલ તથા મમસાના કાચા માલનો વપરાશ છે.",
   "The summary sheet has product-wise sales, excise, VAT, and RM consumption of Awakhal and Mamsa.", "Summary rows 7-27"),
  ("ગોધરાનું બિલેટ વેચાણ ખાતું બે વાર આપ્યું છે; બંને સરખાં છે.", "The Godhra billet sales ledger was supplied twice; both are identical.", "Files 06 and 07; rule R-IN-04"),
  ("ભેગું બિલેટ ખાતું = ગોધરા + અવાખલ + નામ વગરનું ખાતું, જેમાં Kothi Steel Ltd (Mamsa)નું 38.055 MT આંતર-એકમ વેચાણ એક જ વાર છે.",
   "Combined billet ledger = Godhra + Awakhal + unnamed ledger, with the 38.055 MT inter-unit sale to Kothi Steel Ltd (Mamsa) counted once.", "Files 08, 09, 10; rule R-IN-05"),
  ("જથ્થા, સ્ટાફની સંખ્યા, ટકાવારી અને શરૂઆતના સ્ટોકની રકમ ફક્ત કાર્યપત્રકમાં છે, આઠ ઇનપુટ ફાઇલમાં નથી.",
   "Quantities, staff numbers, percentages and opening stock values are only in the workings, not in the eight input files.", "Workings Qty., Control, Costing"),
 ]),
 ("K09", "તફાવત અને તપાસવાની બાબતો", "Differences and review points", [
  ("શરૂઆતનો તૈયાર સ્ટોક 467.7 MT અને ટૅક્સ ઑડિટમાં 468 MT; વેચાણ માટે કાઢેલો જથ્થો 104,299.7 MT અને 104,300 MT. તફાવત 0.3 MT.",
   "Opening finished stock 467.7 MT vs tax audit 468 MT; issued for sales 104,299.7 MT vs 104,300 MT. Difference 0.3 MT.", "Costing G49:K50; Annexure B1 I55:I57"),
  ("ગોધરા બિલેટ ખાતાનો જથ્થો 71,280.5 MT, સારાંશમાં 71,278.965 MT, પડતરમાં વેચાણ 71,217.325 MT. સારાંશ અને પડતર વચ્ચે 61.64 MT.",
   "Godhra billet ledger quantity 71,280.5 MT, summary 71,278.965 MT, costing sold 71,217.325 MT. Difference between summary and costing is 61.64 MT.", "Qty. H38, H41"),
  ("TMT ખાતાનો જથ્થો 18,545.34 MT, પડતરમાં વેચાણ 18,617.94 MT. તફાવત 72.6 MT.", "TMT ledger quantity 18,545.34 MT, costing sold 18,617.94 MT. Difference 72.6 MT.", "TMT ledger; Costing K44"),
  ("બોનસ: ટ્રાયલ બેલેન્સ ₹5,53,250, Control ₹5,53,350, તફાવત ₹100.", "Bonus: trial balance ₹5,53,250, Control ₹5,53,350, difference ₹100.", "TB BONUS; Control C21"),
  ("પ્રોફેશનલ ટૅક્સ: ટ્રાયલ બેલેન્સની બાકી ₹100, ઉધાર બાજુ ₹2,500 = Control. દંડ: VAT દંડ ₹15,500 + GST ફી ₹4,400 = Control ₹19,900.",
   "Professional tax: trial balance closing ₹100, debit side ₹2,500 = Control. Penalty: VAT penalty ₹15,500 + GST fees ₹4,400 = Control ₹19,900.", "TB; Control C49, C50"),
  ("ગોધરાની સ્થાપિત ક્ષમતા કાર્યપત્રકમાં 66,000 MT, જોડાણમાં 2017-18 માટે 80,000 MT.", "Godhra installed capacity is 66,000 MT in the workings and 80,000 MT for 2017-18 in the annexure.", "Billets-G E19; Annexure B1 A51"),
 ]),
]

IND = [
 ("I01", "સ્ટીલમાં પ્રક્રિયા પડતર", "Process costing in steel", [
  ("આ કંપનીમાં કાચો માલ સ્ટીલ સ્ક્રેપ છે, જે બિલેટ કે કાસ્ટિંગમાં ફેરવાય છે. મમસામાં બિલેટમાંથી TMT બને છે.",
   "In this company the raw material is steel scrap, converted into billets or castings. At Mamsa, TMT is made from billets.", "Policy A3 C19; Qty. J34 formula", "company"),
  ("સામાન્ય જ્ઞાન: પ્રક્રિયા પડતરમાં દરેક પ્રક્રિયાની પડતર અલગ ભેગી થાય છે અને આગળની પ્રક્રિયામાં જાય છે.",
   "General knowledge: in process costing each process collects its own cost and passes it to the next process.", "Earlier general costing KB C05.3", "general"),
 ]),
 ("I02", "બર્નિંગ લૉસ અને ઉપજ", "Burning loss and yield", [
  ("કાર્યપત્રક બર્નિંગ લૉસ = કાચા માલનો વપરાશ − ઉત્પાદન ગણે છે, અને તેને વપરાશની ટકાવારીમાં બતાવે છે.",
   "The workings compute burning loss = raw material consumed − production, and show it as a percentage of consumption.", "Qty. rows 28-30", "company"),
  ("સામાન્ય જ્ઞાન: પ્રક્રિયામાં સામાન્ય નુકસાન સારા ઉત્પાદનની પડતરમાં ભળે છે; અસામાન્ય નુકસાન અલગ બતાવાય છે. આ કંપનીએ નુકસાનને સામાન્ય કે અસામાન્ય એમ વહેંચ્યું નથી.",
   "General knowledge: normal process loss is absorbed by good production; abnormal loss is shown separately. This company has not split its loss into normal and abnormal.", "Earlier general costing KB C05.3", "general"),
 ]),
 ("I03", "પાવર અને સેવા કેન્દ્ર", "Power and service centre", [
  ("પાવર સેવા કેન્દ્ર છે. તેનો ખર્ચ અંદાજિત વપરાશ પ્રમાણે વહેંચાય છે.", "Power is a service cost centre. Its cost is allocated on estimated consumption.", "Policy A3 C12, C23", "company"),
  ("પાવરના યુનિટ ઉત્પાદન પ્રમાણે ગણ્યા છે: ગોધરા ₹5.04 પ્રતિ યુનિટ, મમસા (4.7 + 7.76)/2.", "Power units are derived per product: Godhra ₹5.04 per unit, Mamsa (4.7 + 7.76)/2.", "Costing rows 53-60", "company"),
 ]),
 ("I04", "સહ-ઉત્પાદન અને વજન", "Co-products and weights", [
  ("ગોધરામાં એક જ કાચા માલમાંથી કાસ્ટિંગ અને બિલેટ બને છે. કાચા માલનો ખર્ચ વજન પ્રમાણે વહેંચાય છે, જે વેચાણના ભાવ સાથે જોડાયેલું છે.",
   "At Godhra, casting and billets come from the same raw material. Raw material cost is split by weights linked to sales realisation.", "Qty. B65", "company"),
  ("નીતિ કહે છે કે સ્ક્રેપની રકમ મુખ્ય ઉત્પાદનની પડતરમાંથી બાદ થાય છે; આ વર્ષે runners & risers શૂન્ય છે.",
   "The policy says scrap value is credited to the main products; runners and risers are nil this year.", "Policy A3 C42; Summary C34", "company"),
 ]),
 ("I05", "પડતર પત્રકનો સામાન્ય ક્રમ", "General cost sheet order", [
  ("સામાન્ય ક્રમ: કાચો માલ + મજૂરી + સીધો ખર્ચ = પ્રાથમિક પડતર; + કારખાનાનો ઉપરી ખર્ચ = ઉત્પાદનની પડતર; ± તૈયાર સ્ટોક = વેચાયેલા માલની પડતર; + વહીવટ અને વેચાણ ખર્ચ = વેચાણની પડતર; વેચાણ − પડતર = નફો.",
   "General order: material + labour + direct expenses = prime cost; + factory overhead = cost of production; ± finished stock = cost of goods sold; + admin and selling = cost of sales; sales − cost = profit.", "Earlier costing plan cma_india_costing.md section 1.1", "general"),
  ("આ કંપનીના પત્રકમાં નાણાકીય ખર્ચ પણ વેચાણની પડતરમાં ઉમેરાય છે.", "In this company's statement, financial overhead is also added to cost of sales.", "Costing O31:O46", "company"),
 ]),
 ("I06", "પડતર અને નાણાકીય નફાનો મેળ", "Cost and financial profit reconciliation", [
  ("સામાન્ય જ્ઞાન: એક હિસાબમાં લીધેલો અને બીજામાં ન લીધેલો ખર્ચ કે આવક, અને સ્ટોક મૂલ્યાંકનનો તફાવત મેળમાં બતાવાય છે.",
   "General knowledge: items taken in one set of accounts but not the other, and stock valuation differences, are shown in the reconciliation.", "Earlier costing plan cma_india_costing.md section 1.1", "general"),
  ("આ કંપનીમાં સ્ટોકનો તફાવત એટલા માટે છે કે નાણાકીય હિસાબમાં તૈયાર માલ પડતર કે બજાર ભાવ, જે ઓછું હોય તે, અને પડતર હિસાબમાં ચાલુ વર્ષની સરેરાશ પડતર.",
   "In this company the stock difference arises because financial accounts value finished goods at cost or market, whichever is lower, while cost accounts use current year average cost.", "Policy A3 C46; Reco rows 40-44", "company"),
 ]),
 ("I07", "દરખાસ્તો", "Proposals", [
  ("દરખાસ્ત: દર વર્ષે જથ્થા, સ્ટાફની સંખ્યા અને વહેંચણીની ટકાવારી અલગ ઇનપુટ ફાઇલમાં લેવી, જેથી agent કાર્યપત્રક વગર પડતર બનાવી શકે.",
   "Proposal: collect quantities, staff numbers and allocation percentages each year in separate input files, so the agent can build costing without the workings.", "Proposal, not from company files", "proposal"),
  ("દરખાસ્ત: 61.64 MT, અંતિમ સ્ટોકમાં ઉમેરેલી રકમ અને 0.3 MTના તફાવતની સમજૂતી knowledge baseમાં નોંધ તરીકે ઉમેરવી.",
   "Proposal: add the explanation of 61.64 MT, the closing stock additions and the 0.3 MT difference as notes in the knowledge base.", "Proposal, not from company files", "proposal"),
 ]),
]


def kb_md(lang, entries, title, intro):
    L = [f"# {title}", "", intro, ""]
    tags_gu = {"company": "[કંપનીની ફાઇલ]", "general": "[સામાન્ય જ્ઞાન]", "proposal": "[દરખાસ્ત]"}
    tags_en = {"company": "[company file]", "general": "[general knowledge]", "proposal": "[proposal]"}
    for e in entries:
        L.append(f"## {e[0]}. {e[1] if lang == 'gu' else e[2]}")
        L.append("")
        for f in e[3]:
            txt = f[0] if lang == "gu" else f[1]
            tag = ""
            if len(f) > 3:
                tag = (tags_gu if lang == "gu" else tags_en)[f[3]] + " "
            L.append(f"- {tag}{txt} ({'સ્ત્રોત' if lang == 'gu' else 'source'}: {f[2]})")
        L.append("")
    return "\n".join(L)


def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(text)


rules = list(csv.DictReader(open(os.path.join(OUT, "07_rule_results.csv"), encoding="utf-8")))

kb_gu = kb_md("gu", KB, "Kothi Steel Limited - પડતરનો knowledge base (મુસદ્દો)",
              "કંપનીની ત્રણ પડતર ફાઇલો અને આઠ ઇનપુટ ફાઇલોમાંથી કાઢેલું જ્ઞાન. દરેક હકીકત સાથે સ્ત્રોત છે. CMAએ મંજૂર કર્યું નથી.")
kb_en = kb_md("en", KB, "Kothi Steel Limited - costing knowledge base (draft)",
              "Knowledge taken from the company's three costing files and eight input files. Each fact has its source. Not approved by a CMA.")
ind_gu = kb_md("gu", IND, "સ્ટીલ ઉદ્યોગનો પડતર knowledge base (મુસદ્દો)",
               "આ કંપનીની નીતિ અને પત્રકોથી ટેકો મળતું સ્ટીલ, બિલેટ, કાસ્ટિંગ અને TMTનું પ્રક્રિયા પડતરનું જ્ઞાન, અને જ્યાં લાગુ પડે ત્યાં અગાઉનું સામાન્ય CMA પડતર જ્ઞાન. ઉદ્યોગના નિયમો ઉપજાવ્યા નથી.")
ind_en = kb_md("en", IND, "Steel industry costing knowledge base (draft)",
               "Steel, billet, casting and TMT process-costing knowledge supported by this company's policy and statements, plus the earlier general CMA costing knowledge where it applies. No industry rules were invented.")
for lang, kb, ind in [("gu", kb_gu, ind_gu), ("en", kb_en, ind_en)]:
    w(os.path.join(ROOT, "knowledge_base", lang, f"knowledge_base_{lang}.md"), kb)
    w(os.path.join(ROOT, "industry_knowledge_base", lang, f"industry_knowledge_base_{lang}.md"), ind)
with open(os.path.join(ROOT, "knowledge_base", "facts.jsonl"), "w", encoding="utf-8") as f:
    for e in KB:
        for i, x in enumerate(e[3], 1):
            f.write(json.dumps({"id": f"{e[0]}.{i}", "gu": x[0], "en": x[1], "source": x[2], "status": "draft"}, ensure_ascii=False) + "\n")
with open(os.path.join(ROOT, "industry_knowledge_base", "facts.jsonl"), "w", encoding="utf-8") as f:
    for e in IND:
        for i, x in enumerate(e[3], 1):
            f.write(json.dumps({"id": f"{e[0]}.{i}", "gu": x[0], "en": x[1], "source": x[2], "kind": x[3], "status": "draft"}, ensure_ascii=False) + "\n")

for lang in ["gu", "en"]:
    L = ["# " + ("નિયમોની યાદી અને પરિણામ (મુસદ્દો)" if lang == "gu" else "Rule catalogue and results (draft)"), ""]
    L.append("| " + " | ".join(["નિયમ", "જૂથ", "સ્થિતિ", "તપાસ", "સ્ત્રોત"] if lang == "gu" else ["Rule", "Group", "Status", "Check", "Source"]) + " |")
    L.append("|---|---|---|---|---|")
    for r in rules:
        chk = r["check_gu"] if lang == "gu" else r["check_en"]
        L.append(f"| {r['id']} | {r['group']} | {r['status']} | {chk.replace('|', '/')} | {r['source'].replace('|', '/')} |")
    w(os.path.join(ROOT, "rule_engine", f"rules_{lang}.md"), "\n".join(L) + "\n")
with open(os.path.join(ROOT, "rule_engine", "rules.json"), "w", encoding="utf-8") as f:
    json.dump([{k: r[k] for k in ["id", "group", "check_en", "check_gu", "source"]} for r in rules], f, ensure_ascii=False, indent=1)

spec_en = """# Specialist costing agent - specification (draft)

## Purpose
Prepare draft process costing for Kothi Steel Limited (steel billets, castings, TMT) from the company inputs, check it with the rule engine, compare it with the company's own costing sheets, reconcile cost profit with financial profit, and give the CMA a review list.

## What it does
1. Reads the files in data/company_source/ (read only) and records their SHA-256.
2. Reads sales ledgers, trial balance and the summary sheet.
3. Reads quantities and allocation bases from the company workings, because they are not in the eight input files.
4. Rebuilds the cost-centre allocation (Control / Proforma F), including power and factory overhead allocation.
5. Rebuilds product costing: raw material by weight, conversion cost by production, finished stock at current year average cost, admin, selling and finance overheads.
6. Compares every rebuilt value with the company's Costing and Control sheets.
7. Rebuilds the reconciliation.
8. Runs the rule engine and writes the draft report and CMA review list in Gujarati and English.

## What it must not do
- It does not sign, approve, file or send anything.
- It does not change the source files.
- It does not hide mismatches. Every FAIL and REVIEW stays in the review list.
- It does not decide accounting treatment. The CMA decides.

## Run

    python3 agent/costing_agent.py
    python3 agent/costing_agent.py --data <folder> --out <folder>

## Outputs (outputs/)
01 sales ledger summary, 02 trial balance vs Control, 03 rebuilt cost-centre allocation, 04 rebuilt product costing, 05 comparison with company costing, 06 reconciliation, 07 rule results, 08 result JSON, 09 draft report (gu, en), 10 CMA review list (gu, en).

## Knowledge used
- knowledge_base/ company costing knowledge.
- industry_knowledge_base/ steel process-costing knowledge.
- rule_engine/ rules with ids, sources and results.

## Limit
The rebuild starts from the P&L column of the company Control sheet and the allocation bases. Raw material valuation (FIFO, landed cost), depreciation and quantities cannot be rebuilt from the eight input files alone, because those inputs were not supplied.
"""
spec_gu = """# Specialist costing agent - વિગત (મુસદ્દો)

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
"""
w(os.path.join(ROOT, "agent", "AGENT_SPEC_en.md"), spec_en)
w(os.path.join(ROOT, "agent", "AGENT_SPEC_gu.md"), spec_gu)


def combined(lang):
    rep = open(os.path.join(OUT, f"09_draft_report_{lang}.md"), encoding="utf-8").read()
    rev = open(os.path.join(OUT, f"10_cma_review_list_{lang}.md"), encoding="utf-8").read()
    kb = kb_gu if lang == "gu" else kb_en
    ind = ind_gu if lang == "gu" else ind_en
    spec = spec_gu if lang == "gu" else spec_en
    rules_md = open(os.path.join(ROOT, "rule_engine", f"rules_{lang}.md"), encoding="utf-8").read()
    if lang == "gu":
        head = """# Kothi Steel Limited - પડતરની આખી સિસ્ટમ (CMAની તપાસ માટે મુસદ્દો)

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
"""
    else:
        head = """# Kothi Steel Limited - complete costing system (DRAFT FOR CMA REVIEW)

This file has five parts: the specialist costing agent, the knowledge base, the industry knowledge base, the rule engine, and the end-to-end run result.

Folder: /workspace/kothi-steel-costing-system/

- agent/ agent specification and runnable program costing_agent.py
- knowledge_base/ company costing knowledge
- industry_knowledge_base/ steel industry costing knowledge
- rule_engine/ rules and results
- data/company_source/ original company files (confidential company data)
- outputs/ results of the run

The company data is confidential. Before putting anything in a public repository, decide whether data/company_source/ and the outputs derived from it should be included.

Nothing was pushed to GitHub, no email was sent, and no company data was uploaded anywhere.
"""
    return "\n\n".join([head, spec, kb, ind, rules_md, rep, rev]) + "\n"


for lang in ["gu", "en"]:
    t = combined(lang)
    w(os.path.join(ROOT, f"kothi_costing_system_{lang}.md"), t)
    w(os.path.join(ROOT, f"kothi_costing_system_{lang}.txt"), t)
print("built docs")
