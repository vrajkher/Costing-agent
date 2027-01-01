# CMA review list (DRAFT) - Denis Chem Lab Limited, Chhatral, Kalol

Rules: PASS 28, FAIL 14, REVIEW 10, INFO 10.

| Rule | Status | Check | Expected | Actual | Note | Source |
|---|---|---|---:|---:|---|---|
| R-IN-05 | REVIEW | The annexure links to external workbooks that were not supplied | - | - | Linked files: file:///C:\Users\Tejas-PC\Desktop\Denis%20Cost%20Audit%201617\Denis%20Costing%2016-17%20KJM.xlsx; file:///D:\Tejas%2022\Tejas\Cost%20Audit%20&amp;%20Compliance\2015-16\Denis%20Cost%20Audit%201516%20(11-02-16)%20Final\Denis%20Costing%2015-16%20KJM.xlsx; file:///C:\Users\Tejas-PC\Desktop\Denis%20Cost%20Audit%201617\Co%20Data\Excise%20Return%20Summary%201617.xlsx. The annexure figures are cached values from those files. | 01_cost_audit_annexure.xlsx external links |
| R-CTL-05 | REVIEW | Error cells in the workings (#REF!, #DIV/0!, #VALUE!) | 0.00 | 40.00 | 40 error cells, of which 19 are #REF!: Control!AB8 #REF!, Control!AD8 #REF!, Control!AE8 #REF!, Control!AB22 #REF!, Control!AC22 #REF!, Control!AD22 #REF!, Control!AE22 #REF!, Control!AB164 #REF!, Control!AC164 #REF!, Control!AD164 #REF!, Control!AE164 #REF!, Control!AB166 #REF!, Control!AC166 #REF!, Control!AD166 #REF!, Control!AE166 #REF!, Control!AA167 #REF!, Control!AB168 #REF!, Control!K544 #DIV/0!, Control!L544 #DIV/0!, Control!M544 #DIV/0!, Control!N544 #DIV/0!, Control!O544 #DIV/0!, Control!P544 #DIV/0!, Control!Q544 #DIV/0!, Control!S544 #DIV/0!, Control!T544 #DIV/0!, Costing!AQ313 #REF!, Costing!BE313 #REF!, Costing!BE317 #VALUE!, CC Old!C25 #DIV/0!, CC Old!D25 #DIV/0!, CC Old!E25 #DIV/0!, CC Old!F25 #DIV/0!, CC Old!G25 #DIV/0!, CC Old!H25 #DIV/0!, CC Old!I25 #DIV/0!, CC Old!J25 #DIV/0!, CC Old!K25 #DIV/0!, CC Old!L25 #DIV/0!, CC Old!M25 #DIV/0! | Workings Control, Costing, CC Old |
| R-CTL-06 | REVIEW | The side block AB:AE of the Control sheet shows #REF! on the total rows | 0.00 | 16.00 | The side block cannot be rebuilt or checked. | Control AB8:AE8, AB22:AE22, AB164:AE164, AB166:AE166 |
| R-PRD-08 | REVIEW | Selling overhead of all product rows = selling pool (F254) | 24,56,11,391.07 | 24,56,11,394.06 | The Costing sheet adds a fixed +4 to the job-work row AH300 and takes the job amount out before spreading the rest to row 21. The product rows still match the Costing sheet one by one. | Control!F254; Costing AH300 adds +4 |
| R-REC-04 | FAIL | Workings Reco: financial profit (D32) = revised margin as per Control (D33); check D34 should be zero | 0.00 | -3,78,072.38 | The workings reconciliation does not close. | Reco!D32:D34 |
| R-REC-05 | REVIEW | Annexure D2: financial profit = revised margin; check should be zero | 0.00 | 0.41 | Difference is small (about Rs. 0.41) but not zero. | Annexure D2 D36:D38 |
| R-REC-06 | FAIL | Annexure D2 revised margin = current Control revised margin (C166) | 69,51,959.88 | 1,98,75,698.55 | The annexure revised margin does not agree with the supplied workings Control sheet. | Annexure D2 D37; Control!C166 |
| R-ANN-01-own_30031000 | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure D1 margin = workings CETA Wise margin | -2,55,721.06 | 77,466.84 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30031000 | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure B2 cost of sales = workings CETA Wise cost of sales | 1,86,96,142.06 | 1,93,80,980.76 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30032000 | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure D1 margin = workings CETA Wise margin | -1,14,65,517.99 | 87,76,252.94 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30032000 | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure B2 cost of sales = workings CETA Wise cost of sales | 93,00,49,465.11 | 96,05,19,274.76 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-own_30049085 | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure D1 margin = workings CETA Wise margin | 5,87,427.53 | 1,18,248.13 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-own_30049085 | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | 13,39,44,438.53 | 14,18,40,618.58 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-01-job_30049085 | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure D1 margin = workings CETA Wise margin | -10,04,892.90 | 9,11,915.62 |  | Annexure D1; CETA Wise column P |
| R-ANN-02-job_30049085 | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | 16,59,444.90 | 21,69,451.38 |  | Annexure B2 G46; CETA Wise column N |
| R-ANN-03 | FAIL | Annexure D1 total margin = rebuilt total margin from the workings | -1,21,38,704.43 | 98,83,883.53 |  | Annexure D1 E18 |
| R-ANN-04 | FAIL | Annexure D2 financial profit = workings Reco financial profit | 65,73,887.50 | 1,98,75,698.96 |  | Annexure D2 D36; Reco D32 |
| R-ANN-05 | REVIEW | Annexure D1: the 2017-18 and 2016-17 columns hold different figures | different | same figures | The previous-year column repeats the current-year column. | Annexure D1 columns C:E and F:H |
| R-FIN-02 | FAIL | Workings Reco financial profit = P&L profit before tax, year ended 31 March 2018 | 2,03,98,526.52 | 65,73,887.50 |  | Reco D32; P&L D19 |
| R-FIN-03 | FAIL | Annexure D2 financial profit = P&L profit before tax, year ended 31 March 2018 | 2,03,98,526.52 | 1,98,75,698.96 |  | Annexure D2 D36; P&L D19 |
| R-FIN-04 | REVIEW | Annexure D2 financial profit = previous-year P&L profit before tax | 1,96,75,698.89 | 1,98,75,698.96 | Shown to see which financial year the annexure figures are closer to. A difference does not by itself settle the year. | Annexure D2 D36; P&L F19 |
| R-FIN-05 | REVIEW | Control C169 shows the difference between profit before tax and Control net profit C166 | 0.00 | 1,34,46,566.64 | No explanation of this difference is in the supplied files. | Control!C169 |
| D-YR-01 | REVIEW | Year labels of the supplied files agree with each other | one year | conflicting labels | Annexure A4 header: For the Year : 1st April, 2017  to  31st March, 2018; Annexure D1 column headings: 2017-18 / 2016-17; Annexure A1 year: For the Year 2016-17; Annexure A1 reporting year start / end: 01-04-2016 to  31-03-2017; Workings Control: Year 2017-18; Workings Costing: Year 2016-17; Workings Reco: For the Year : 1st April, 2016  to  31st March, 2017; Workings Annx-I FG OK: AY 2017-18 / FY 2016-17; Form CRA-3 report: year label not read; Financial statements balance sheet: BALANCE SHEET AS AT 31ST MARCH, 2018; Trial balance: 1-Apr-2017 to 31-Mar-2018. The agent did not choose a year. | Annexure, A1-A3, workings, CRA-3, financial statements |
| D-YR-02 | REVIEW | Annexure figures belong to the year in its header (1 April 2017 to 31 March 2018) | - | - | The annexure links to 'Denis Costing 16-17 KJM.xlsx' and 'Excise Return Summary 1617.xlsx'. Its D2 items (foreign exchange gain, sundry balances, rent, bad debts) and D4 paid-up capital agree with the previous-year figures in the financial statements, not with the year ended 31 March 2018. CMA to decide. | Annexure external links; D3, D4; financial notes |

## Year labels

- Annexure A4 header: For the Year : 1st April, 2017  to  31st March, 2018
- Annexure D1 column headings: 2017-18 / 2016-17
- Annexure A1 year: For the Year 2016-17
- Annexure A1 reporting year start / end: 01-04-2016 to  31-03-2017
- Workings Control: Year 2017-18
- Workings Costing: Year 2016-17
- Workings Reco: For the Year : 1st April, 2016  to  31st March, 2017
- Workings Annx-I FG OK: AY 2017-18 / FY 2016-17
- Form CRA-3 report: year label not read
- Financial statements balance sheet: BALANCE SHEET AS AT 31ST MARCH, 2018
- Trial balance: 1-Apr-2017 to 31-Mar-2018

## Missing inputs

- The workings workbook that the annexure links to ('Denis Costing 16-17 KJM.xlsx', folder 'Denis Cost Audit 1617'): The annexure figures are cached values of links to that workbook. The supplied workings give different CETA Wise values, so the annexure cannot be rebuilt from the supplied workings.
- Excise return summary 2016-17 ('Excise Return Summary 1617.xlsx'), linked from annexure B1 export sales: Needed to trace export quantity 4,484,369 bottles.
- Raw material consumption by material with quantity and rate, as used in annexure B2 (materials consumed): Workings RM sheet lists material names but no quantities or amounts. Only CETA-wise totals are available.
- Department-wise salary bases (the amounts typed in Control row 46) as a separate company input: Salary allocation bases exist only inside the Control sheet formulas.
- Packing material cost build-up inputs (bottle and hanger rates, packing weights) as separate company inputs: Packing rates per bottle by volume are taken from the Costing rate table (rows 4-12), which is calculated inside the workings.
- Standard raw material rates per litre by product, as a separate company input: Standard rates are typed in Costing column AS and scaled to actual RM consumption.
- Explanation of the difference of Rs. 13,446,566.64 between Control net profit (C166) and profit before tax in the financial statements: Control C169 itself shows this difference. The workings Reco does not explain it.
- Decision on the reporting year of each file: Year labels conflict across the files. No year was chosen by the agent.
