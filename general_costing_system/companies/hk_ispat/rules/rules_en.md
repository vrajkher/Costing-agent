# Rule catalogue and results (draft) - HK Ispat Private Limited, Godhra

Draft for CMA review. Year not settled (REVIEW H-YR-01).

| Rule | Scope | Group | Status | Check | Source |
|---|---|---|---|---|---|
| R-IN-01 | general | inputs | PASS | All 13 source files named in the mapping are present and readable | data/company_source/ |
| R-IN-04 | company | inputs | PASS | Source file copies are unchanged (SHA256SUMS) | data/company_source/SHA256SUMS |
| R-IN-02 | general | inputs | INFO | Trial balance: total debit equals total credit | supplied files |
| R-IN-03-sales_gst_register | general | inputs | PASS | 05_input_sales_gst_register.xlsx: sum of lines equals its Grand Total (quantity and gross total) | 05_input_sales_gst_register.xlsx 'Sales -GST Register' |
| R-IN-03-rm_purchase_gst | general | inputs | PASS | 06_input_raw_material_purchase_gst_18.xlsx: sum of lines equals its Grand Total (quantity and gross total) | 06_input_raw_material_purchase_gst_18.xlsx 'Sheet1' |
| R-IN-03-sales_gst_ledger | general | inputs | PASS | 07_input_sales_gst_18_ledger.xlsx: sum of lines equals its Grand Total (quantity and gross total) | 07_input_sales_gst_18_ledger.xlsx 'Sales - GST - 18%' |
| R-IN-03-sales_interstate | general | inputs | PASS | 09_input_sales_inter_state_18.xlsx: sum of lines equals its Grand Total (quantity and gross total) | 09_input_sales_inter_state_18.xlsx 'Sales ( Inter State ) - 18%' |
| R-IN-03-purchase_register | general | inputs | PASS | 10_input_purchase_register.xlsx: sum of lines equals its Grand Total (quantity and gross total) | 10_input_purchase_register.xlsx 'Purchase Register' |
| R-IN-03-sales_4pct | general | inputs | PASS | 11_input_sales_4pct.xlsx: sum of lines equals its Grand Total (quantity and gross total) | 11_input_sales_4pct.xlsx 'Sales @ 4%' |
| R-IN-03-rm_purchase_apr_jun | general | inputs | PASS | 12_input_raw_material_purchase_apr_jun.xlsx: sum of lines equals its Grand Total (quantity and gross total) | 12_input_raw_material_purchase_apr_jun.xlsx 'RAW MATERAIL (Purchase)' |
| R-QTY-01-RM | general | quantities | PASS | Raw material purchases: Apr-Jun ledger + GST ledger quantity = Qty C8 | 12_input_raw_material_purchase_apr_jun.xlsx, 06_input_raw_material_purchase_gst_18.xlsx, Qty!C8 |
| R-TB-RM | general | inputs | PASS | Raw material purchase value: Apr-Jun ledger + GST ledger = Control C11 | input ledgers, Control!C11 |
| R-TB-RM-PR | general | inputs | PASS | Purchase Register note H3314 (RM Apr-Jun + GST) = Control C11 | 10_input_purchase_register.xlsx H3314, Control!C11 |
| R-QTY-01-STOCK | general | quantities | PASS | Stock Summary raw material inward quantity = Qty C8 purchases | 08_input_stock_summary.xlsx E32, Qty!C8 |
| R-QTY-02 | general | quantities | PASS | Raw material consumed = opening + purchases - returns - closing (Qty C16) | Qty!C6:C16 |
| R-QTY-03 | general | quantities | PASS | Stock Summary raw material outward quantity = Qty C16 consumption | 08_input_stock_summary.xlsx H32, Qty!C16 |
| R-QTY-05-BURN | general | quantities | PASS | Burning loss (consumption - net production) is not negative | Qty!C16:C21 |
| R-QTY-06-tmt_6 | general | quantities | PASS | TMT Bars 6 MM: production + opening - closing = quantity sold | Qty row 41 |
| R-QTY-06-tmt_8 | general | quantities | PASS | TMT Bars 8 MM: production + opening - closing = quantity sold | Qty row 42 |
| R-QTY-06-tmt_10 | general | quantities | PASS | TMT Bars 10 MM: production + opening - closing = quantity sold | Qty row 43 |
| R-QTY-06-tmt_12 | general | quantities | PASS | TMT Bars 12 MM: production + opening - closing = quantity sold | Qty row 44 |
| R-QTY-06-tmt_16 | general | quantities | PASS | TMT Bars 16 MM: production + opening - closing = quantity sold | Qty row 45 |
| R-QTY-06-tmt_20 | general | quantities | PASS | TMT Bars 20 MM: production + opening - closing = quantity sold | Qty row 46 |
| R-QTY-06-tmt_25 | general | quantities | PASS | TMT Bars 25 MM: production + opening - closing = quantity sold | Qty row 47 |
| R-QTY-06-tmt_28 | general | quantities | PASS | TMT Bars 28 MM: production + opening - closing = quantity sold | Qty row 48 |
| R-QTY-06-tmt_32 | general | quantities | PASS | TMT Bars 32 MM: production + opening - closing = quantity sold | Qty row 49 |
| R-QTY-06-round | general | quantities | PASS | Round Bar: production + opening - closing = quantity sold | Qty row 50 |
| R-QTY-07 | company | quantities | REVIEW | Qty C34 'Check to be zero' (71,246 - scrap sales - finished goods sales) is zero | Qty!C34 |
| R-STK-tmt_6 | company | quantities | PASS | TMT Bars 6 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 23, Qty row 41 |
| R-STK-tmt_8 | company | quantities | REVIEW | TMT Bars 8 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 24, Qty row 42 |
| R-STK-tmt_10 | company | quantities | PASS | TMT Bars 10 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 17, Qty row 43 |
| R-STK-tmt_12 | company | quantities | REVIEW | TMT Bars 12 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 18, Qty row 44 |
| R-STK-tmt_16 | company | quantities | PASS | TMT Bars 16 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 19, Qty row 45 |
| R-STK-tmt_20 | company | quantities | PASS | TMT Bars 20 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 20, Qty row 46 |
| R-STK-tmt_25 | company | quantities | REVIEW | TMT Bars 25 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 21, Qty row 47 |
| R-STK-tmt_28 | company | quantities | REVIEW | TMT Bars 28 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 15, Qty row 48 |
| R-STK-tmt_32 | company | quantities | PASS | TMT Bars 32 MM: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 22, Qty row 49 |
| R-STK-round | company | quantities | PASS | Round Bar: Stock Summary quantities agree with Qty sheet | 08_input_stock_summary.xlsx row 14, Qty row 50 |
| R-STK-FG-OPEN | company | quantities | PASS | Stock Summary finished goods opening + Kay 2 opening = Qty C27 opening finished goods | Stock Summary B13, B25; Qty!C27 |
| R-STK-FG-PROD | company | quantities | REVIEW | Stock Summary finished goods inward quantity = Qty C25 finished goods production | Stock Summary E13; Qty!C25 |
| R-SAL-04 | general | sales | REVIEW | Net sales in input ledgers (Sales @ 4% Excise-Sales + GST register local + inter-state) = net sales of finished goods and scrap (Qty J61) | 11_input_sales_4pct.xlsx, 05_input_sales_gst_register.xlsx, Qty!J61 |
| R-SAL-03-INTERSTATE | general | sales | PASS | Inter-state sales ledger = inter-state column of the Sales GST Register | 09 and 05 |
| R-SAL-03-GSTLEDGER | general | sales | PASS | Sales GST 18% ledger, voucher 'Sales -GST' = Sales GST Register local sales column | 07 and 05 |
| R-SAL-03-TRADING | general | sales | REVIEW | Trading sales in input ledgers (net of excise) = Control trading sales C116 less trading excise C29 | 11, 07, Control C116, C29 |
| R-SAL-01-QTY | general | sales | REVIEW | Sales quantity in input ledgers (Sales @ 4% Excise-Sales + Sales GST Register) = finished goods + scrap sales quantity | 11, 05, Qty C33, D33 |
| R-SAL-01-STOCK | general | sales | PASS | Stock Summary finished goods outward value = Qty H51 sales realisation as per stock summary | Stock Summary J13; Qty H51 |
| R-ALC-01 | general | allocation | PASS | Rebuilt Control allocation equals the company's Control sheet (columns D to K) | Control |
| R-ALC-02 | general | allocation | PASS | Control check column L is zero on every row | Control column L |
| R-ALC-03 | general | allocation | PASS | Power allocation shares 95% + 4% + 1% add to 100% | Control F131, G131, I131 |
| R-ALC-04 | general | allocation | PASS | Rebuilt cost pools (summary C154:C174) equal the Control summary | Control C154:C174 |
| R-ALC-05 | general | allocation | PASS | Salary and wages split 82% manufacturing, 12% plant overheads, 6% admin | Control F49, G49, I49 |
| R-ALC-06 | general | allocation | PASS | Freight inward: trading part D26 + manufacturing part F26 = C26 | Control C26, D26, F26 |
| R-ALC-07 | company | allocation | REVIEW | Interest on income tax is excluded from costing | Control C59, D59, K59; Reco D26 |
| R-PRD-01 | general | products | PASS | Rebuilt size-wise costing equals the company Costing sheet | Costing |
| R-PRD-02 | general | products | PASS | Total cost of production = Costing T19 check (Control RM + manufacturing - scrap credit) | Costing T19 |
| R-PRD-03 | general | products | PASS | Total margin = Costing S39 check | Costing S39 |
| R-PRD-04 | company | products | PASS | Sum of size-wise net sales = net sales of finished goods (Qty J59) | Qty I41:I50, J59 |
| R-PRD-05 | company | products | REVIEW | Closing stock adjustment in Costing I22 is explained | Costing I22; Purchase Register I3311, H3315 |
| R-PRD-06 | company | products | REVIEW | Selling and distribution overhead basis agrees with the cost accounting policy | Policy A3 C33; Costing M26 formula; Control C173 |
| R-REC-01 | general | reconciliation | PASS | Rebuilt financial profit = Control C126 profit before tax | Control C126 |
| R-REC-02 | company | reconciliation | PASS | Rebuilt cost profit = Reco E13 cost profit | Reco E13 |
| R-REC-03 | general | reconciliation | PASS | Rebuilt financial profit = Reco E40 financial profit | Reco E40 |
| R-REC-04 | company | reconciliation | PASS | Reco check F43 (Control profit - reconciled profit) is zero | Reco F43 |
| R-REC-05 | company | reconciliation | REVIEW | Control C128 (typed 26,319,085 - C126) is zero | Control C128 |
| R-ANX-D1 | company | annexure | PASS | Annexure D1 total margin = rebuilt cost profit | Annexure D1 E17 |
| R-ANX-D1-TMT | company | annexure | PASS | Annexure D1 TMT Bars margin = rebuilt TMT margin | Annexure D1 E14 |
| R-ANX-D1-ROUND | company | annexure | PASS | Annexure D1 Round Bar margin = rebuilt Round Bar margin | Annexure D1 E15 |
| R-ANX-D2 | company | annexure | PASS | Annexure D2 financial profit = rebuilt financial profit | Annexure D2 D36 |
| R-ANX-B2-TMT | company | annexure | PASS | Annexure B2 TMT cost statement agrees with rebuilt costing | Annexure B2 tmt |
| R-ANX-B2-ROUND | company | annexure | PASS | Annexure B2 ROUND cost statement agrees with rebuilt costing | Annexure B2 round |
| R-ANX-B1-EXCISE | company | annexure | REVIEW | B1 production as per excise records agrees with actual production | Annexure B1 D28, E28, D23, E23 |
| R-ANX-B1-AR | company | annexure | REVIEW | B1 quantities as per annual report agree with cost audit report quantities | Annexure B1 L40:O43 |
| R-ANX-PROFORMA | company | annexure | REVIEW | Proforma B/C labelled 'TMT Bars' covers TMT Bars only | Proforma-B,C D12, E26 |
| R-ANX-PARTC | company | annexure | INFO | Annexure Part C sheets have no error cells | Annexure C1, Part C (2), Part C (2A,B,C) |
| H-YR-01 | company | year | REVIEW | Year labels agree across the supplied files | 07c_year_labels.csv |
| H-INFO-01 | company | inputs | INFO | Inputs used for calculation | supplied files |
| H-INFO-02 | company | policy | INFO | Raw material and related party | Policy A3 C19; Annexure D5 |
| H-INFO-03 | company | annexure | INFO | Annexure D5 related party purchase value vs purchase ledgers | Annexure D5 I9 |
