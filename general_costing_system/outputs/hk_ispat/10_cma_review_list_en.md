# HK Ispat Private Limited, Godhra — CMA review list

**DRAFT FOR CMA REVIEW. Not signed, not filed, not sent.**

Rules: 56 PASS, 0 FAIL, 17 REVIEW, 5 INFO.

## FAIL and REVIEW items

1. **R-QTY-07 (REVIEW)** — Qty C34 'Check to be zero' (71,246 - scrap sales - finished goods sales) is zero. Finished goods sales 69482.73 + scrap sales 1762.935 = 71245.665 MT, against 71,246 MT typed in the check. Annexure B1 N43 shows the same 0.335.
   Source: Qty!C34
2. **R-STK-tmt_8 (REVIEW)** — TMT Bars 8 MM: Stock Summary quantities agree with Qty sheet. production: stock summary 18536.415 vs Qty 18555.865; sales: stock summary 18694.475 vs Qty 18713.925
   Source: 08_input_stock_summary.xlsx row 24, Qty row 42
3. **R-STK-tmt_12 (REVIEW)** — TMT Bars 12 MM: Stock Summary quantities agree with Qty sheet. opening: stock summary 927.913 vs Qty 928.39; sales: stock summary 12983.545 vs Qty 12984.022
   Source: 08_input_stock_summary.xlsx row 18, Qty row 44
4. **R-STK-tmt_25 (REVIEW)** — TMT Bars 25 MM: Stock Summary quantities agree with Qty sheet. opening: stock summary 711.24 vs Qty 711.275; sales: stock summary 2391.945 vs Qty 2391.98
   Source: 08_input_stock_summary.xlsx row 21, Qty row 47
5. **R-STK-tmt_28 (REVIEW)** — TMT Bars 28 MM: Stock Summary quantities agree with Qty sheet. closing: stock summary -0.002 vs Qty 0.0; sales: stock summary 5.25 vs Qty 5.248
   Source: 08_input_stock_summary.xlsx row 15, Qty row 48
6. **R-STK-FG-PROD (REVIEW)** — Stock Summary finished goods inward quantity = Qty C25 finished goods production. Stock summary inward 67,910.468 MT; Qty production 67,929.918 MT, which includes 19.45 MT added to TMT 8 MM production (Qty E42 = 18536.415+19.45).
   Source: Stock Summary E13; Qty!C25
7. **R-SAL-04 (REVIEW)** — Net sales in input ledgers (Sales @ 4% Excise-Sales + GST register local + inter-state) = net sales of finished goods and scrap (Qty J61).
   Source: 11_input_sales_4pct.xlsx, 05_input_sales_gst_register.xlsx, Qty!J61
8. **R-SAL-03-TRADING (REVIEW)** — Trading sales in input ledgers (net of excise) = Control trading sales C116 less trading excise C29.
   Source: 11, 07, Control C116, C29
9. **R-SAL-01-QTY (REVIEW)** — Sales quantity in input ledgers (Sales @ 4% Excise-Sales + Sales GST Register) = finished goods + scrap sales quantity. Ledgers have no product or size column, so size-wise sales cannot be checked from the inputs.
   Source: 11, 05, Qty C33, D33
10. **R-ALC-07 (REVIEW)** — Interest on income tax is excluded from costing. Control D59 is typed 0 and K59 = C59, so interest on income tax of Rs. 99,815.00 is charged to financial overheads and reaches product cost. Reco D26 shows 0 for this item.
   Source: Control C59, D59, K59; Reco D26
11. **R-PRD-05 (REVIEW)** — Closing stock adjustment in Costing I22 is explained. I22 = 34,700 - 27,536.7953 = 7,163.2047 per MT, added to closing stock of the TMT sizes except 28 MM and Round Bar (their closing quantity is nil). Purchase Register notes: 'March Month Ingots Avg rate' 34,700 and 'Avg Rate' 27,536.7953. Policy A3 says cost accounts value finished goods at closing RM rate and current year conversion cost.
   Source: Costing I22; Purchase Register I3311, H3315
12. **R-PRD-06 (REVIEW)** — Selling and distribution overhead basis agrees with the cost accounting policy. Policy A3: selling and distribution overheads are charged to products sold on the basis of sales realisation. Costing formula M26 = $M$39/$J$38*J26 uses quantity sold, and Control C173 says '(Qty. Sold)'. Admin (production quantity) and financial overheads (cost of sales) agree with the policy.
   Source: Policy A3 C33; Costing M26 formula; Control C173
13. **R-REC-05 (REVIEW)** — Control C128 (typed 26,319,085 - C126) is zero. Control C126 is 26,319,083.92; the typed figure 26,319,085 differs by 1.08. The reconciliation itself uses C126.
   Source: Control C128
14. **R-ANX-B1-EXCISE (REVIEW)** — B1 production as per excise records agrees with actual production. TMT: excise records 16,429.775 MT vs actual 66,791.040 MT. Round Bar: excise records 1,071.918 MT vs actual 1,138.878 MT. Annexure A4 notes that excise records cover April-June 2017 only, which may explain the gap; the CMA should confirm.
   Source: Annexure B1 D28, E28, D23, E23
15. **R-ANX-B1-AR (REVIEW)** — B1 quantities as per annual report agree with cost audit report quantities. Annual report vs CAR (FG + scrap), difference: opening 5096 vs 5095.442 (check 0.558); production 69680 vs 69680.263 (check -0.263); sales 71246 vs 71245.665 (check 0.335); closing 3530 vs 3530.04 (check -0.04)
   Source: Annexure B1 L40:O43
16. **R-ANX-PROFORMA (REVIEW)** — Proforma B/C labelled 'TMT Bars' covers TMT Bars only. Proforma B names the product TMT Bars, but production E26 = Costing D18 = 67,929.918 MT includes Round Bar 1,138.878 MT. Annexure B2 TMT shows 66,791.040 MT.
   Source: Proforma-B,C D12, E26
17. **H-YR-01 (REVIEW)** — Year labels agree across the supplied files. Most sheets and all input files say 2017-18 (1-Apr-2017 to 31-Mar-2018). Different labels: Workings Proforma-B,C!C99: Statement Showing Cost of Sales, Sales Realisation and Margin for the year :- 2015-16; Annexure C1 (column headings): 2013-14, 2014-15; Annexure Part C (2) (column headings): 2013-14, 2014-15; Annexure Part C (2A,B,C) (column headings): 2013-14, 2014-15. No year was chosen by the agent.
   Source: 07c_year_labels.csv

## Missing inputs

- Trial balance and financial statements / profit and loss account — The Control P&L column and the financial profit of Rs. 2,63,19,083.92 cannot be checked against the books.
- Size-wise sales and production records (production register, size-wise sales summary) — The sales ledgers have no product or size column. Size-wise production, opening and closing quantities are taken from the Qty sheet of the workings and compared with the Stock Summary.
- Previous year cost records for opening finished goods values at cost — Opening finished goods values are typed in Costing column G (total Rs. 14,96,44,990.20).
- Power units record and the basis of MT per hour by size — Total units 1,03,45,260 and the 95% / 4% / 1% split, and MT per hour by size, are typed in the workings.
- Depreciation schedule — Depreciation by asset is typed in Control rows 66-75.
- Excise records and GST returns — B1 production as per excise records (TMT 16,429.775 MT, Round Bar 1,071.918 MT) cannot be traced to a source record.
- Annual report quantities — B1 quotes annual report quantities (opening 5,096, production 69,680, sales 71,246, closing 3,530 MT). The annual report was not supplied.
- Decision on the reporting year of each file — Year labels conflict across the files. No year was chosen by the agent.

The CMA decides each item. Nothing was filled in.
