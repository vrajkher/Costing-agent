# Kothi Steel Limited, Godhra - Costing result (DRAFT FOR CMA REVIEW)

Period: 1 April 2017 to 31 March 2018. Prepared by the specialist costing agent. This is a draft. It is not signed, filed or sent.

## Flow

1. Inputs: trial balance, sales/excise/VAT/RM summary, sales ledgers, and the company workings (for quantities and allocation bases that are not in the input files).
2. Validation rules: 114 rules run. PASS 89, FAIL 8, REVIEW 9, INFO 8.
3. Cost-centre allocation rebuilt from the P&L column and allocation bases: 0 cells differ from the company Control sheet.
4. Product costing rebuilt and compared with the company Costing sheet: 184 values compared, 0 differ by more than Rs. 1.
5. Reconciliation of cost profit with financial profit.
6. This draft report and the CMA review list.

## Product costing (rebuilt)

| Product | Production MT | Cost of production ₹ | Sold MT | Cost of sales ₹ | Net sales ₹ | Margin ₹ |
|---|---:|---:|---:|---:|---:|---:|
| M.S. Ingots (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Casting (Godhra) | 173.480 | 60,28,658.52 | 173.480 | 61,37,935.95 | 61,56,951.00 | 19,015.05 |
| C.I. Mould (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Godhra) | 71,368.702 | 2,08,01,57,103.27 | 71,217.325 | 2,11,05,46,354.95 | 2,12,60,20,108.00 | 1,54,73,753.05 |
| CTD Bars (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Awakhal) | 11,666.813 | 33,80,79,039.89 | 11,577.570 | 34,04,75,844.55 | 34,35,89,931.00 | 31,14,086.45 |
| Billets (Mamsa) | 2,673.775 | 7,62,56,047.66 | 2,713.385 | 7,84,40,135.37 | 7,87,88,807.00 | 3,48,671.63 |
| TMT Bars (Mamsa) | 19,842.230 | 64,04,89,890.62 | 18,617.940 | 60,58,52,765.82 | 60,72,95,857.00 | 14,43,091.18 |
| Total | 1,05,725.000 | 3,14,10,10,739.96 | 1,04,299.700 | 3,14,14,53,036.64 | 3,16,18,51,654.00 | 2,03,98,617.36 |

## Reconciliation

| Item | ₹ |
|---|---:|
| Profit as per cost accounts | 2,03,98,617.36 |
| Add: incomes not considered in cost accounts | 22,84,583.00 |
| Less: expenses not considered in cost accounts | -13,85,634.00 |
| Stock valuation difference (finance - costing) | 70,63,559.64 |
| Profit as per financial accounts (rebuilt) | 2,83,61,126.00 |
| Profit as per financial accounts (books) | 2,83,61,126.00 |
| Difference | 0.00 |

## Failed and review rules

| Rule | Status | Check | Expected | Actual | Difference |
|---|---|---|---:|---:|---:|
| R-IN-06 | REVIEW | Plant of the billet sales ledger with quantity 2,808.74 MT is not named in the file | Mamsa (assumed earlier) | not stated | - |
| R-QTY-07 | FAIL | Opening finished stock: costing 467.7 MT vs tax audit report 468 MT | 468.000 | 467.700 | -0.300 |
| R-QTY-08 | FAIL | Issued for sales: costing 104,299.7 MT vs tax audit report 104,300 MT | 1,04,300.000 | 1,04,299.700 | -0.300 |
| R-QTY-12 | REVIEW | Godhra installed capacity: workings Proforma B says 66,000 MT, annexure B1 note 1 says 80,000 MT for 2017-18 | 80,000.000 | 66,000.000 | -14,000.000 |
| R-SAL-01-billets_g | FAIL | Billets Godhra: sales ledger quantity vs costing sold quantity | 71,217.325 | 71,280.500 | 63.175 |
| R-SAL-01-billets_m | REVIEW | Billets Mamsa: sales ledger quantity vs costing sold quantity | 2,713.385 | - | - |
| R-SAL-01-tmt | FAIL | TMT Bars: sales ledger quantity vs costing sold quantity | 18,617.940 | 18,545.340 | -72.600 |
| R-TB-21 | FAIL | Control P&L column 'Bonus' = trial balance (BONUS) | 5,53,250.000 | 5,53,350.000 | 100.000 |
| R-TB-49 | FAIL | Control P&L column 'Professional Tax' = trial balance (Professional Tax) | 100.000 | 2,500.000 | 2,400.000 |
| R-TB-50 | FAIL | Control P&L column 'Penalty' = trial balance (VAT Penalty) | 15,500.000 | 19,900.000 | 4,400.000 |
| R-TB-79 | REVIEW | Depreciation in Control cannot be traced to the trial balance | - | 3,36,37,873.000 | - |
| R-ALC-03 | REVIEW | Stores consumption % adds to 100% | 100.000 | 100.377 | 0.377 |
| R-ALC-07 | REVIEW | Policy: factory overheads allocated on conversion cost. Workings formula for Godhra products also includes raw material cost | conversion cost | includes RM | - |
| R-ALC-08 | REVIEW | RM cost weightage: label says 'based on quality of RM input' but also 'actually dependent/based on sales realisation rate' | - | - | - |
| R-ALC-09 | REVIEW | Closing finished stock valued at current year average cost plus extra amounts written into the formulas | 0 | 79,59,339.000 | - |
| R-YR-01 | FAIL | Workings sheets labelled 2016-17 while the annexure and policy are for 1 Apr 2017 to 31 Mar 2018 | 2017-18 | 2016-17 | - |
| R-POL-02 | REVIEW | Raw material purchase register / FIFO workings not supplied, so RM valuation cannot be rebuilt from inputs | - | - | - |

## Inputs that are missing

- Raw material purchase register / FIFO valuation workings: Needed to rebuild raw material consumption value independently. Plant-wise RM value is taken from the company Control sheet and summary.
- Raw material stock quantities (opening, purchases, sales, closing) by plant, as a separate company input: Only inside the workings Qty. sheet ('As per data provided by Co.'). Summary note says purchases were entered once for all plants.
- Production and finished goods stock quantities by product, as a separate company input: Only inside the workings Qty. sheet.
- Staff and worker numbers by cost centre, stores consumption %, power units and power allocation %: Allocation bases are only in Control rows 9-11 and 120-121.
- Depreciation schedule / fixed asset register: Depreciation is not a separate account in the trial balance.
- Opening finished goods stock values (previous year cost records): Taken from Costing column H of the workings.
- Mamsa billet sales ledger named as Mamsa: The unnamed ledger (2,808.74 MT) does not match Mamsa costing sales (2,713.385 MT).
- Explanation of 61.64 MT in Godhra billet quantity and of extra amounts added to closing stock values: Needed before the CMA can accept those adjustments.
- Tax audit report (only figures quoted inside the workings and annexure are available): The 0.3 MT difference cannot be traced to the original report.

## CMA review

The CMA should check every FAIL and REVIEW item, decide the treatment, and only then approve. The agent does not sign or file.
