# Kothi Steel Limited, Godhra — Input and Output Mapping

Year 2017-18 (1 April 2017 to 31 March 2018). Draft for CMA review. This document contains confidential company data.

The costing uses only the company data already given. No missing value has been filled in, and no CMA decision has been added. The 8 FAIL and 9 REVIEW findings remain as recorded from the given data.

This mapping follows `agent/costing_agent.py`, `rule_engine/rule_engine.py`, the source workbooks and the current output files. `Control!C17` means cell C17 on the Control sheet. A blank cell is shown as **Blank**; a recorded zero is shown as **0**. The program treats blank or non-numeric amounts as 0.

## Contents

1. Given input files
2. How to fill data and get results
3. Calculation inputs from 01_costing_workings.xlsx
4. Checking inputs from files 04 to 11
5. Reference inputs for checks
6. Output files and current results
7. Open FAIL and REVIEW items
8. Inputs not supplied

## 1. Given input files

All input files are in `data/company_source/`. The main costing calculations read file 01. Files 02 to 11 are used to check those calculations. Changing only the trial balance or a sales ledger therefore does not change the calculated cost profit.

| File | Sheets present | Fields used | Output |
|---|---|---|---|
| `01_costing_workings.xlsx` | `Qty.`, `Control`, `Costing`, `Reco`, `Proforma-A`, `B&C Ingots`, `Castings`, `C.I.Mould`, `B&C CTD Bars`, `Billets-G`, `Billets-A`, `Billets-M`, `TMT Bars-M`, `Proforma-D`, `Proforma-E`, `List` | Qty.: material and product quantities, raw-material weights, runner and riser values. Control: expenses, sales, depreciation and allocation bases. Costing: opening stock values and closing-stock formulas. Reco, Proforma-E and Billets-G: reference checks. Year labels are scanned in every sheet. | `03_cost_centre_allocation_rebuilt.csv`, `04_product_costing_rebuilt.csv`, `05_comparison_with_company_costing.csv`, `06_reconciliation.csv`, `07_rule_results.csv` |
| `02_cost_audit_annexure.xlsx` | `A4`, `B1`, `B2 Ingots`, `B2 Casting`, `B2 CTD Bar`, `B2 C I Mould`, `B2 Billets`, `B2 TMT`, `Part-C NA`, `C1`, `Part C (2)`, `Part C (2A,B,C)`, `D1`, `D2`, `D3`, `D4`, `D5`, `D6` | B1: production and plant figures. D1: margins. D2: financial profit and stock difference. | `07_rule_results.csv` |
| `03_cost_accounting_policy_converted.xlsx` | `A1`, `A2`, `A3` | A3: FIFO raw-material policy text. Other policy text is cited for reference. | `07_rule_results.csv` |
| `03_cost_accounting_policy.xls` | Original policy workbook | Preserved original. The program reads the converted .xlsx copy. | No direct output |
| `04_input_trial_balance.xlsx` | `Trial Balance` | A: account name; B: opening balance; C: debit; D: credit; E: closing balance. | `02_trial_balance_vs_control.csv`, `07_rule_results.csv` |
| `05_input_sales_excise_vat_rm_summary.xlsx` | `Print` | C: product and notes; F: quantity; G: net sales; H: excise and raw-material consumption. | `07_rule_results.csv` |
| `06_input_godhra_billet_and_casting_sales.xlsx` | `Billet Godhra`, `Sales of Casting` | Sales transactions in columns A–E and H–K; see section 4.2. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `07_input_godhra_billet_sales.xlsx` | `Billet Godhra` | Sales transactions in columns A–E and H–K; see section 4.2. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `08_input_awakhal_billet_sales.xlsx` | `Sales Of Billet` | Sales transactions in columns A–E and H–K; see section 4.2. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `09_input_billet_sales_plant_not_named.xlsx` | `Sales Of Billet` | Sales transactions in columns A–E and H–K; see section 4.2. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `10_input_combined_billet_sales.xlsx` | `Sales Of Billet` | Sales transactions in columns A–E and H–K; see section 4.2. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |
| `11_input_tmt_sales.xlsx` | `Sales of TMT` | Sales transactions in columns A–E and H–K; see section 4.2. | `01_inputs_sales_ledgers.csv`, `07_rule_results.csv` |

`data/company_source/SHA256SUMS` stores the original file checksums. The agent calculates its own checksums and writes them to `08_costing_result.json`; it does not compare them with SHA256SUMS. Knowledge base and rule catalogue documents are stored with the system, but the agent calculates from the workbooks and the checks written in `rule_engine/rule_engine.py`.

## 2. How to fill data and get results

1. Keep the original files in `data/company_source/` unchanged. To use different or additional data, copy all 11 .xlsx files to a separate folder with the same file names.
2. Fill the cells listed in sections 3–5. Keep sheet names, columns and row numbers the same; most cells and allocation methods are fixed in the program.
3. Enter quantities in metric tonnes (MT) and amounts in rupees. Enter percentages as 6 for 6%, not 0.06. Follow the positive or negative signs shown for each sheet.
4. If Excel formulas or values linked to them change, open the workbook in Excel or LibreOffice, recalculate and save it. The program reads the value saved with each formula and does not recalculate Excel formulas itself.
5. Run one of the commands below from `/workspace/kothi-steel-costing-system/`.

Run with the given data:

```bash
python3 agent/costing_agent.py
```

Run with a separate copy of the data and write to a separate output folder:

```bash
python3 agent/costing_agent.py --data /path/to/copied_data --out /path/to/new_outputs
```

Some comparison values and adjustments are fixed in the program, such as total production of 105,725 MT, installed capacities, and the 61.64 MT adjustment for Godhra billets. Editing a workbook does not change those fixed program values.

## 3. Calculation inputs from 01_costing_workings.xlsx

Every sheet in this section is in `data/company_source/01_costing_workings.xlsx`.

### 3.1 Raw-material quantities — Qty.

Unit: MT. Enter opening stock and purchases as positive numbers. Enter raw-material sales and closing stock as negative numbers, as in the given sheet.

| Plant | Opening stock, row 11 | Purchases, row 13 | Sales, row 14 (negative) | Closing stock, row 16 (negative) | Output |
|---|---|---|---|---|---|
| Godhra | `C11`: 9,498.02 | `C13`: 72,679.57 | `C14`: -1,548.6 | `C16`: -6,121.45 | `08_costing_result.json`: `quantities.rm_consumed`, `rm_consumed_by_product`, `burning_loss`; `07_rule_results.csv` |
| CTD Bars | `G11`: 0 | `G13`: 0 | `G14`: Blank (not read) | `G16`: 0 (not read) | `08_costing_result.json`: CTD consumption = G11 + G13; `07_rule_results.csv` |
| Awakhal | `H11`: 970.295 | `H13`: 12,144.01 | `H14`: -134.805 | `H16`: -944.02 | `08_costing_result.json`: `quantities.rm_consumed`, `rm_consumed_by_product`, `burning_loss`; `07_rule_results.csv` |
| Mamsa | `I11`: 840.81 | `I13`: 24,483.64 | `I14`: -20.79 | `I16`: -1,017.505 | `08_costing_result.json`: `quantities.rm_consumed`, `rm_consumed_by_product`, `burning_loss`; `07_rule_results.csv` |
| Company total | `K11`: 11,309.125 | `K13`: 1,09,307.22 | `K14`: -1,704.195 | `K16`: -8,082.975 | `07_rule_results.csv`: R-QTY-01, R-QTY-02, R-QTY-03; `08_costing_result.json`: `quantities.rm_consumed.company` |

Raw material consumed = opening + purchases − sales − closing. Godhra and Mamsa consumption is divided among products by production quantity. Burning loss = raw material consumed − production. Calculated raw-material quantities are stored in 08; they are not compared cell by cell in 05.

### 3.2 Production, finished stock and raw-material weights — Qty.

| Product | Production MT, row 34 | Opening stock MT, row 36 | Closing stock MT, row 38 (negative) | Raw-material cost weight, row 65 | Output |
|---|---|---|---|---|---|
| M.S. Ingots (Godhra) | `D34`: 0 | `D36`: 0 | `D38`: 0 | `D65`: 1 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| Casting (Godhra) | `E34`: 173.48 | `E36`: 0 | `E38`: 0 | `E65`: 1.085 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| C.I. Mould (Godhra) | `F34`: 0 | `F36`: 0.6 | `F38`: -0.6 | `F65`: 1.2 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| Billets (Godhra) | `H34`: 71,368.702 | `H36`: 174.51 | `H38`: -325.887 | `H65`: 0.867 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| CTD Bars (Godhra) | `G34`: 0 | `G36`: 10.28 | `G38`: -10.28 | `G65`: 0.75 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; The weight does not change this product's raw-material cost |
| Billets (Awakhal) | `I34`: 11,666.813 | `I36`: 37.39 | `I38`: -126.633 | `I65`: 1 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; The weight does not change this product's raw-material cost |
| Billets (Mamsa) | `J34`: 2,673.775 | `J36`: 67.165 | `J38`: -27.555 | `J65`: 0.979 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |
| TMT Bars (Mamsa) | `K34`: 19,842.23 | `K36`: 177.755 | `K38`: -1,402.045 | `K65`: 1.16 | `04_product_costing_rebuilt.csv`: `production_qty`, `opening_qty`, `closing_qty`, `sold_qty`, `cost_of_production`, `margin`; `04_product_costing_rebuilt.csv`: `rm_cost` |

Sold quantity = production + opening stock − closing stock. Closing stock H38 contains `-264.247-61.64`; the reason for 61.64 MT is not supplied.

Godhra and Mamsa raw-material cost is shared by production × weight. Weight label: `Qty.!B65` = RM Cost Weightage based on quality of RM Input. But this is actually dependent/based on sales realisation rate → `07_rule_results.csv`: R-ALC-08.

### 3.3 Allocation bases — Control

| Cost centre | Staff, row 9 | Workers, row 10 | Stores consumption %, row 11 | Output |
|---|---|---|---|---|
| G — Godhra Rolling Mill (CTD Bars) | `G9`: 0 | `G10`: 0 | `G11`: 0 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Rolling Mill (CTD Bars); `04_product_costing_rebuilt.csv` |
| H — Godhra Plant | `H9`: 15 | `H10`: 18 | `H11`: 74.8775 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Plant (Ingots, CI Mould, Casting, Billets); `04_product_costing_rebuilt.csv` |
| I — Shreejal Plant, Awakhal | `I9`: 2 | `I10`: 6 | `I11`: 6 | `03_cost_centre_allocation_rebuilt.csv`: Shreejal Plant, Awakhal (Billets); `04_product_costing_rebuilt.csv` |
| J — Narmada Plant, Mamsa | `J9`: 2 | `J10`: 7 | `J11`: 4 | `03_cost_centre_allocation_rebuilt.csv`: Narmada Plant, Mamsa (Billets & TMT); `04_product_costing_rebuilt.csv` |
| K — Godhra Power | `K9`: 5 | `K10`: 2 | `K11`: 4.5 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Power; `04_product_costing_rebuilt.csv` |
| L — Godhra Factory Overheads | `L9`: 10 | `L10`: 3 | `L11`: 11 | `03_cost_centre_allocation_rebuilt.csv`: Godhra Factory Overheads; `04_product_costing_rebuilt.csv` |
| M — Common Admin Overheads | `M9`: 15 | `M10`: 0 | `M11`: 0 | `03_cost_centre_allocation_rebuilt.csv`: Common Admin Overheads; `04_product_costing_rebuilt.csv` |
| N — Common Selling & Distribution Overheads | `N9`: 2 | `N10`: 0 | `N11`: 0 | `03_cost_centre_allocation_rebuilt.csv`: Common Selling & Distribution Overheads; `04_product_costing_rebuilt.csv` |
| O — Common Financial Overheads | `O9`: Blank | `O10`: Blank | `O11`: Blank | `03_cost_centre_allocation_rebuilt.csv`: Common Financial Overheads; `04_product_costing_rebuilt.csv` |

Totals: staff 51, workers 36, stores 100.3775%. Control rows 17 and 19 use staff numbers. Rows 20 and 21 use staff + workers; their Mamsa share follows Mamsa's salary share. Stores (row 25) are divided by the actual total of the stores percentages.

| Location in Control | What to fill | Current value | Output and result |
|---|---|---|---|
| `F120` | Total power units, purchased and own generated | 7,16,17,200 | Loaded by the program, but not used in any calculation or written to an output. |
| `G121, L121, M121` | Power allocation % to Godhra Rolling Mill, factory overheads and administration | `G121` = 0; `L121` = 2.05; `M121` = 0.5351 | `04_product_costing_rebuilt.csv`: `power`, `factory_oh`, `admin`; `07_rule_results.csv`: R-ALC-04, R-ALC-05 |
| `H121` | Godhra Plant power %, calculated | 97.4149 | The program calculates 100 − G121 − L121 − M121; it does not take this value from H121. |

### 3.4 Expenses, depreciation, sales and other income — Control

Fill column C with the total profit-and-loss amount, column D with the part not included in costing, and column E with the amount treated directly. Expenses are positive; sales and other income are negative. The program calculates F = C − D − E, except raw materials in row 13. Allocation destinations below are fixed in the program. Every row below is written to `03_cost_centre_allocation_rebuilt.csv`.

| Row | Item | C — P&L ₹ | D — Not for costing ₹ | E — Direct treatment ₹ | Allocation | Further outputs (file numbers) |
|---|---|---|---|---|---|---|
| 13 | Raw Materials - Total | 2,41,37,10,135 | Blank (not an input here) | 1,60,15,23,643.5 (not an input here) | Godhra E13 = C13 − I13 − J13; `I13` = 27,97,88,989; `J13` = 53,23,97,502.5 | 04 `rm_cost`; 07 R-TB-13, R-POL-04, R-POL-05 |
| 15 | Share Trading | 0 | 0 | Blank | No allocation to cost centres | 03 allocation; no separate direct product field |
| 17 | Salaries & Wages | 83,65,966 | Blank | Blank | Staff numbers; H gets remainder | 04 `salaries`; K → power to G/H/L/M; 04; L → factory overheads; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-17 |
| 18 | Director Salary | 3,60,000 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-18 |
| 19 | PF and Leave Encashments | 11,58,971 | Blank | Blank | Staff numbers; H gets remainder | 04 `salaries`; K → power to G/H/L/M; 04; L → factory overheads; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-19 |
| 20 | Staff and Labour Welfare | 17,002 | Blank | Blank | Staff + workers; J by salary ratio; H gets remainder | 04 `salaries`; K → power to G/H/L/M; 04; L → factory overheads; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-20 |
| 21 | Bonus | 5,53,350 | Blank | Blank | Staff + workers; J by salary ratio; H gets remainder | 04 `salaries`; K → power to G/H/L/M; 04; L → factory overheads; 04 `factory_oh`; 04 `admin`; 04 `selling`; 02; 07 R-TB-21 |
| 22 | Gratuity | 60,688 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-22 |
| 25 | Stores & Spares | 12,63,59,641 | Blank | Blank | Stores consumption % | 04 `stores`; K → power to G/H/L/M; 04; L → factory overheads; 04 `factory_oh`; 04 `admin`; 04 `selling`; 07 R-TB-25 |
| 26 | Power | 54,21,51,921 | Blank | Blank | `I26` = 4,75,29,764; `J26` = 13,38,12,165; K gets remainder | 04 `power`; K → power to G/H/L/M; 04; 02; 07 R-TB-26 |
| 27 | Fuel - Furnace Oil / Diesel (Truck) | 30,50,005 | Blank | Blank | 50% L, 50% N | L → factory overheads; 04 `factory_oh`; 04 `selling`; 02; 07 R-TB-27 |
| 28 | Labour Charges # (Godhra Plant) | 6,13,920 | Blank | Blank | H | 04 `salaries` (Godhra), `direct_expenses` (CTD); 02; 07 R-TB-28 |
| 29 | Donations & Gifts | 1,06,800 | 1,06,800 | Blank | No allocation to cost centres | 06: D → `expenses_not_in_cost`; 02; 07 R-TB-29 |
| 30 | Rates & Taxes | 8,84,364 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-30 |
| 31 | Legal & Professional Charges | 8,27,921 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-31 |
| 32 | Hire charges of lifting crane | 0 | Blank | Blank | L | L → factory overheads; 04 `factory_oh` |
| 33 | Repairs & Maintenance - Plant | 8,20,665 | Blank | Blank | H | 04 `repairs`; 02; 07 R-TB-33 |
| 34 | Repairs & Maintenance - Others | 0 | Blank | Blank | M | 04 `admin` |
| 35 | Copensation Cess | 4,24,632 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-35 |
| 36 | Water Exps. | 3,28,370 | Blank | Blank | L | L → factory overheads; 04 `factory_oh`; 02; 07 R-TB-36 |
| 37 | Rent of portacryo tank - Godhra | 2,96,815 | Blank | Blank | L | L → factory overheads; 04 `factory_oh`; 02; 07 R-TB-37 |
| 38 | Travelling Exps. | 0 | Blank | Blank | M | 04 `admin` |
| 39 | Audiror's Remuneration | 29,500 | Blank | Blank | M | 04 `admin` |
| 40 | Telephone, Postage, Communication | 1,53,638 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-40 |
| 41 | Insurance Charges | 7,61,347 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-41 |
| 42 | Freight & Octroi on Sales | 71,91,354 | Blank | Blank | N | 04 `selling`; 02; 07 R-TB-42 |
| 43 | Loss on Sale of Vehicles & Fixed Asstes | 8,54,105 | 8,54,105 | Blank | No allocation to cost centres | 06: D → `expenses_not_in_cost` |
| 44 | Bank Charges & Commission | 30,77,195 | Blank | Blank | O | 04 `finance`; 02; 07 R-TB-44 |
| 45 | Misc. Exps. | 0 | Blank | Blank | M | 04 `admin` |
| 46 | Insurance Charges - Marine | 0 | Blank | 0 | No allocation to cost centres | 03 allocation; no separate direct product field |
| 47 | Discount & Commission | 0 | Blank | 0 | No allocation to cost centres | 03 allocation; no separate direct product field |
| 48 | Freight - Misc. | 0 | Blank | Blank | N | 04 `selling` |
| 49 | Professional Tax | 2,500 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-49, R-TB-49b |
| 50 | Penalty | 19,900 | Blank | Blank | M | 04 `admin`; 06: D → `expenses_not_in_cost`; 02; 07 R-TB-50, R-TB-50b |
| 51 | Swachh Bharat Cess 0.5% & KKC | 1,84,628 | Blank | Blank | M | 04 `admin`; 02; 07 R-TB-51 |
| 52 | Rent - Land | 5,000 | Blank | Blank | L | L → factory overheads; 04 `factory_oh` |
| 53 | Sales Tax - Purchase | 0 | Blank | 0 | No allocation to cost centres | 03 allocation; no separate direct product field |
| 54 | Vat Exps. | 0 | Blank | Blank | N | 04 `selling` |
| 55 | Advt. Exps. | 15,000 | Blank | Blank | N | 04 `selling`; 02; 07 R-TB-55 |
| 56 | Income Tax exps. | 22,860 | 22,860 | Blank | No allocation to cost centres | 06: D → `expenses_not_in_cost`; 02; 07 R-TB-56 |
| 57 | Interest on Excise duty & Income tax | 0 | Blank | Blank | O | 04 `finance`; 06: D → `expenses_not_in_cost` |
| 58 | Security Expenses | 27,26,321 | Blank | Blank | `I58` = 3,42,000; `J58` = 1,71,000; L gets remainder | 04 `factory_oh` (Awakhal, Mamsa); L → factory overheads; 04 `factory_oh`; 02; 07 R-TB-58 |
| 59 | Interest | 3,15,34,935 | Blank | Blank | O | 04 `finance`; 02; 07 R-TB-59 |
| 60 | Rent - Shreejal Plant - Awakhal | 60,15,000 | Blank | Blank | I | 04 `direct_expenses`; 02; 07 R-TB-60 |
| 61 | Rent - Narmada Plant - Mamsa | 4,49,34,000 | Blank | Blank | J | 04 `direct_expenses`; 02; 07 R-TB-61 |
| 62 | Vehicle Exps. | 0 | Blank | Blank | M | 04 `admin` |
| 63 | Bed Debt  /  Balance W/Off | 0 | 0 | Blank | No allocation to cost centres | 03 allocation; no separate direct product field |
| 64 | Preliminary Expenses Written Off | 0 | 0 | Blank | No allocation to cost centres | 03 allocation; no separate direct product field |
| 65 | Shortage Of Finished Goods | 1,89,015 | Blank | Blank | N | 04 `selling`; 02; 07 R-TB-65 |
| 66 | Service Tax on Freight Outward | 0 | Blank | Blank | N | 04 `selling` |
| 69 | Excise on Ingots | 0 | Blank | 0 | No allocation to cost centres | 04 `net_sales` |
| 70 | Excise on Castings | 1,43,235 | Blank | 1,43,235 | No allocation to cost centres | 04 `net_sales`; 07 R-TB-96 |
| 71 | Excise on CI Moulds | 0 | Blank | 0 | No allocation to cost centres | 04 `net_sales` |
| 72 | Excise on CTD Bars | 0 | Blank | 0 | No allocation to cost centres | 04 `net_sales` |
| 73 | Excise Expenses | 0 | Blank | Blank | No allocation to cost centres | 03 allocation; no separate direct product field |
| 74 | Excise on Billets | 6,89,45,351 | Blank | 5,63,57,675 | `I74` = 89,23,521; `J74` = 36,64,155 | 04 `net_sales`; 07 R-TB-99 |
| 75 | Excise on TMT Bars (Mamsa Plant) | 2,08,41,348 | Blank | Blank | J | 04 `net_sales`; 07 R-TB-100 |
| 76 | Excise on RM Sales | 0 | Blank | 0 | `I76` = 0 | 04 `rm_cost` |
| 80 | Depreciation Building Shed | 22,55,328 | Blank | Blank | L | L → factory overheads; 04 `factory_oh`; 07 R-TB-79 |
| 81 | Depreciation Plant & Machinery | 2,04,48,995 | Blank | Blank | H | 04 `depreciation`; 07 R-TB-79 |
| 82 | Depreciation Furniture | 142 | Blank | Blank | M | 04 `admin`; 07 R-TB-79 |
| 83 | Depreciation Electrical Installations | 64,45,840 | Blank | Blank | K | K → power to G/H/L/M; 04; 07 R-TB-79 |
| 84 | Depreciation Office Equipments | 3,48,209 | Blank | Blank | M | 04 `admin`; 07 R-TB-79 |
| 85 | Depreciation Vehicles | 26,44,593 | Blank | Blank | M | 04 `admin`; 07 R-TB-79 |
| 86 | Depreciation Tractor, Crane | 9,18,504 | Blank | Blank | N | 04 `selling`; 07 R-TB-79 |
| 87 | Depreciation Weighing Scales | 70,362 | Blank | Blank | N | 04 `selling`; 07 R-TB-79 |
| 88 | Depreciation Security Equipments | 967 | Blank | Blank | L | L → factory overheads; 04 `factory_oh`; 07 R-TB-79 |
| 89 | Depreciation Laboratory Equipments | 71,537 | Blank | Blank | L | L → factory overheads; 04 `factory_oh`; 07 R-TB-79 |
| 90 | Depreciation Computer | 31,527 | Blank | Blank | M | 04 `admin`; 07 R-TB-79 |
| 91 | Depreciation Rolling Mill | 4,01,869 | 4,01,869 | Blank | No allocation to cost centres | 06: D → `expenses_not_in_cost`; 07 R-TB-79 |
| 95 | Ingots | 0 | Blank | 0 | No allocation to cost centres | 04 `net_sales` |
| 96 | Castings | -63,00,186 | Blank | -63,00,186 | No allocation to cost centres | 04 `net_sales`; 02; 07 R-TB-96 |
| 97 | C.I.Mould | 0 | Blank | 0 | No allocation to cost centres | 04 `net_sales` |
| 98 | CTD Bars | 0 | Blank | 0 | No allocation to cost centres | 04 `net_sales` |
| 99 | Billets | -2,61,73,44,197 | Blank | -2,18,23,77,783 | `I99` = -35,25,13,452; `J99` = -8,24,52,962; H gets remainder | 04 `net_sales`; 02; 07 R-TB-99 |
| 100 | TMT Bars | -62,81,37,205 | Blank | Blank | J = C100 | 04 `net_sales`; 02; 07 R-TB-100 |
| 101 | Others Scrap sales (P&M) | -19,94,075 | -19,94,075 | Blank | No allocation to cost centres | 06: D → `incomes_not_in_cost`; 07 R-TB-102 |
| 102 | Raw Materials | -3,25,06,835 | Blank | -2,89,31,083.15 | `I102` = -35,75,751.85; `J102` = 0; H gets remainder (existing I102 is 11% of C102) | 04 `rm_cost`; 07 R-TB-102 |
| 106 | Interest Receipt | -5,78,314 | Blank | Blank | O | 04 `finance`; 02; 07 R-TB-106 |
| 107 | VAT Refund | 0 | 0 | Blank | No allocation to cost centres | 06: D → `incomes_not_in_cost` |
| 108 | Amt written off | -2,90,508 | -2,90,508 | Blank | No allocation to cost centres | 06: D → `incomes_not_in_cost` |
| 109 | Profit on Sale of Vehicles/Assets | 0 | 0 | Blank | No allocation to cost centres | 06: D → `incomes_not_in_cost` |
| 110 | Interest Others | 0 | Blank | Blank | O | 04 `finance` |
| 111 | Misc. Income | 0 | 0 | Blank | No allocation to cost centres | 06: D → `incomes_not_in_cost` |
| 112 | Stock Increase / Decrease (-/+) | -6,25,85,077 | -6,25,85,077 | Blank | No allocation to cost centres | 06: D → `stock_increase_finance` |

Product costing does not take every cost-centre amount directly as a separate cost element. The totals of all allocated rows are also used to distribute factory overheads between Godhra centres. Rows 23 (employees) and 92 (depreciation) are subtotals calculated by the program; do not enter them as separate expenses. The company's existing Control allocations are read for comparison (R-ALC-01).

Raw-material cost pools use the recalculated Control rows: Godhra = E13 + E102 + E76; Awakhal = I13 + I102 + I76; Mamsa = J13 + J102 + J76.

### 3.5 Product net sales — Control

| Product | Sales ₹ | Excise ₹ | Net sales = −(sales + excise) ₹ | Output |
|---|---|---|---|---|
| M.S. Ingots (Godhra) | `Control!C95`: 0 | `Control!C69`: 0 | 0.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R31` |
| Casting (Godhra) | `Control!C96`: -63,00,186 | `Control!C70`: 1,43,235 | 61,56,951.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R32` |
| C.I. Mould (Godhra) | `Control!C97`: 0 | `Control!C71`: 0 | 0.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R33` |
| Billets (Godhra) | `Control!E99`: -2,18,23,77,783 | `Control!E74`: 5,63,57,675 | 2,12,60,20,108.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R34` |
| CTD Bars (Godhra) | `Control!C98`: 0 | `Control!C72`: 0 | 0.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R38` |
| Billets (Awakhal) | `Control!I99`: -35,25,13,452 | `Control!I74`: 89,23,521 | 34,35,89,931.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R40` |
| Billets (Mamsa) | `Control!J99`: -8,24,52,962 | `Control!J74`: 36,64,155 | 7,87,88,807.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R42` |
| TMT Bars (Mamsa) | `Control!J100`: -62,81,37,205 | `Control!J75`: 2,08,41,348 | 60,72,95,857.00 | `04_product_costing_rebuilt.csv` `net_sales`, `selling`, `margin`; `05_comparison_with_company_costing.csv` `Costing!R44` |

Godhra billet net sales read the saved values of Control E99 and E74 directly. If billet sales or excise change, recalculate and save those Excel formulas as well.

### 3.6 Finished-goods stock values — Costing

| Product | Opening stock value ₹ | Closing stock cell | Existing closing-stock formula | Extra amount read ₹ | Output |
|---|---|---|---|---|---|
| M.S. Ingots (Godhra) | `Costing!H31`: 0 | `Costing!J31` | 0 | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Casting (Godhra) | `Costing!H32`: 0 | `Costing!J32` | `=(F32+H32)/(E32+G32)*I32` | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| C.I. Mould (Godhra) | `Costing!H33`: 18,903.9535 | `Costing!J33` | `=(F33+H33)/(E33+G33)*I33` | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Billets (Godhra) | `Costing!H34`: 41,69,246.2392 | `Costing!J34` | `=(F34+H34)/(E34+G34)*I34+1890000` | 18,90,000.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| CTD Bars (Godhra) | `Costing!H38`: 3,23,815.7657 | `Costing!J38` | `=(F38+H38)/(E38+G38)*I38` | 0.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Billets (Awakhal) | `Costing!H40`: 8,45,399.192 | `Costing!J40` | `=(F40+H40)/(E40+G40)*I40+850000` | 8,50,000.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| Billets (Mamsa) | `Costing!H42`: 17,71,649.0074 | `Costing!J42` | `=(F42+H42)/(E42+G42)*I42+200000` | 2,00,000.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |
| TMT Bars (Mamsa) | `Costing!H44`: 47,87,494.0766 | `Costing!J44` | `=(F44+H44)/(E44+G44)*I44+(3580*1402.05)` | 50,19,339.00 | `04_product_costing_rebuilt.csv` `opening_value`, `closing_value`, `closing_extra`, `cogs`, `margin`; `06_reconciliation.csv` |

Average cost per MT = (cost of production + opening stock value) ÷ (production + opening stock quantity). Closing value = average cost × closing quantity + extra amount. Cost of goods sold = cost of production + opening stock value − closing value.

The program reads only the extra addition from the text of the column J formula. Keep the existing form, for example `=(F34+H34)/(E34+G34)*I34+1890000`. Total extra amount: ₹79,59,339. It is included as given; R-ALC-09 remains REVIEW.

Subsequent allocation: administration overheads are shared by cost of goods sold; selling overheads by net sales; financial overheads by cost of goods sold + administration + selling. Cost of sales = cost of goods sold + administration + selling + finance. Margin = net sales − cost of sales.

### 3.7 Reconciliation inputs

| Location | Meaning | Current value ₹ | Output |
|---|---|---|---|
| `Qty.!D45` | Runners and risers: opening value in column D | `D45` = 0 | `06_reconciliation.csv` `stock_increase_costing` |
| `Qty.!D51` | Runners and risers: closing value in column D | `D51` = 0 | `06_reconciliation.csv` `stock_increase_costing` |
| `Qty.!H45` | Runners and risers: opening value in column H | `H45` = 1,21,380 | `06_reconciliation.csv` `stock_increase_costing` |
| `Qty.!H51` | Runners and risers: closing value in column H | `H51` = 1,21,380 | `06_reconciliation.csv` `stock_increase_costing` |
| `Control!D107, D108, D101, D109, D111` | Income not included in costing | `D107` = 0; `D108` = -2,90,508; `D101` = -19,94,075; `D109` = 0; `D111` = 0 | `06_reconciliation.csv` `incomes_not_in_cost` |
| `Control!D29, D43, D56, D57, D91, D50` | Expenses not included in costing | `D29` = 1,06,800; `D43` = 8,54,105; `D56` = 22,860; `D57` = Blank; `D91` = 4,01,869; `D50` = Blank | `06_reconciliation.csv` `expenses_not_in_cost` |
| `Control!D112` | Stock increase/decrease per financial accounts | `D112` = -6,25,85,077 | `06_reconciliation.csv` `stock_increase_finance`, `stock_valuation_difference` |
| `Control!C114` | Financial profit per books; saved workbook result | `C114` = 2,83,61,126 | `06_reconciliation.csv` `financial_profit_books`, `difference`; `07_rule_results.csv` R-REC-01, R-REC-03 |

Rebuilt financial profit = cost profit + income not in costing − expenses not in costing + (financial stock increase − costing stock increase).

## 4. Checking inputs from files 04 to 11

### 4.1 Trial balance — 04_input_trial_balance.xlsx, Trial Balance

Enter accounts from row 11 onward: A = account name, B = opening balance, C = debit, D = credit, E = closing balance. Debit balances are positive and credit balances are negative. Keep account names exactly as given. Accounts are found by name; if a name repeats, only the first one is used. The grand total check reads C183 and D183.

| Trial balance account | Current value ₹ | Compared with | Output |
|---|---|---|---|
| `A173`: Salary | `E173`: 14,59,234 | `Control!C17` | `02_trial_balance_vs_control.csv`: Control row 17; `07_rule_results.csv`: R-TB-17 |
| `A180`: Wages | `E180`: 69,06,732 | `Control!C17` | `02_trial_balance_vs_control.csv`: Control row 17; `07_rule_results.csv`: R-TB-17 |
| `A138`: Directors Salary | `E138`: 3,60,000 | `Control!C18` | `02_trial_balance_vs_control.csv`: Control row 18; `07_rule_results.csv`: R-TB-18 |
| `A141`: Employers Contribution to PF | `E141`: 7,62,939 | `Control!C19` | `02_trial_balance_vs_control.csv`: Control row 19; `07_rule_results.csv`: R-TB-19 |
| `A159`: Leave Encashment | `E159`: 1,86,624 | `Control!C19` | `02_trial_balance_vs_control.csv`: Control row 19; `07_rule_results.csv`: R-TB-19 |
| `A140`: Employers Contribution to ESIC | `E140`: 2,09,408 | `Control!C19` | `02_trial_balance_vs_control.csv`: Control row 19; `07_rule_results.csv`: R-TB-19 |
| `A176`: Staff Welfare | `E176`: 17,002 | `Control!C20` | `02_trial_balance_vs_control.csv`: Control row 20; `07_rule_results.csv`: R-TB-20 |
| `A135`: BONUS | `E135`: 5,53,250 | `Control!C21` | `02_trial_balance_vs_control.csv`: Control row 21; `07_rule_results.csv`: R-TB-21 |
| `A144`: Gratuity | `E144`: 60,688 | `Control!C22` | `02_trial_balance_vs_control.csv`: Control row 22; `07_rule_results.csv`: R-TB-22 |
| `A128`: Power Charges | `E128`: 54,21,51,921 | `Control!C26` | `02_trial_balance_vs_control.csv`: Control row 26; `07_rule_results.csv`: R-TB-26 |
| `A137`: Diesel Expenses | `E137`: 30,50,005 | `Control!C27` | `02_trial_balance_vs_control.csv`: Control row 27; `07_rule_results.csv`: R-TB-27 |
| `A158`: Labour Charges | `E158`: 6,13,920 | `Control!C28` | `02_trial_balance_vs_control.csv`: Control row 28; `07_rule_results.csv`: R-TB-28 |
| `A143`: Gift & Donation | `E143`: 1,06,800 | `Control!C29` | `02_trial_balance_vs_control.csv`: Control row 29; `07_rule_results.csv`: R-TB-29 |
| `A165`: Rates & Taxes | `E165`: 8,84,363.95 | `Control!C30` | `02_trial_balance_vs_control.csv`: Control row 30; `07_rule_results.csv`: R-TB-30 |
| `A160`: Legal & Professional Charges | `E160`: 2,20,800 | `Control!C31` | `02_trial_balance_vs_control.csv`: Control row 31; `07_rule_results.csv`: R-TB-31 |
| `A163`: Professional Fees | `E163`: 6,07,121 | `Control!C31` | `02_trial_balance_vs_control.csv`: Control row 31; `07_rule_results.csv`: R-TB-31 |
| `A170`: Repairs To Others | `E170`: 5,40,738 | `Control!C33` | `02_trial_balance_vs_control.csv`: Control row 33; `07_rule_results.csv`: R-TB-33 |
| `A171`: Repairs to P&M | `E171`: 2,79,927 | `Control!C33` | `02_trial_balance_vs_control.csv`: Control row 33; `07_rule_results.csv`: R-TB-33 |
| `A136`: Compensation Cess (Exp) | `E136`: 4,24,632 | `Control!C35` | `02_trial_balance_vs_control.csv`: Control row 35; `07_rule_results.csv`: R-TB-35 |
| `A181`: Water Exp | `E181`: 3,28,370 | `Control!C36` | `02_trial_balance_vs_control.csv`: Control row 36; `07_rule_results.csv`: R-TB-36 |
| `A168`: Rent of Portacryo Tank (Gas) | `E168`: 2,96,815 | `Control!C37` | `02_trial_balance_vs_control.csv`: Control row 37; `07_rule_results.csv`: R-TB-37 |
| `A147`: Insurance Charges | `E147`: 7,61,347 | `Control!C41` | `02_trial_balance_vs_control.csv`: Control row 41; `07_rule_results.csv`: R-TB-41 |
| `A142`: Freight Outward to Sales | `E142`: 71,91,354 | `Control!C42` | `02_trial_balance_vs_control.csv`: Control row 42; `07_rule_results.csv`: R-TB-42 |
| `A134`: Bank Charges | `E134`: 30,77,195.18 | `Control!C44` | `02_trial_balance_vs_control.csv`: Control row 44; `07_rule_results.csv`: R-TB-44 |
| `A164`: Professional Tax | `E164`: 100 | `Control!C49` | `02_trial_balance_vs_control.csv`: Control row 49; `07_rule_results.csv`: R-TB-49, R-TB-49b |
| `A179`: VAT Penalty | `E179`: 15,500 | `Control!C50` | `02_trial_balance_vs_control.csv`: Control row 50; `07_rule_results.csv`: R-TB-50, R-TB-50b |
| `A177`: Swachh Bharat Cess Tax 0.5% | `E177`: 92,314 | `Control!C51` | `02_trial_balance_vs_control.csv`: Control row 51; `07_rule_results.csv`: R-TB-51 |
| `A157`: Krishi Kalyan Cess Tax 0.5% | `E157`: 92,314 | `Control!C51` | `02_trial_balance_vs_control.csv`: Control row 51; `07_rule_results.csv`: R-TB-51 |
| `A133`: Advertisement Exps. | `E133`: 15,000 | `Control!C55` | `02_trial_balance_vs_control.csv`: Control row 55; `07_rule_results.csv`: R-TB-55 |
| `A146`: Incometax | `E146`: 22,860 | `Control!C56` | `02_trial_balance_vs_control.csv`: Control row 56; `07_rule_results.csv`: R-TB-56 |
| `A174`: Security Expense | `E174`: 27,26,320.55 | `Control!C58` | `02_trial_balance_vs_control.csv`: Control row 58; `07_rule_results.csv`: R-TB-58 |
| `A155`: Interest  to Bank | `E155`: 1,50,56,732 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A156`: Interest To Bank (LC) | `E156`: 7,06,048 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A152`: Interest on Term Loan | `E152`: 1,29,79,764 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A154`: Interest on Vehicle Loan | `E154`: 14,59,403.44 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A150`: Interest on Loan (Deposit) | `E150`: 10,85,481 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A149`: Interest on Income Tax | `E149`: 2,32,590 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A151`: Interest on Servicetax | `E151`: 12,398 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A148`: Interest on EPF | `E148`: 2,519 | `Control!C59` | `02_trial_balance_vs_control.csv`: Control row 59; `07_rule_results.csv`: R-TB-59 |
| `A169`: Rent of Shreejal Plant | `E169`: 60,15,000 | `Control!C60` | `02_trial_balance_vs_control.csv`: Control row 60; `07_rule_results.csv`: R-TB-60 |
| `A167`: Rent of Narmada Plant | `E167`: 4,21,62,000 | `Control!C61` | `02_trial_balance_vs_control.csv`: Control row 61; `07_rule_results.csv`: R-TB-61 |
| `A166`: Rent of Jamuna Plant | `E166`: 27,72,000 | `Control!C61` | `02_trial_balance_vs_control.csv`: Control row 61; `07_rule_results.csv`: R-TB-61 |
| `A175`: Shortage of Finish Goods | `E175`: 1,89,014.94 | `Control!C65` | `02_trial_balance_vs_control.csv`: Control row 65; `07_rule_results.csv`: R-TB-65 |
| `A178`: Telephone Exps. | `E178`: 1,37,365 | `Control!C40` | `02_trial_balance_vs_control.csv`: Control row 40; `07_rule_results.csv`: R-TB-40 |
| `A162`: Postage & Telegramme | `E162`: 16,273 | `Control!C40` | `02_trial_balance_vs_control.csv`: Control row 40; `07_rule_results.csv`: R-TB-40 |
| `A131`: Interest Receipt A/C. | `E131`: 5,78,314 | `Control!C106` | `02_trial_balance_vs_control.csv`: Control row 106; `07_rule_results.csv`: R-TB-106 |
| `A107`: Sales of Casting | `E107`: 61,56,951 | `Control!C96 + C70` | `02_trial_balance_vs_control.csv`: Control row 96; `07_rule_results.csv`: R-TB-96 |
| `A106`: Sales Of Billet | `E106`: 2,54,83,98,846 | `Control!C99 + C74` | `02_trial_balance_vs_control.csv`: Control row 99; `07_rule_results.csv`: R-TB-99 |
| `A110`: Sales of TMT | `E110`: 60,69,24,195 | `Control!C100 + C75` | `02_trial_balance_vs_control.csv`: Control row 100; `07_rule_results.csv`: R-TB-100 |
| `A111`: Sales of TMT IGST | `E111`: 3,71,662 | `Control!C100 + C75` | `02_trial_balance_vs_control.csv`: Control row 100; `07_rule_results.csv`: R-TB-100, R-SAL-03-tmt |
| `A121`: Raw Material 18% | `E121`: 1,77,49,17,416.01 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A122`: Raw Material Purchase | `E122`: 56,15,23,413 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A126`: Freight Inward to R/M | `E126`: 3,37,57,588 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A124`: Clearing Charges (Import Mat.) | `E124`: 1,31,865 | `Control!C13` | `07_rule_results.csv`: R-TB-13 |
| `A105`: Sales Accounts | `E105`: 3,19,63,52,564 | `05 Print!G17` | `07_rule_results.csv`: R-SAL-04 |
| `A145`: GST Fees | `E145`: 4,400 | `Control!C50` | `07_rule_results.csv`: R-TB-50b |
| `A108`: Sales Of Raw Material | `E108`: 2,60,22,981 | `Control!C101, C102` | `07_rule_results.csv`: R-TB-102 |
| `A109`: Sales of Raw Material (NE) | `E109`: 84,77,929 | `Control!C101, C102` | `07_rule_results.csv`: R-TB-102 |
| `A113`: Consumable Stores | `E113`: 1,64,68,920 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A114`: General Purchase Multiple | `E114`: 4,11,433 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A115`: General Stores | `E115`: 1,03,20,403 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A116`: General Stores 12 % | `E116`: 9,54,580.1 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A117`: General Stores 18 % | `E117`: 8,31,97,891.5 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A118`: General Stores 28 % | `E118`: 52,50,950.5 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A119`: General Stores 3% | `E119`: 28,869 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A120`: General Stores 5 % | `E120`: 83,31,362 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A125`: Custom Duty (Stores) | `E125`: 1,83,880 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A127`: Freight Inward to Stores | `E127`: 21,95,718 | `Control!C25` | `07_rule_results.csv`: R-TB-25 |
| `A164`: Professional Tax — debit | `C164`: 2,500 | `Control!C49` | `07_rule_results.csv`: R-TB-49b |
| `A164`: Professional Tax — credit | `D164`: 2,400 | `Control!C49` | Loaded with the account; no separate calculation. Mentioned in the R-TB-49b description. |
| `A183`: Grand Total — debit and credit | `C183` = 15,75,98,08,428.57; `D183` = 15,75,98,08,428.57 | Debit total compared with credit total | `07_rule_results.csv`: R-IN-02 |

Other trial balance rows are loaded if column A has a name, but they are not used in a named check. Product costs are calculated from file 01, not directly from the trial balance.

### 4.2 Sales ledgers — files 06 to 11

The program finds the header row containing `Date` (currently row 10 in every ledger). A following row counts as a transaction only when column A contains an Excel date. The total row must contain `Grand Total` in column A or B. For files 07–11 it reads the first sheet; for file 06 it reads the named sheets `Billet Godhra` and `Sales of Casting`.

| Column | Field to fill | Output and use |
|---|---|---|
| A | Date — identifies a transaction | `01_inputs_sales_ledgers.csv`: `lines`, `date_from`, `date_to`; `07_rule_results.csv`: R-IN-04, R-IN-05 |
| B | Particulars — party name | `07_rule_results.csv`: R-IN-04, R-IN-05 |
| C | Voucher Type | `01_inputs_sales_ledgers.csv`: `voucher_types`; `07_rule_results.csv`: R-IN-04, R-IN-05 |
| D | Vch No. — voucher number | `07_rule_results.csv`: R-IN-04, R-IN-05 |
| E | Quantity in MT | `01_inputs_sales_ledgers.csv`: `qty_mt`; `07_rule_results.csv`: R-IN-03, R-IN-04, R-IN-05, R-SAL-01 |
| F, G | Alt. Units and Rate | Not read |
| H | Value ₹ | `01_inputs_sales_ledgers.csv`: `value_rs`; `07_rule_results.csv`: R-IN-04, R-IN-05, R-SAL-03, R-SAL-05 |
| I | Gross Total ₹ | Read only; not written to an output |
| J | Sales Of Billet / Sales of Casting / Sales of TMT ₹ | `01_inputs_sales_ledgers.csv`: `net_sales_col_total` from the Grand Total row; combined ledger 10, J3168, also feeds `07_rule_results.csv`: R-SAL-03-combined |
| K | Output basic excise ₹ | `01_inputs_sales_ledgers.csv`: `excise` |
| L onward | Other taxes and rounding | Not read |
| Grand Total row | Totals in E, H, I, J, K | E checks the sum of transaction quantities; J goes to 01. H, I and K totals are read but not written as separate outputs. |

| File and sheet | Transaction rows | Number of lines | Grand Total quantity MT | Sum of lines MT | Sum of Value ₹ | Output |
|---|---|---|---|---|---|---|
| `06_input_godhra_billet_and_casting_sales.xlsx` — `Billet Godhra` | 11–2611 | 2601 | `E2612`: 71,280.500 | 71,280.500 | 2,12,53,21,468.00 | `01_inputs_sales_ledgers.csv` `godhra_billet_dup`; `07_rule_results.csv`: Duplicate of file 07; duplicate check R-IN-04 |
| `06_input_godhra_billet_and_casting_sales.xlsx` — `Sales of Casting` | 11–23 | 13 | `E24`: 173.480 | 173.480 | 61,56,951.00 | `01_inputs_sales_ledgers.csv` `casting`; `07_rule_results.csv`: R-IN-03-casting, R-SAL-01-casting, R-SAL-03-casting |
| `07_input_godhra_billet_sales.xlsx` — `Billet Godhra` | 11–2611 | 2601 | `E2612`: 71,280.500 | 71,280.500 | 2,12,53,21,468.00 | `01_inputs_sales_ledgers.csv` `godhra_billet`; `07_rule_results.csv`: R-IN-03-godhra_billet, R-IN-04, R-IN-05, R-SAL-01-billets_g, R-SAL-05 |
| `08_input_awakhal_billet_sales.xlsx` — `Sales Of Billet` | 11–450 | 440 | `E451`: 11,577.570 | 11,577.570 | 34,35,89,931.00 | `01_inputs_sales_ledgers.csv` `awakhal_billet`; `07_rule_results.csv`: R-IN-03-awakhal_billet, R-IN-05, R-SAL-01-billets_a, R-SAL-03-awakhal |
| `09_input_billet_sales_plant_not_named.xlsx` — `Sales Of Billet` | 11–128 | 118 | `E129`: 2,808.740 | 2,808.740 | 8,15,57,639.00 | `01_inputs_sales_ledgers.csv` `noname_billet`; `07_rule_results.csv`: R-IN-03-noname_billet, R-IN-05, R-IN-06, R-SAL-01-billets_m |
| `10_input_combined_billet_sales.xlsx` — `Sales Of Billet` | 11–3167 | 3157 | `E3168`: 85,628.755 | 85,628.755 | 2,54,94,33,942.00 | `01_inputs_sales_ledgers.csv` `combined_billet`; `07_rule_results.csv`: R-IN-03-combined_billet, R-IN-05, R-SAL-03-combined |
| `11_input_tmt_sales.xlsx` — `Sales of TMT` | 11–1256 | 1246 | `E1257`: 18,545.340 | 18,545.340 | 60,69,24,195.00 | `01_inputs_sales_ledgers.csv` `tmt`; `07_rule_results.csv`: R-IN-03-tmt, R-SAL-01-tmt, R-SAL-03-tmt |

Files 06 and 07 contain the same Godhra billet ledger; file 06's copy is used only for comparison and the duplicate check. File 09 is kept separate because its plant is not named. Ledger quantities are compared with costing quantities; the sold quantities used in costing come from file 01.

### 4.3 Sales, excise, VAT and raw-material summary — 05_input_sales_excise_vat_rm_summary.xlsx, Print

| Product, column C | Quantity MT | Net sales ₹ | Excise ₹ | Output of quantity |
|---|---|---|---|---|
| M.S.Ingots | `F7` = 0 | `G7` = 0 | `H7` = 0 | Loaded only; not used further |
| CTD Bars | `F8` = 0 | `G8` = 0 | `H8` = 0 | Loaded only; not used further |
| Casting | `F9` = 173.48 | `G9` = 61,56,951 | `H9` = 1,43,235 | `07_rule_results.csv`: R-SAL-01-casting |
| C.I.Mould | `F10` = 0 | `G10` = 0 | `H10` = 0 | Loaded only; not used further |
| Billets (Godhra Plant) | `F11` = 71,278.965 | `G11` = 2,12,60,20,107.81 | `H11` = 5,63,57,675 | `07_rule_results.csv`: R-SAL-01-billets_g, R-SAL-02-godhra |
| Billets (Awakhal Plant) | `F12` = 11,577.57 | `G12` = 34,35,89,931 | `H12` = 89,23,521 | `07_rule_results.csv`: R-SAL-01-billets_a |
| Billets (Mamsa Plant) | `F13` = 2,713.385 | `G13` = 7,87,88,807.19 | `H13` = 36,64,155 | `07_rule_results.csv`: R-SAL-01-billets_m |
| TMT Bars (Mamsa Plant) | `F14` = 18,617.94 | `G14` = 60,72,95,857 | `H14` = 2,08,41,348 | `07_rule_results.csv`: R-SAL-01-tmt |
| RM Sales (Scrap) (NE) | `F15` = Blank | `G15` = 3,25,06,835 | `H15` = 0 | Loaded only; not used further |
| Other Scrap (P&M) | `F16` = Blank | `G16` = 19,94,075 | `H16` = Blank | Loaded only; not used further |

Product names in C7:C16, net sales in G7:G16 and excise in H7:H16 are loaded but are not used further.

| Location | Meaning | Current value | Output |
|---|---|---|---|
| `Print!C1` | Year | 2017-18 | Loaded only; not used further |
| `Print!G17` | Grand total net sales ₹ | 3,19,63,52,564 | `07_rule_results.csv`: R-SAL-04 against trial balance Sales Accounts |
| `Print!H17` | Grand total excise ₹ | 8,99,29,934 | Loaded only; not used further |
| `Print!E21` | Input VAT ₹ | 3,19,67,734 | Loaded only; not used further |
| `Print!E22` | Output VAT ₹ | 4,08,92,311 | Loaded only; not used further |
| `Print!E23` | VAT paid ₹ | -89,24,577 | Loaded only; not used further |
| `Print!E26`, `Print!F26`, `Print!G26` | Awakhal raw material: opening, purchase, closing ₹ | 2,13,46,490; 28,58,19,079; 2,73,76,580 | Loaded only; not used further |
| `Print!H26` | Awakhal raw material consumed ₹ | 27,97,88,989 | `07_rule_results.csv`: R-POL-04 → Control!I13 |
| `Print!E27`, `Print!F27`, `Print!G27` | Mamsa raw material: opening, purchase, closing ₹ | 1,93,38,630; 54,30,75,270; 3,00,16,397.5 | Loaded only; not used further |
| `Print!H27` | Mamsa raw material consumed ₹ | 53,23,97,502.5 | `07_rule_results.csv`: R-POL-05 → Control!J13 |
| `Print!C39` | Last summary note | Raw Materials purchase entry entered in single for all plant. So, plant wise rm cosumption is not available. | `07_rule_results.csv`: R-POL-03 writes the last non-empty note in C31:C39 |

## 5. Reference inputs for checks

These cells are references for checking the result. They do not set the calculated product costs.

| Location | Meaning | Current value | Output |
|---|---|---|---|
| `01_costing_workings.xlsx` — `Costing!G49` | Opening finished stock quoted from tax audit report, MT | 468 | `07_rule_results.csv`: R-QTY-07 |
| `01_costing_workings.xlsx` — `Costing!K49` | Quantity issued for sales quoted from tax audit report, MT | 1,04,300 | `07_rule_results.csv`: R-QTY-08 |
| `01_costing_workings.xlsx` — `Costing!I49` | Closing finished stock quoted from tax audit report, MT | 1,893 | `07_rule_results.csv`: R-QTY-09 |
| `01_costing_workings.xlsx` — `Billets-G!E19` | Godhra installed capacity, MT | 66,000 | `07_rule_results.csv`: R-QTY-12 |
| `01_costing_workings.xlsx` — `Costing!N8` | Factory overhead formula for Godhra casting; checked for inclusion of raw-material cost F8 | `=(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13` | `07_rule_results.csv`: R-ALC-07 |
| `01_costing_workings.xlsx` — `Proforma-E!K23` | Company total margin ₹ | 2,03,98,617.3603 | `07_rule_results.csv`: R-PRD-06 |
| `01_costing_workings.xlsx` — `Reco!E19` | Company cost profit ₹ | 2,03,98,617.3603 | `07_rule_results.csv`: R-REC-02 |
| `02_cost_audit_annexure.xlsx` — `B1!G23` | Annexure billet production, MT | 85,709.29 | `07_rule_results.csv`: R-QTY-10 |
| `02_cost_audit_annexure.xlsx` — `B1!N56` | Godhra production, MT | 71,542.182 | `07_rule_results.csv`: R-QTY-11-Godhra |
| `02_cost_audit_annexure.xlsx` — `B1!O56` | Awakhal production, MT | 11,666.813 | `07_rule_results.csv`: R-QTY-11-Awakhal |
| `02_cost_audit_annexure.xlsx` — `B1!P56` | Mamsa production, MT | 22,516.005 | `07_rule_results.csv`: R-QTY-11-Mamsa |
| `02_cost_audit_annexure.xlsx` — `D1!E17` | Annexure billet margin ₹ | 1,89,36,511.1296 | `07_rule_results.csv`: R-PRD-05 |
| `02_cost_audit_annexure.xlsx` — `D1!E20` | Annexure total margin ₹ | 2,03,98,617.3603 | `07_rule_results.csv`: R-PRD-04 |
| `02_cost_audit_annexure.xlsx` — `D1!E14` | Annexure casting margin ₹ | 19,015.0496 | Loaded only; not used further |
| `02_cost_audit_annexure.xlsx` — `D1!E18` | Annexure TMT margin ₹ | 14,43,091.1812 | Loaded only; not used further |
| `02_cost_audit_annexure.xlsx` — `D2!D25` | Annexure stock valuation difference ₹ | 70,63,559.6397 | `07_rule_results.csv`: R-REC-04 |
| `02_cost_audit_annexure.xlsx` — `D2!D34` | Annexure financial profit ₹ | 2,83,61,126 | `07_rule_results.csv`: R-REC-03 |
| `03_cost_accounting_policy_converted.xlsx` — `A3!C19` | Raw-material valuation policy | The Company purchases the steel scrap and it is converted into billets or casting. The valuation of Raw material is done on FIFO at the landed cost. | `07_rule_results.csv`: R-POL-01 |
| `01_costing_workings.xlsx` — `Control!P13:P130` | Formula cells that should be zero | PASS: 96 check cells inspected. | `07_rule_results.csv`: R-ALC-02 |
| `01_costing_workings.xlsx` — `Costing!E25:P25` | Product totals checked against Control and Qty. | All zero | `07_rule_results.csv`: R-PRD-02 |
| `01_costing_workings.xlsx` — `Costing!E48, G48, H48, I48, K48, M48, N48, O48, R48` | Checks that should be zero | All zero | `07_rule_results.csv`: R-PRD-03 |
| `01_costing_workings.xlsx` — all sheets | Year label text | FAIL: 21 cells say 2016-17. Qty., Control and Costing say 2017-18, and the figures agree with the 2017-18 annexure. | `07_rule_results.csv`: R-YR-01 |
| `03_cost_accounting_policy_converted.xlsx` — `A3!C29, C46` | Factory overhead and finished-goods valuation policy | Cited as documentary references; the program does not read these cells | `07_rule_results.csv`: R-ALC-07, R-ALC-09 (source references) |

### 5.1 Company product costing used for comparison

| Product | Production cost row | Stock and sales row | Output |
|---|---|---|---|
| M.S. Ingots (Godhra) | `Costing!F7:P7` | `Costing!G31:S31` | `05_comparison_with_company_costing.csv`: M.S. Ingots (Godhra) |
| Casting (Godhra) | `Costing!F8:P8` | `Costing!G32:S32` | `05_comparison_with_company_costing.csv`: Casting (Godhra) |
| C.I. Mould (Godhra) | `Costing!F9:P9` | `Costing!G33:S33` | `05_comparison_with_company_costing.csv`: C.I. Mould (Godhra) |
| Billets (Godhra) | `Costing!F10:P10` | `Costing!G34:S34` | `05_comparison_with_company_costing.csv`: Billets (Godhra) |
| CTD Bars (Godhra) | `Costing!F15:P15` | `Costing!G38:S38` | `05_comparison_with_company_costing.csv`: CTD Bars (Godhra) |
| Billets (Awakhal) | `Costing!F17:P17` | `Costing!G40:S40` | `05_comparison_with_company_costing.csv`: Billets (Awakhal) |
| Billets (Mamsa) | `Costing!F19:P19` | `Costing!G42:S42` | `05_comparison_with_company_costing.csv`: Billets (Mamsa) |
| TMT Bars (Mamsa) | `Costing!F21:P21` | `Costing!G44:S44` | `05_comparison_with_company_costing.csv`: TMT Bars (Mamsa) |

Compared production-cost columns: F → `rm_cost`, G → `production_qty`, H → `salaries`, I → `power`, J → `stores`, K → `direct_expenses`, L → `repairs`, M → `depreciation`, N → `factory_oh`, O → `recoveries`, P → `cost_of_production`.

Compared stock and sales columns: G → `opening_qty`, H → `opening_value`, I → `closing_qty`, J → `closing_value`, K → `sold_qty`, L → `cogs`, M → `admin`, N → `selling`, O → `finance`, Q → `cost_of_sales`, R → `net_sales`, S → `margin`.

Results go to `05_comparison_with_company_costing.csv` and R-PRD-01. Column E of the production rows (raw-material quantity) is not included in this comparison. The program sets `recoveries` to 0 for every product.

## 6. Output files and current results

| Output file | Content | Comes from |
|---|---|---|
| `outputs/01_inputs_sales_ledgers.csv` | Totals from each sales ledger: lines, quantity, value, net-sales column total, excise and dates | Files 06–11 |
| `outputs/02_trial_balance_vs_control.csv` | Trial balance accounts compared with Control amounts | Files 01 and 04 |
| `outputs/03_cost_centre_allocation_rebuilt.csv` | Each Control row allocated to cost centres G–O | 01 Control |
| `outputs/04_product_costing_rebuilt.csv` | Cost, stock, sales and margin for each product and the total | 01 Qty., Control, Costing |
| `outputs/05_comparison_with_company_costing.csv` | Calculated values compared with the company's Costing sheet | 01 Costing and calculated product costs |
| `outputs/06_reconciliation.csv` | Cost profit reconciled to financial profit | Product costs and reconciliation inputs |
| `outputs/07_rule_results.csv` | Status and details of all 114 checks | Loaded workbooks and calculated results |
| `outputs/08_costing_result.json` | Combined totals, quantities, reconciliation, rule counts, missing inputs and source checksums | All calculated results |
| `outputs/09_draft_report_gu.md`, `outputs/09_draft_report_en.md` | Draft report in Gujarati and English | Product costs, reconciliation and rules |
| `outputs/10_cma_review_list_gu.md`, `outputs/10_cma_review_list_en.md` | FAIL and REVIEW items and inputs not supplied | Rule results and missing-input list |

### 6.1 Current product results

| Product | Production MT | Cost of production ₹ | Sold MT | Cost of sales ₹ | Net sales ₹ | Margin ₹ |
|---|---|---|---|---|---|---|
| M.S. Ingots (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Casting (Godhra) | 173.480 | 60,28,658.52 | 173.480 | 61,37,935.95 | 61,56,951.00 | 19,015.05 |
| C.I. Mould (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Godhra) | 71,368.702 | 2,08,01,57,103.27 | 71,217.325 | 2,11,05,46,354.95 | 2,12,60,20,108.00 | 1,54,73,753.05 |
| CTD Bars (Godhra) | 0.000 | 0.00 | 0.000 | 0.00 | 0.00 | 0.00 |
| Billets (Awakhal) | 11,666.813 | 33,80,79,039.89 | 11,577.570 | 34,04,75,844.55 | 34,35,89,931.00 | 31,14,086.45 |
| Billets (Mamsa) | 2,673.775 | 7,62,56,047.66 | 2,713.385 | 7,84,40,135.37 | 7,87,88,807.00 | 3,48,671.63 |
| TMT Bars (Mamsa) | 19,842.230 | 64,04,89,890.62 | 18,617.940 | 60,58,52,765.82 | 60,72,95,857.00 | 14,43,091.18 |
| TOTAL | 1,05,725.000 | 3,14,10,10,739.96 | 1,04,299.700 | 3,14,14,53,036.64 | 3,16,18,51,654.00 | 2,03,98,617.36 |

### 6.2 Current quantity results

| Plant | Raw material consumed MT | Burning loss MT |
|---|---|---|
| Godhra | 74,507.540 | 2,965.358 |
| Awakhal | 12,035.480 | 368.667 |
| Mamsa | 24,286.155 | 1,770.150 |
| CTD | 0.000 | — |
| Company total | 1,10,829.175 | — |

### 6.3 Current profit and reconciliation

| Result | Amount ₹ | Output field |
|---|---|---|
| Cost profit | ₹2,03,98,617.36 | `outputs/06_reconciliation.csv: cost_profit` |
| Add: income not included in costing | ₹22,84,583.00 | `outputs/06_reconciliation.csv: incomes_not_in_cost` |
| Less: expenses not included in costing | ₹-13,85,634.00 | `outputs/06_reconciliation.csv: expenses_not_in_cost` |
| Stock valuation difference (financial − costing) | ₹70,63,559.64 | `outputs/06_reconciliation.csv: stock_valuation_difference` |
| Financial profit, rebuilt | ₹2,83,61,126.00 | `outputs/06_reconciliation.csv: financial_profit_rebuilt` |
| Financial profit, per books | ₹2,83,61,126.00 | `outputs/06_reconciliation.csv: financial_profit_books` |
| Difference | ₹0.00 | `outputs/06_reconciliation.csv: difference` |

Cost-centre allocation differences against Control: 0. Product values compared: 184; differences: 0.

| Rule status | Count |
|---|---|
| PASS — check passed | 89 |
| FAIL — mismatch found | 8 |
| REVIEW — needs CMA review | 9 |
| INFO — information | 8 |
| Total | 114 |

The rerun matches the previous results.

## 7. Open FAIL and REVIEW items

These findings are recorded as given. No adjustment or CMA decision has been made.

### 7.1 FAIL — 8 items

| Rule | Recorded finding | Expected | Actual | Difference | Recorded note | Source |
|---|---|---|---|---|---|---|
| `R-QTY-07` | Opening finished stock: costing 467.7 MT vs tax audit report 468 MT | 468 | 467.7 | -0.3 | Difference 0.3 MT, as marked by the workbook's own 'Check to be zero'. | Costing!G46 vs G49; annexure B1!I55:I57 |
| `R-QTY-08` | Issued for sales: costing 104,299.7 MT vs tax audit report 104,300 MT | 1,04,300 | 1,04,299.7 | -0.3 | Difference 0.3 MT. | Costing!K46 vs K49; annexure B1!I55:I57 |
| `R-SAL-01-billets_g` | Billets Godhra: sales ledger quantity vs costing sold quantity | 71,217.325 | 71,280.5 | 63.175 | Summary sheet quantity 71278.965 MT. | Godhra billet sales ledger |
| `R-SAL-01-tmt` | TMT Bars: sales ledger quantity vs costing sold quantity | 18,617.94 | 18,545.34 | -72.6 | Summary sheet quantity 18617.94 MT. | TMT sales ledger |
| `R-TB-21` | Control P&L column 'Bonus' = trial balance (BONUS) | 5,53,250 | 5,53,350 | 100 | — | Control!C21; 04_input_trial_balance.xlsx |
| `R-TB-49` | Control P&L column 'Professional Tax' = trial balance (Professional Tax) | 100 | 2,500 | 2,400 | — | Control!C49; 04_input_trial_balance.xlsx |
| `R-TB-50` | Control P&L column 'Penalty' = trial balance (VAT Penalty) | 15,500 | 19,900 | 4,400 | — | Control!C50; 04_input_trial_balance.xlsx |
| `R-YR-01` | Workings sheets labelled 2016-17 while the annexure and policy are for 1 Apr 2017 to 31 Mar 2018 | 2017-18 | 2016-17 | — | 21 cells say 2016-17. Qty., Control and Costing say 2017-18, and the figures agree with the 2017-18 annexure. | Reco!C5; Proforma-A!B8; B&C Ingots!C12; B&C Ingots!C99; Castings!C12; Castings!C99; C.I.Mould!C12; C.I.Mould!C99; B&C CTD Bars!C12; B&C CTD Bars!C99; Billets-G!C12; Billets-G!C99; Billets-A!C12; Billets-A!C99; Billets-M!C12; Billets-M!C99; TMT Bars-M!C12; TMT Bars-M!C99; Proforma-D!C4; Proforma-E!C4; List!B4 |

### 7.2 REVIEW — 9 items

| Rule | Recorded finding | Expected | Actual | Difference | Recorded note | Source |
|---|---|---|---|---|---|---|
| `R-IN-06` | Plant of the billet sales ledger with quantity 2,808.74 MT is not named in the file | Mamsa (assumed earlier) | not stated | — | Quantity 2,808.74 MT does not equal Mamsa costing sales 2,713.385 MT. Do not treat this ledger as Mamsa without CMA confirmation. | 09_input_billet_sales_plant_not_named.xlsx, sheet title 'Sales Of Billet' |
| `R-QTY-12` | Godhra installed capacity: workings Proforma B says 66,000 MT, annexure B1 note 1 says 80,000 MT for 2017-18 | 80,000 | 66,000 | -14,000 | 66,000 MT is the 2016-17 Godhra capacity in annexure B1 note 2. The workings sheet appears to carry last year's capacity. | Workings Billets-G!E19 vs annexure B1!A51 |
| `R-SAL-01-billets_m` | Billets Mamsa: sales ledger quantity vs costing sold quantity | 2,713.385 | — | — | No input ledger is named Mamsa. The unnamed ledger shows 2808.74 MT. Summary sheet quantity 2713.385 MT. | No ledger named Mamsa |
| `R-TB-79` | Depreciation in Control cannot be traced to the trial balance | — | 3,36,37,873 | — | Depreciation schedule / fixed asset register not supplied. | Control!C80:C91; TB has only 'Depreciation Reserve A/C' opening balance |
| `R-ALC-03` | Stores consumption % adds to 100% | 100 | 100.3775 | 0.3775 | Total is 100.3775%. The sheet divides by this total, so the full amount is still allocated. | Control!F11 = SUM(G11:N11); H11 = 81.8775-7 |
| `R-ALC-07` | Policy: factory overheads allocated on conversion cost. Workings formula for Godhra products also includes raw material cost | conversion cost | includes RM | — | CMA to decide whether the basis used matches the stated policy. | Policy A3 (c) C29; Costing!N8 formula =(F8+H8+I8+J8+K8+L8+M8)/($F$13+$H$13+$I$13+$J$13+$K$13+$L$13+$M$13)*$N$13 |
| `R-ALC-08` | RM cost weightage: label says 'based on quality of RM input' but also 'actually dependent/based on sales realisation rate' | — | — | — | RM Cost Weightage based on quality of RM Input. But this is actually dependent/based on sales realisation rate | Qty.!B65 |
| `R-ALC-09` | Closing finished stock valued at current year average cost plus extra amounts written into the formulas | 0 | 79,59,339 | — | Extra amounts: billets_g 1,890,000.00, billets_a 850,000.00, billets_m 200,000.00, tmt 5,019,339.00. Policy says finished goods in cost accounts are at current year's average cost. Reason for the additions is not in the files. | Costing!J34, J40, J42, J44; policy A3 (f) C46 |
| `R-POL-02` | Raw material purchase register / FIFO workings not supplied, so RM valuation cannot be rebuilt from inputs | — | — | — | Plant-wise RM consumption value is taken from Control (company workings) and the summary sheet. | Input files 04-11 |

## 8. Inputs not supplied

| Input | Value | Given data currently used | Output (file numbers) |
|---|---|---|---|
| Raw material purchase register / FIFO valuation workings | Not supplied | Plant raw-material values are taken from 01 Control!C13, I13 and J13; summary 05 H26 and H27 are used for checks. | 04 `rm_cost`; 07 R-POL-02 |
| Raw material stock quantities (opening, purchases, sales, closing) by plant, as a separate company input | Not supplied | 01 `Qty.!C11:K16` | 08 `quantities` |
| Production and finished goods stock quantities by product, as a separate company input | Not supplied | 01 `Qty.!D34:K38` | 04, 08 |
| Staff and worker numbers by cost centre, stores consumption %, power units and power allocation % | Not supplied | 01 `Control!G9:O11, F120, G121:M121` | 03, 04 |
| Depreciation schedule / fixed asset register | Not supplied | 01 `Control!C80:E91` | 03, 04 `depreciation`; 07 R-TB-79 |
| Opening finished goods stock values (previous year cost records) | Not supplied | 01 `Costing!H31, H32, H33, H34, H38, H40, H42, H44` | 04 `opening_value` |
| Mamsa billet sales ledger named as Mamsa | Not supplied | No replacement ledger assigned. File 09 remains separate. | 07 R-IN-06, R-SAL-01-billets_m |
| Explanation of 61.64 MT in Godhra billet quantity and of extra amounts added to closing stock values | Not supplied | 01 `Qty.!H38`, `Costing!J34, J40, J42, J44` used as given | 04, 07 R-ALC-09 |
| Tax audit report (only figures quoted inside the workings and annexure are available) | Not supplied | Only figures quoted in the workings and annexure, such as 01 Costing!G49, I49 and K49. | 07 R-QTY-07, R-QTY-08, R-QTY-09 |

The change in stores stock is also absent from the inputs. Control stores expense C25 is therefore only compared, for information, with trial balance stores purchases in R-TB-25.

The program has no separate input location for these missing documents. To use such data, update the existing mapped cells in a copy of the workbooks or change the program. All results remain a draft for CMA review.
