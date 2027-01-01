# Denis Chem Lab Limited - company costing knowledge (draft)

Facts from the supplied Denis Chem Lab files.

- Company: Denis Chem Lab Limited, Block No. 457, Village Chhatral, Taluka Kalol, Dist. Gandhinagar, PIN 382729. CIN L24230GJ1980PLC003843. Single plant. (source: A1 C9, C17; A3 C9)
- Year not settled. The annexure header says 1 April 2017 to 31 March 2018, A1-A3 says 2016-17, Control 2017-18, Costing and Reco 2016-17, CRA-3 2017-18, and the financial statements are as at 31 March 2018. REVIEW D-YR-01. (source: 07c_year_labels.csv)
- The annexure links to 'Denis Costing 16-17 KJM.xlsx' and 'Excise Return Summary 1617.xlsx', which were not supplied. Annexure D1 has the same figures in its 2017-18 and 2016-17 columns. (source: Annexure external links; D1)
- In Control the primary allocation goes to 14 departments G-T. Salary row 46 has typed department amounts, the residual goes to Q; rows 47, 48, 50 follow the salary proportion; for fuel row 68 the typed part goes to J and the balance to O. (source: Control rows 46-50, 68)
- Secondary allocation: power by connected load x working days; borewell, RO, DM, boiler and ETP by percentages; WFI by the basis in Control row 198; factory overheads by conversion cost before utilities. (source: Control rows 175-206)
- Raw material cost: standard rate typed in Costing (AS) x volume x production, then scaled to raw material consumed in Control C26. Packing = rate from the rate table x production. (source: Costing columns AS, D, K, N; Control C26, C28)
- The CETA Wise sheet spreads the total conversion cost of the three plants over CETA groups by hours. Costing rows use each plant's own hourly rate. Group margins differ between the two, the total is the same. (source: CETA Wise rows 4-7; Costing conversion columns)
- The rebuild matches the workings: 0 Control differences, 0 of 2,616 Costing values differ, 0 of 56 CETA Wise values differ. Cost profit own -Rs. 1,11,33,811.53, job -Rs. 10,04,892.90; reconciliation financial profit Rs. 65,73,887.50. (source: outputs/denis_chem_lab)
- Annexure figures differ from the workings: D1 total margin Rs. 98,83,883.53, D2 financial profit Rs. 1,98,75,698.96. The workings Reco check is -Rs. 3,78,072.38, the annexure D2 check is Rs. 0.41. (source: Annexure D1, D2; Reco D34)
- In the financial statements profit before tax is Rs. 2,03,98,526.52 for the year ended 31 March 2018 and Rs. 1,96,75,698.89 previous year. Control C169 shows a difference of Rs. 1,34,46,566.64 between this PBT and Control C166. (source: P&L D19, F19; Cash Flow B8; Control C169)
- The workings have 40 error cells: Control 17 #REF! and 9 #DIV/0!, Costing 2 #REF! and 1 #VALUE!, CC Old 11 #DIV/0!. (source: 07b_error_cells.csv)
