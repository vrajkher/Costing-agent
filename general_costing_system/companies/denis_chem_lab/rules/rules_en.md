# Rule catalogue and results (draft) - Denis Chem Lab Limited

| Rule | Scope | Group | Status | Check | Source |
|---|---|---|---|---|---|
| R-IN-01 | general | inputs | PASS | All 5 source files named in the mapping are present and readable | data/company_source/ |
| R-IN-02 | general | inputs | PASS | Trial balance: grand total debit = grand total credit | 05_financial_statements_trial_balance.xlsx, '020618 Trial Balance' Grand Total row |
| R-IN-03 | company | inputs | INFO | Sales ledgers: none were supplied for this company, so the ledger line check cannot run | supplied files |
| R-IN-04 | company | inputs | PASS | Source file copies match the SHA256SUMS written when they were copied | data/company_source/SHA256SUMS |
| R-IN-05 | company | inputs | REVIEW | The annexure links to external workbooks that were not supplied | 01_cost_audit_annexure.xlsx external links |
| R-CTL-01 | company | allocation | PASS | Control primary allocation rebuilt from the P&L column and bases matches the Control sheet | 03_costing_workings.xlsx, Control G8:U164 |
| R-CTL-02 | company | allocation | PASS | Net by department (row 166) matches | Control row 166 |
| R-CTL-03 | company | allocation | PASS | Secondary allocation of service departments (power, borewell, RO, DM, boiler, WFI, ETP, factory overheads) matches | Control rows 178-206 |
| R-CTL-04 | company | allocation | PASS | Final cost of Glass, Plastic and Aqua Pulse (row 219) matches | Control row 219 |
| R-CTL-05 | company | allocation | REVIEW | Error cells in the workings (#REF!, #DIV/0!, #VALUE!) | Workings Control, Costing, CC Old |
| R-CTL-06 | company | allocation | REVIEW | The side block AB:AE of the Control sheet shows #REF! on the total rows | Control AB8:AE8, AB22:AE22, AB164:AE164, AB166:AE166 |
| R-PRD-01 | general | product | PASS | Product costing rebuilt from typed inputs and Control pools matches the Costing sheet (tolerance Rs. 1) | Costing product rows |
| R-PRD-02 | general | product | PASS | CETA Wise summary rebuilt matches the workings CETA Wise sheet | CETA Wise rows 14-17 |
| R-PRD-03 | general | product | PASS | Raw material of all product rows = Control raw material consumed (C26) | Control!C26 |
| R-PRD-04 | company | product | PASS | Packing of all product rows = Control packing materials (C28) | Control!C28 |
| R-PRD-05 | company | product | PASS | Conversion cost of all product rows = Glass + Plastic + Aqua Pulse cost | Control row 219 |
| R-PRD-06 | company | product | PASS | Admin overhead of all product rows = admin pool (F253) | Control!F253 |
| R-PRD-07 | company | product | PASS | Financial overhead of all product rows = financial pool (C255) | Control!C255 |
| R-PRD-08 | company | product | REVIEW | Selling overhead of all product rows = selling pool (F254) | Control!F254; Costing AH300 adds +4 |
| R-PRD-09 | company | product | PASS | Net sales of all product rows = Control sales (E227) + conversion charges (E226) | Control!E227, E226 |
| R-QTY-01-own_30031000 | general | quantity | PASS | Formulation - IV Fluids (Own) (3003 1000): production in annexure B1 = workings CETA Wise production | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-own_30031000 | company | quantity | PASS | Formulation - IV Fluids (Own) (3003 1000): quantity sold in annexure B1 = workings CETA Wise sold | Annexure B1 row 49; CETA Wise column I |
| R-QTY-01-own_30032000 | general | quantity | PASS | Formulation - IV Fluids (Own) (3003 2000): production in annexure B1 = workings CETA Wise production | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-own_30032000 | company | quantity | PASS | Formulation - IV Fluids (Own) (3003 2000): quantity sold in annexure B1 = workings CETA Wise sold | Annexure B1 row 49; CETA Wise column I |
| R-QTY-01-own_30049085 | general | quantity | PASS | Formulation - IV Fluids (Own) (3004 9085): production in annexure B1 = workings CETA Wise production | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-own_30049085 | company | quantity | PASS | Formulation - IV Fluids (Own) (3004 9085): quantity sold in annexure B1 = workings CETA Wise sold | Annexure B1 row 49; CETA Wise column I |
| R-QTY-01-job_30049085 | general | quantity | PASS | Formulation - IV Fluids (Job Work) (3004 9085): production in annexure B1 = workings CETA Wise production | Annexure B1 row 22; CETA Wise column C |
| R-QTY-02-job_30049085 | company | quantity | PASS | Formulation - IV Fluids (Job Work) (3004 9085): quantity sold in annexure B1 = workings CETA Wise sold | Annexure B1 row 49; CETA Wise column I |
| R-QTY-03 | general | quantity | INFO | Installed capacity in annexure B1 compared with total production | Annexure B1 C15 |
| R-REC-01 | general | reconciliation | PASS | Rebuilt cost profit, own products = workings Reco D8 | Reco!D8 |
| R-REC-02 | company | reconciliation | PASS | Rebuilt cost profit, job work = workings Reco D9 | Reco!D9 |
| R-REC-03 | general | reconciliation | PASS | Rebuilt financial profit from the reconciliation = workings Reco D32 | Reco!D32 |
| R-REC-04 | company | reconciliation | FAIL | Workings Reco: financial profit (D32) = revised margin as per Control (D33); check D34 should be zero | Reco!D32:D34 |
| R-REC-05 | company | reconciliation | REVIEW | Annexure D2: financial profit = revised margin; check should be zero | Annexure D2 D36:D38 |
| R-REC-06 | company | reconciliation | FAIL | Annexure D2 revised margin = current Control revised margin (C166) | Annexure D2 D37; Control!C166 |
| R-ANN-01-own_30031000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure D1 margin = workings CETA Wise margin | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30031000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure B2 cost of sales = workings CETA Wise cost of sales | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30032000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure D1 margin = workings CETA Wise margin | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30032000 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure B2 cost of sales = workings CETA Wise cost of sales | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure D1 margin = workings CETA Wise margin | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-job_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure D1 margin = workings CETA Wise margin | Annexure D1; CETA Wise column P |
| R-ANN-02-job_30049085 | company | annexure | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | Annexure B2 G46; CETA Wise column N |
| R-ANN-03 | company | annexure | FAIL | Annexure D1 total margin = rebuilt total margin from the workings | Annexure D1 E18 |
| R-ANN-04 | company | annexure | FAIL | Annexure D2 financial profit = workings Reco financial profit | Annexure D2 D36; Reco D32 |
| R-ANN-05 | company | annexure | REVIEW | Annexure D1: the 2017-18 and 2016-17 columns hold different figures | Annexure D1 columns C:E and F:H |
| R-ANN-06 | company | annexure | PASS | Annexure A4 net revenue = annexure D1 total sales | Annexure A4 G18; D1 C18 |
| R-FIN-01 | company | financial | PASS | Cash flow profit before tax = P&L profit before tax (year ended 31 March 2018) | Cash Flow B8; P&L D19 |
| R-FIN-02 | company | financial | FAIL | Workings Reco financial profit = P&L profit before tax, year ended 31 March 2018 | Reco D32; P&L D19 |
| R-FIN-03 | company | financial | FAIL | Annexure D2 financial profit = P&L profit before tax, year ended 31 March 2018 | Annexure D2 D36; P&L D19 |
| R-FIN-04 | company | financial | REVIEW | Annexure D2 financial profit = previous-year P&L profit before tax | Annexure D2 D36; P&L F19 |
| R-FIN-05 | company | financial | REVIEW | Control C169 shows the difference between profit before tax and Control net profit C166 | Control!C169 |
| D-YR-01 | company | year | REVIEW | Year labels of the supplied files agree with each other | Annexure, A1-A3, workings, CRA-3, financial statements |
| D-YR-02 | company | year | REVIEW | Annexure figures belong to the year in its header (1 April 2017 to 31 March 2018) | Annexure external links; D3, D4; financial notes |
| D-MISS-01 | company | missing | INFO | Missing input: The workings workbook that the annexure links to ('Denis Costing 16-17 KJM.xlsx', folder 'Denis Cost Audit 1617') | supplied files |
| D-MISS-02 | company | missing | INFO | Missing input: Excise return summary 2016-17 ('Excise Return Summary 1617.xlsx'), linked from annexure B1 export sales | supplied files |
| D-MISS-03 | company | missing | INFO | Missing input: Raw material consumption by material with quantity and rate, as used in annexure B2 (materials consumed) | supplied files |
| D-MISS-04 | company | missing | INFO | Missing input: Department-wise salary bases (the amounts typed in Control row 46) as a separate company input | supplied files |
| D-MISS-05 | company | missing | INFO | Missing input: Packing material cost build-up inputs (bottle and hanger rates, packing weights) as separate company inputs | supplied files |
| D-MISS-06 | company | missing | INFO | Missing input: Standard raw material rates per litre by product, as a separate company input | supplied files |
| D-MISS-07 | company | missing | INFO | Missing input: Explanation of the difference of Rs. 13,446,566.64 between Control net profit (C166) and profit before tax in the financial statements | supplied files |
| D-MISS-08 | company | missing | INFO | Missing input: Decision on the reporting year of each file | supplied files |
