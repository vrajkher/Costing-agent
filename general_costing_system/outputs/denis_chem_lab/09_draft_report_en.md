# Denis Chem Lab Limited, Chhatral, Kalol - Costing result (DRAFT FOR CMA REVIEW)

Period: Year not settled - the supplied files carry conflicting year labels (see REVIEW D-YR-01). Financial statements are as at 31 March 2018.

Prepared by the specialist costing agent with the method department_allocation_formulation_costing. This is a draft. It is not signed, filed or sent.

## Year labels conflict (REVIEW D-YR-01)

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

The agent did not choose a year. The annexure links to external workbooks named "Denis Costing 16-17 KJM.xlsx" and "Excise Return Summary 1617.xlsx", and its reconciliation items agree with the previous-year figures of the financial statements. See D-YR-02.

## What was rebuilt

1. Control allocation: primary allocation to 14 departments and secondary allocation of service departments. Cells that differ from the company Control sheet: 0.
2. Product costing: 2616 values compared with the company Costing sheet, 0 differ by more than Rs. 1.
3. CETA Wise summary: 4 groups rebuilt. See 05b_comparison_with_ceta_wise.csv.
4. Reconciliation of cost profit with financial profit.

Plant conversion cost rebuilt: Glass 4,25,29,908.37, Plastic 10,99,99,880.46, Aqua Pulse 8,33,45,829.18.

## Product groups (rebuilt from the workings, CETA Wise presentation)

| Product group | Production | Sold | Cost of sales ₹ | Net sales ₹ | Margin ₹ | Annexure D1 margin ₹ |
|---|---:|---:|---:|---:|---:|---:|
| Formulation - IV Fluids (Own) (3003 1000) | 11,17,136 | 11,12,997 | 1,86,96,142.06 | 1,84,40,421.00 | -2,55,721.06 | 77,466.84 |
| Formulation - IV Fluids (Own) (3003 2000) | 6,66,44,562 | 6,64,48,380 | 93,00,49,465.11 | 91,85,83,947.12 | -1,14,65,517.99 | 87,76,252.94 |
| Formulation - IV Fluids (Own) (3004 9085) | 61,06,827 | 60,59,658 | 13,39,44,438.53 | 13,45,31,866.06 | 5,87,427.53 | 1,18,248.13 |
| Formulation - IV Fluids (Job Work) (3004 9085) | 3,82,118 | 3,82,118 | 16,59,444.90 | 6,54,552.00 | -10,04,892.90 | 9,11,915.62 |
| Total | 7,42,50,643 | 7,40,03,153 | 1,08,43,49,490.60 | 1,07,22,10,786.17 | -1,21,38,704.43 | 98,83,883.53 |

The CETA Wise sheet spreads the total conversion cost of the three plants over the CETA groups by hours. The Costing rows use each plant's own hourly rate, so the margin of each group differs between the two sheets, but the total is the same.

## Reconciliation

| Item | Rebuilt ₹ | Workings Reco ₹ | Annexure D1/D2 ₹ |
|---|---:|---:|---:|
| Cost profit, own products | -1,11,33,811.53 | -1,11,33,811.53 | - |
| Cost profit, job work | -10,04,892.90 | -10,04,892.90 | - |
| Financial profit | 65,73,887.50 | 65,73,887.50 | 1,98,75,698.96 |
| Revised margin as per Control | 69,51,959.88 | 69,51,959.88 | 1,98,75,698.55 |
| Check (financial profit - revised margin) | -3,78,072.38 | -3,78,072.38 | 0.41 |

| Financial statements | ₹ |
|---|---:|
| P&L profit before tax, year ended 31 March 2018 | 2,03,98,526.52 |
| P&L profit before tax, previous year | 1,96,75,698.89 |
| Cash flow profit before tax, year ended 31 March 2018 | 2,03,98,526.52 |
| Cash flow profit before tax, previous year | 1,96,75,698.89 |
| Control C169 (typed PBT 20,398,526.52 - Control C166) | 1,34,46,566.64 |

## Rules

62 rules run. PASS 28, FAIL 14, REVIEW 10, INFO 10.

Error cells in the workings: 40, of which 19 are #REF!.

### Failed and review rules

| Rule | Status | Check | Expected | Actual | Note |
|---|---|---|---:|---:|---|
| R-IN-05 | REVIEW | The annexure links to external workbooks that were not supplied | - | - | Linked files: file:///C:\Users\Tejas-PC\Desktop\Denis%20Cost%20Audit%201617\Denis%20Costing%2016-17%20KJM.xlsx; file:///D:\Tejas%2022\Tejas\Cost%20Audit%20&amp;%20Compliance\2015-16\Denis%20Cost%20Audit%201516%20(11-02-16)%20Final\Denis%20Costing%2015-16%20KJM.xlsx; file:///C:\Users\Tejas-PC\Desktop\Denis%20Cost%20Audit%201617\Co%20Data\Excise%20Return%20Summary%201617.xlsx. The annexure figures are cached values from those files. |
| R-CTL-05 | REVIEW | Error cells in the workings (#REF!, #DIV/0!, #VALUE!) | 0.00 | 40.00 | 40 error cells, of which 19 are #REF!: Control!AB8 #REF!, Control!AD8 #REF!, Control!AE8 #REF!, Control!AB22 #REF!, Control!AC22 #REF!, Control!AD22 #REF!, Control!AE22 #REF!, Control!AB164 #REF!, Control!AC164 #REF!, Control!AD164 #REF!, Control!AE164 #REF!, Control!AB166 #REF!, Control!AC166 #REF!, Control!AD166 #REF!, Control!AE166 #REF!, Control!AA167 #REF!, Control!AB168 #REF!, Control!K544 #DIV/0!, Control!L544 #DIV/0!, Control!M544 #DIV/0!, Control!N544 #DIV/0!, Control!O544 #DIV/0!, Control!P544 #DIV/0!, Control!Q544 #DIV/0!, Control!S544 #DIV/0!, Control!T544 #DIV/0!, Costing!AQ313 #REF!, Costing!BE313 #REF!, Costing!BE317 #VALUE!, CC Old!C25 #DIV/0!, CC Old!D25 #DIV/0!, CC Old!E25 #DIV/0!, CC Old!F25 #DIV/0!, CC Old!G25 #DIV/0!, CC Old!H25 #DIV/0!, CC Old!I25 #DIV/0!, CC Old!J25 #DIV/0!, CC Old!K25 #DIV/0!, CC Old!L25 #DIV/0!, CC Old!M25 #DIV/0! |
| R-CTL-06 | REVIEW | The side block AB:AE of the Control sheet shows #REF! on the total rows | 0.00 | 16.00 | The side block cannot be rebuilt or checked. |
| R-PRD-08 | REVIEW | Selling overhead of all product rows = selling pool (F254) | 24,56,11,391.07 | 24,56,11,394.06 | The Costing sheet adds a fixed +4 to the job-work row AH300 and takes the job amount out before spreading the rest to row 21. The product rows still match the Costing sheet one by one. |
| R-REC-04 | FAIL | Workings Reco: financial profit (D32) = revised margin as per Control (D33); check D34 should be zero | 0.00 | -3,78,072.38 | The workings reconciliation does not close. |
| R-REC-05 | REVIEW | Annexure D2: financial profit = revised margin; check should be zero | 0.00 | 0.41 | Difference is small (about Rs. 0.41) but not zero. |
| R-REC-06 | FAIL | Annexure D2 revised margin = current Control revised margin (C166) | 69,51,959.88 | 1,98,75,698.55 | The annexure revised margin does not agree with the supplied workings Control sheet. |
| R-ANN-01-own_30031000 | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure D1 margin = workings CETA Wise margin | -2,55,721.06 | 77,466.84 |  |
| R-ANN-02-own_30031000 | FAIL | Formulation - IV Fluids (Own) (3003 1000): annexure B2 cost of sales = workings CETA Wise cost of sales | 1,86,96,142.06 | 1,93,80,980.76 |  |
| R-ANN-01-own_30032000 | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure D1 margin = workings CETA Wise margin | -1,14,65,517.99 | 87,76,252.94 |  |
| R-ANN-02-own_30032000 | FAIL | Formulation - IV Fluids (Own) (3003 2000): annexure B2 cost of sales = workings CETA Wise cost of sales | 93,00,49,465.11 | 96,05,19,274.76 |  |
| R-ANN-01-own_30049085 | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure D1 margin = workings CETA Wise margin | 5,87,427.53 | 1,18,248.13 |  |
| R-ANN-02-own_30049085 | FAIL | Formulation - IV Fluids (Own) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | 13,39,44,438.53 | 14,18,40,618.58 |  |
| R-ANN-01-job_30049085 | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure D1 margin = workings CETA Wise margin | -10,04,892.90 | 9,11,915.62 |  |
| R-ANN-02-job_30049085 | FAIL | Formulation - IV Fluids (Job Work) (3004 9085): annexure B2 cost of sales = workings CETA Wise cost of sales | 16,59,444.90 | 21,69,451.38 |  |
| R-ANN-03 | FAIL | Annexure D1 total margin = rebuilt total margin from the workings | -1,21,38,704.43 | 98,83,883.53 |  |
| R-ANN-04 | FAIL | Annexure D2 financial profit = workings Reco financial profit | 65,73,887.50 | 1,98,75,698.96 |  |
| R-ANN-05 | REVIEW | Annexure D1: the 2017-18 and 2016-17 columns hold different figures | different | same figures | The previous-year column repeats the current-year column. |
| R-FIN-02 | FAIL | Workings Reco financial profit = P&L profit before tax, year ended 31 March 2018 | 2,03,98,526.52 | 65,73,887.50 |  |
| R-FIN-03 | FAIL | Annexure D2 financial profit = P&L profit before tax, year ended 31 March 2018 | 2,03,98,526.52 | 1,98,75,698.96 |  |
| R-FIN-04 | REVIEW | Annexure D2 financial profit = previous-year P&L profit before tax | 1,96,75,698.89 | 1,98,75,698.96 | Shown to see which financial year the annexure figures are closer to. A difference does not by itself settle the year. |
| R-FIN-05 | REVIEW | Control C169 shows the difference between profit before tax and Control net profit C166 | 0.00 | 1,34,46,566.64 | No explanation of this difference is in the supplied files. |
| D-YR-01 | REVIEW | Year labels of the supplied files agree with each other | one year | conflicting labels | Annexure A4 header: For the Year : 1st April, 2017  to  31st March, 2018; Annexure D1 column headings: 2017-18 / 2016-17; Annexure A1 year: For the Year 2016-17; Annexure A1 reporting year start / end: 01-04-2016 to  31-03-2017; Workings Control: Year 2017-18; Workings Costing: Year 2016-17; Workings Reco: For the Year : 1st April, 2016  to  31st March, 2017; Workings Annx-I FG OK: AY 2017-18 / FY 2016-17; Form CRA-3 report: year label not read; Financial statements balance sheet: BALANCE SHEET AS AT 31ST MARCH, 2018; Trial balance: 1-Apr-2017 to 31-Mar-2018. The agent did not choose a year. |
| D-YR-02 | REVIEW | Annexure figures belong to the year in its header (1 April 2017 to 31 March 2018) | - | - | The annexure links to 'Denis Costing 16-17 KJM.xlsx' and 'Excise Return Summary 1617.xlsx'. Its D2 items (foreign exchange gain, sundry balances, rent, bad debts) and D4 paid-up capital agree with the previous-year figures in the financial statements, not with the year ended 31 March 2018. CMA to decide. |

## Inputs that are missing

- The workings workbook that the annexure links to ('Denis Costing 16-17 KJM.xlsx', folder 'Denis Cost Audit 1617'): The annexure figures are cached values of links to that workbook. The supplied workings give different CETA Wise values, so the annexure cannot be rebuilt from the supplied workings.
- Excise return summary 2016-17 ('Excise Return Summary 1617.xlsx'), linked from annexure B1 export sales: Needed to trace export quantity 4,484,369 bottles.
- Raw material consumption by material with quantity and rate, as used in annexure B2 (materials consumed): Workings RM sheet lists material names but no quantities or amounts. Only CETA-wise totals are available.
- Department-wise salary bases (the amounts typed in Control row 46) as a separate company input: Salary allocation bases exist only inside the Control sheet formulas.
- Packing material cost build-up inputs (bottle and hanger rates, packing weights) as separate company inputs: Packing rates per bottle by volume are taken from the Costing rate table (rows 4-12), which is calculated inside the workings.
- Standard raw material rates per litre by product, as a separate company input: Standard rates are typed in Costing column AS and scaled to actual RM consumption.
- Explanation of the difference of Rs. 13,446,566.64 between Control net profit (C166) and profit before tax in the financial statements: Control C169 itself shows this difference. The workings Reco does not explain it.
- Decision on the reporting year of each file: Year labels conflict across the files. No year was chosen by the agent.

## CMA review

The CMA should check every FAIL and REVIEW item, decide the year and the treatment, and only then approve. The agent does not sign or file.
