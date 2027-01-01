# Input-to-output mapping (DRAFT) - Denis Chem Lab Limited

Based only on the supplied files. The file labelled input is the financial statements and trial balance. The workings and annexure were labelled output by the sender; the workings are also the source of quantities, rates and allocation bases, because no separate quantity or rate inputs were supplied.

| Id | Input | Through | Output figure | Value | Note |
|---|---|---|---|---|---|
| M01 | Financial statements, P&L D7 revenue from operations; note 23 sales | Workings Control C8 formula =(1081686983.17+1203)-10131952 (sales + duty drawback - excise) | Control sales used for product net sales | P&L revenue 1,08,23,41,535.17; Control C8 1,07,15,56,234.17 | The Control figure is typed inside the formula, not linked to the P&L cell. The link is by amount only. |
| M02 | Financial statements, conversion charges income (job work) in the notes | Control C12 = 654552 | Job-work net sales, Costing row 300 | 6,54,552.00 |  |
| M03 | Workings Control column C (P&L amounts), D (not considered), E (direct) | Control F = C - D - E, allocated to departments G-T | Department cost, Control rows 8-164 | primary differences 0 |  |
| M04 | Control salary amounts typed in row 46 (G, H, I, J, M, O, P, R, S) | Rows 47, 48, 50 in salary proportion; residual of row 46 to Q | Department salary cost |  | Salary registers were not supplied. |
| M05 | Control rows 175-176 (connected load, working days), 182, 186, 190, 194 (percentages), 198 (WFI basis) | Secondary allocation rows 178-206 | Final plant cost, Control row 219 G/H/I | Glass 4,25,29,908.37; Plastic 10,99,99,880.46; Aqua Pulse 8,33,45,829.18 |  |
| M06 | Control C26 raw material consumed = 499094089.76 - C28 | Costing: standard rate AS x volume D x production K, scaled to C26 | Raw material cost of each product row | 18,36,85,901.76 | RM quantity and rate detail was not supplied. |
| M07 | Costing packing rate N, which points to the rate table in Costing rows 4-12; production K | Packing = rate x production (job row 300 has no packing amount) | Packing cost; Control C28 packing materials | 31,54,08,188.00 |  |
| M08 | Costing production K, output per hour P; plant cost from Control row 219 | Hours = K / P; hourly rate = plant cost / plant hours | Conversion cost of each product row | 23,58,75,618.01 |  |
| M09 | Costing opening WIP E/F, opening FG G/H, closing WIP V, free quantity AB, sold AD | Average cost of opening stock + production; closing stock valued at average | Cost of goods sold of each product row (AE) |  |  |
| M10 | Costing sale price AX x sold AD; Control E227 sales and E226 conversion charges | Own products: price x quantity scaled to E227; job: E226 | Net sales of each product row | 1,07,22,10,786.17 |  |
| M11 | Control F253 admin, C255 finance, F254 selling | Admin by sold quantity, finance by cost of goods sold, selling by net sales; job AH300 adds +4 | Cost of sales and margin of each product row |  |  |
| M12 | Costing product rows grouped by CETA heading (mapping groups) | CETA Wise spreads total conversion cost by group hours | CETA Wise rows 14-17, and workings Reco D8/D9 | Formulation - IV Fluids (Own) (3003 1000): -2,55,721.06; Formulation - IV Fluids (Own) (3003 2000): -1,14,65,517.99; Formulation - IV Fluids (Own) (3004 9085): 5,87,427.53; Formulation - IV Fluids (Job Work) (3004 9085): -10,04,892.90 |  |
| M13 | Reco D13:D16 incomes, D19:D21 expenses, D40:E41 stock values | Financial profit = cost profit + incomes - expenses + stock difference | Reco D32 financial profit and D34 check | rebuilt 65,73,887.50; Reco D32 65,73,887.50; check -3,78,072.38 |  |
| M14 | Annexure external links: Denis Costing 16-17 KJM.xlsx, Excise Return Summary 1617.xlsx | Annexure B1, B2, D1, D2 hold cached values | Annexure D1 total margin; D2 financial profit | D1 98,83,883.53; D2 1,98,75,698.96 | The linked workbooks were not supplied, so the annexure cannot be traced cell by cell to the supplied workings. |
| M15 | Financial statements P&L D19 and F19; Cash Flow B8 and C8 | Control C169 = 20398526.5216415 - C166 | Comparison of financial profit | PBT 2,03,98,526.52; previous 1,96,75,698.89 |  |
