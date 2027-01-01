# નિયમોની યાદી અને પરિણામ (મુસદ્દો) - એચ.કે. ઇસ્પાત પ્રાઇવેટ લિમિટેડ, ગોધરા

CMAની તપાસ માટેનો મુસદ્દો. વર્ષ નક્કી થયું નથી (REVIEW H-YR-01).

| નિયમ | વ્યાપ | જૂથ | સ્થિતિ | તપાસ | સ્ત્રોત |
|---|---|---|---|---|---|
| R-IN-01 | general | inputs | PASS | મેપિંગમાં નામ આપેલી બધી 13 સ્ત્રોત ફાઇલ હાજર છે અને વાંચી શકાય છે | data/company_source/ |
| R-IN-04 | company | inputs | PASS | સ્ત્રોત ફાઇલની નકલ બદલાઈ નથી (SHA256SUMS) | data/company_source/SHA256SUMS |
| R-IN-02 | general | inputs | INFO | ટ્રાયલ બેલેન્સ: કુલ ઉધાર કુલ જમા જેટલી છે | supplied files |
| R-IN-03-sales_gst_register | general | inputs | PASS | 05_input_sales_gst_register.xlsx: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ) | 05_input_sales_gst_register.xlsx 'Sales -GST Register' |
| R-IN-03-rm_purchase_gst | general | inputs | PASS | 06_input_raw_material_purchase_gst_18.xlsx: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ) | 06_input_raw_material_purchase_gst_18.xlsx 'Sheet1' |
| R-IN-03-sales_gst_ledger | general | inputs | PASS | 07_input_sales_gst_18_ledger.xlsx: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ) | 07_input_sales_gst_18_ledger.xlsx 'Sales - GST - 18%' |
| R-IN-03-sales_interstate | general | inputs | PASS | 09_input_sales_inter_state_18.xlsx: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ) | 09_input_sales_inter_state_18.xlsx 'Sales ( Inter State ) - 18%' |
| R-IN-03-purchase_register | general | inputs | PASS | 10_input_purchase_register.xlsx: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ) | 10_input_purchase_register.xlsx 'Purchase Register' |
| R-IN-03-sales_4pct | general | inputs | PASS | 11_input_sales_4pct.xlsx: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ) | 11_input_sales_4pct.xlsx 'Sales @ 4%' |
| R-IN-03-rm_purchase_apr_jun | general | inputs | PASS | 12_input_raw_material_purchase_apr_jun.xlsx: લીટીઓનો સરવાળો તેના Grand Total જેટલો છે (જથ્થો અને કુલ રકમ) | 12_input_raw_material_purchase_apr_jun.xlsx 'RAW MATERAIL (Purchase)' |
| R-QTY-01-RM | general | quantities | PASS | કાચા માલની ખરીદી: એપ્રિલ-જૂન ખાતું + GST ખાતાનો જથ્થો = Qty C8 | 12_input_raw_material_purchase_apr_jun.xlsx, 06_input_raw_material_purchase_gst_18.xlsx, Qty!C8 |
| R-TB-RM | general | inputs | PASS | કાચા માલની ખરીદીની રકમ: એપ્રિલ-જૂન ખાતું + GST ખાતું = Control C11 | input ledgers, Control!C11 |
| R-TB-RM-PR | general | inputs | PASS | Purchase Registerની નોંધ H3314 (કાચો માલ એપ્રિલ-જૂન + GST) = Control C11 | 10_input_purchase_register.xlsx H3314, Control!C11 |
| R-QTY-01-STOCK | general | quantities | PASS | સ્ટોક સારાંશમાં કાચા માલની આવકનો જથ્થો = Qty C8 ખરીદી | 08_input_stock_summary.xlsx E32, Qty!C8 |
| R-QTY-02 | general | quantities | PASS | વપરાયેલો કાચો માલ = શરૂઆત + ખરીદી - પરત - અંતિમ સ્ટોક (Qty C16) | Qty!C6:C16 |
| R-QTY-03 | general | quantities | PASS | સ્ટોક સારાંશમાં કાચા માલની જાવકનો જથ્થો = Qty C16 વપરાશ | 08_input_stock_summary.xlsx H32, Qty!C16 |
| R-QTY-05-BURN | general | quantities | PASS | બર્નિંગ લૉસ (વપરાશ - ચોખ્ખું ઉત્પાદન) ઋણ નથી | Qty!C16:C21 |
| R-QTY-06-tmt_6 | general | quantities | PASS | TMT Bars 6 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 41 |
| R-QTY-06-tmt_8 | general | quantities | PASS | TMT Bars 8 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 42 |
| R-QTY-06-tmt_10 | general | quantities | PASS | TMT Bars 10 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 43 |
| R-QTY-06-tmt_12 | general | quantities | PASS | TMT Bars 12 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 44 |
| R-QTY-06-tmt_16 | general | quantities | PASS | TMT Bars 16 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 45 |
| R-QTY-06-tmt_20 | general | quantities | PASS | TMT Bars 20 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 46 |
| R-QTY-06-tmt_25 | general | quantities | PASS | TMT Bars 25 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 47 |
| R-QTY-06-tmt_28 | general | quantities | PASS | TMT Bars 28 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 48 |
| R-QTY-06-tmt_32 | general | quantities | PASS | TMT Bars 32 MM: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 49 |
| R-QTY-06-round | general | quantities | PASS | Round Bar: ઉત્પાદન + શરૂઆતનો સ્ટોક - અંતિમ સ્ટોક = વેચાયેલો જથ્થો | Qty row 50 |
| R-QTY-07 | company | quantities | REVIEW | Qty C34 'Check to be zero' (71,246 - ભંગારનું વેચાણ - તૈયાર માલનું વેચાણ) શૂન્ય છે | Qty!C34 |
| R-STK-tmt_6 | company | quantities | PASS | TMT Bars 6 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 23, Qty row 41 |
| R-STK-tmt_8 | company | quantities | REVIEW | TMT Bars 8 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 24, Qty row 42 |
| R-STK-tmt_10 | company | quantities | PASS | TMT Bars 10 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 17, Qty row 43 |
| R-STK-tmt_12 | company | quantities | REVIEW | TMT Bars 12 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 18, Qty row 44 |
| R-STK-tmt_16 | company | quantities | PASS | TMT Bars 16 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 19, Qty row 45 |
| R-STK-tmt_20 | company | quantities | PASS | TMT Bars 20 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 20, Qty row 46 |
| R-STK-tmt_25 | company | quantities | REVIEW | TMT Bars 25 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 21, Qty row 47 |
| R-STK-tmt_28 | company | quantities | REVIEW | TMT Bars 28 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 15, Qty row 48 |
| R-STK-tmt_32 | company | quantities | PASS | TMT Bars 32 MM: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 22, Qty row 49 |
| R-STK-round | company | quantities | PASS | Round Bar: સ્ટોક સારાંશનો જથ્થો Qty પત્રક સાથે મળે છે | 08_input_stock_summary.xlsx row 14, Qty row 50 |
| R-STK-FG-OPEN | company | quantities | PASS | સ્ટોક સારાંશનો તૈયાર માલનો શરૂઆતનો સ્ટોક + Kay 2નો શરૂઆતનો સ્ટોક = Qty C27 | Stock Summary B13, B25; Qty!C27 |
| R-STK-FG-PROD | company | quantities | REVIEW | સ્ટોક સારાંશમાં તૈયાર માલની આવક = Qty C25 તૈયાર માલનું ઉત્પાદન | Stock Summary E13; Qty!C25 |
| R-SAL-04 | general | sales | REVIEW | input ખાતાંનું ચોખ્ખું વેચાણ (Sales @ 4% Excise-Sales + GST રજિસ્ટર સ્થાનિક + આંતરરાજ્ય) = તૈયાર માલ અને ભંગારનું ચોખ્ખું વેચાણ (Qty J61) | 11_input_sales_4pct.xlsx, 05_input_sales_gst_register.xlsx, Qty!J61 |
| R-SAL-03-INTERSTATE | general | sales | PASS | આંતરરાજ્ય વેચાણ ખાતું = Sales GST Registerનું આંતરરાજ્ય ખાનું | 09 and 05 |
| R-SAL-03-GSTLEDGER | general | sales | PASS | Sales GST 18% ખાતું, 'Sales -GST' વાઉચર = Sales GST Registerનું સ્થાનિક વેચાણ ખાનું | 07 and 05 |
| R-SAL-03-TRADING | general | sales | REVIEW | input ખાતાંનું ટ્રેડિંગ વેચાણ (એક્સાઇઝ બાદ) = Controlનું ટ્રેડિંગ વેચાણ C116 બાદ ટ્રેડિંગ એક્સાઇઝ C29 | 11, 07, Control C116, C29 |
| R-SAL-01-QTY | general | sales | REVIEW | input ખાતાંનો વેચાણ જથ્થો (Sales @ 4% Excise-Sales + Sales GST Register) = તૈયાર માલ + ભંગારનો વેચાણ જથ્થો | 11, 05, Qty C33, D33 |
| R-SAL-01-STOCK | general | sales | PASS | સ્ટોક સારાંશમાં તૈયાર માલની જાવકની રકમ = Qty H51 સ્ટોક સારાંશ પ્રમાણે વેચાણ | Stock Summary J13; Qty H51 |
| R-ALC-01 | general | allocation | PASS | ફરી કરેલી Control વહેંચણી કંપનીના Control પત્રક સાથે મળે છે (D થી K ખાનાં) | Control |
| R-ALC-02 | general | allocation | PASS | Controlનું તપાસ ખાનું L દરેક લીટીમાં શૂન્ય છે | Control column L |
| R-ALC-03 | general | allocation | PASS | પાવર વહેંચણીના હિસ્સા 95% + 4% + 1%નો સરવાળો 100% છે | Control F131, G131, I131 |
| R-ALC-04 | general | allocation | PASS | ફરી ગણેલા ખર્ચના કુલ આંકડા (સારાંશ C154:C174) Controlના સારાંશ સાથે મળે છે | Control C154:C174 |
| R-ALC-05 | general | allocation | PASS | પગાર અને વેતનની વહેંચણી 82% ઉત્પાદન, 12% પ્લાન્ટ ઉપરી ખર્ચ, 6% વહીવટી | Control F49, G49, I49 |
| R-ALC-06 | general | allocation | PASS | આવક માલનું ભાડું: ટ્રેડિંગ ભાગ D26 + ઉત્પાદન ભાગ F26 = C26 | Control C26, D26, F26 |
| R-ALC-07 | company | allocation | REVIEW | આવકવેરા પરનું વ્યાજ પડતરમાંથી બાકાત છે | Control C59, D59, K59; Reco D26 |
| R-PRD-01 | general | products | PASS | ફરી ગણેલી સાઇઝ પ્રમાણેની પડતર કંપનીના Costing પત્રક સાથે મળે છે | Costing |
| R-PRD-02 | general | products | PASS | કુલ ઉત્પાદન પડતર = Costing T19 તપાસ | Costing T19 |
| R-PRD-03 | general | products | PASS | કુલ નફો = Costing S39 તપાસ | Costing S39 |
| R-PRD-04 | company | products | PASS | સાઇઝ પ્રમાણેના ચોખ્ખા વેચાણનો સરવાળો = તૈયાર માલનું ચોખ્ખું વેચાણ (Qty J59) | Qty I41:I50, J59 |
| R-PRD-05 | company | products | REVIEW | Costing I22ની અંતિમ સ્ટોક ગોઠવણની સમજૂતી છે | Costing I22; Purchase Register I3311, H3315 |
| R-PRD-06 | company | products | REVIEW | વેચાણ અને વિતરણ ઉપરી ખર્ચનો આધાર પડતર હિસાબી પૉલિસી સાથે મળે છે | Policy A3 C33; Costing M26 formula; Control C173 |
| R-REC-01 | general | reconciliation | PASS | ફરી ગણેલો નાણાકીય નફો = Control C126 કર પહેલાંનો નફો | Control C126 |
| R-REC-02 | company | reconciliation | PASS | ફરી ગણેલો પડતર નફો = Reco E13 પડતર નફો | Reco E13 |
| R-REC-03 | general | reconciliation | PASS | ફરી ગણેલો નાણાકીય નફો = Reco E40 નાણાકીય નફો | Reco E40 |
| R-REC-04 | company | reconciliation | PASS | Reco તપાસ F43 (Controlનો નફો - મેળવેલો નફો) શૂન્ય છે | Reco F43 |
| R-REC-05 | company | reconciliation | REVIEW | Control C128 (લખેલ 26,319,085 - C126) શૂન્ય છે | Control C128 |
| R-ANX-D1 | company | annexure | PASS | જોડાણ D1નો કુલ નફો = ફરી ગણેલો પડતર નફો | Annexure D1 E17 |
| R-ANX-D1-TMT | company | annexure | PASS | જોડાણ D1 TMT Bars નફો = ફરી ગણેલો TMT નફો | Annexure D1 E14 |
| R-ANX-D1-ROUND | company | annexure | PASS | જોડાણ D1 Round Bar નફો = ફરી ગણેલો Round Bar નફો | Annexure D1 E15 |
| R-ANX-D2 | company | annexure | PASS | જોડાણ D2 નાણાકીય નફો = ફરી ગણેલો નાણાકીય નફો | Annexure D2 D36 |
| R-ANX-B2-TMT | company | annexure | PASS | જોડાણ B2 TMT પડતર પત્રક ફરી ગણેલી પડતર સાથે મળે છે | Annexure B2 tmt |
| R-ANX-B2-ROUND | company | annexure | PASS | જોડાણ B2 ROUND પડતર પત્રક ફરી ગણેલી પડતર સાથે મળે છે | Annexure B2 round |
| R-ANX-B1-EXCISE | company | annexure | REVIEW | B1 એક્સાઇઝ રેકોર્ડ પ્રમાણેનું ઉત્પાદન ખરેખર ઉત્પાદન સાથે મળે છે | Annexure B1 D28, E28, D23, E23 |
| R-ANX-B1-AR | company | annexure | REVIEW | B1 વાર્ષિક અહેવાલ પ્રમાણેનો જથ્થો પડતર ઑડિટ અહેવાલના જથ્થા સાથે મળે છે | Annexure B1 L40:O43 |
| R-ANX-PROFORMA | company | annexure | REVIEW | 'TMT Bars' લખેલ Proforma B/C ફક્ત TMT Barsનું છે | Proforma-B,C D12, E26 |
| R-ANX-PARTC | company | annexure | INFO | જોડાણના Part C પત્રકમાં ભૂલનાં ખાનાં નથી | Annexure C1, Part C (2), Part C (2A,B,C) |
| H-YR-01 | company | year | REVIEW | આપેલી ફાઇલોમાં વર્ષનાં લખાણ એકસરખાં છે | 07c_year_labels.csv |
| H-INFO-01 | company | inputs | INFO | ગણતરીમાં વપરાયેલા input | supplied files |
| H-INFO-02 | company | policy | INFO | કાચો માલ અને સંબંધિત પક્ષ | Policy A3 C19; Annexure D5 |
| H-INFO-03 | company | annexure | INFO | જોડાણ D5 સંબંધિત પક્ષની ખરીદીની રકમ અને ખરીદી ખાતાં | Annexure D5 I9 |
