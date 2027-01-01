# Specialist costing agent - specification (draft)

## Purpose
Prepare draft process costing for Kothi Steel Limited (steel billets, castings, TMT) from the company inputs, check it with the rule engine, compare it with the company's own costing sheets, reconcile cost profit with financial profit, and give the CMA a review list.

## What it does
1. Reads the files in data/company_source/ (read only) and records their SHA-256.
2. Reads sales ledgers, trial balance and the summary sheet.
3. Reads quantities and allocation bases from the company workings, because they are not in the eight input files.
4. Rebuilds the cost-centre allocation (Control / Proforma F), including power and factory overhead allocation.
5. Rebuilds product costing: raw material by weight, conversion cost by production, finished stock at current year average cost, admin, selling and finance overheads.
6. Compares every rebuilt value with the company's Costing and Control sheets.
7. Rebuilds the reconciliation.
8. Runs the rule engine and writes the draft report and CMA review list in Gujarati and English.

## What it must not do
- It does not sign, approve, file or send anything.
- It does not change the source files.
- It does not hide mismatches. Every FAIL and REVIEW stays in the review list.
- It does not decide accounting treatment. The CMA decides.

## Run

    python3 agent/costing_agent.py
    python3 agent/costing_agent.py --data <folder> --out <folder>

## Outputs (outputs/)
01 sales ledger summary, 02 trial balance vs Control, 03 rebuilt cost-centre allocation, 04 rebuilt product costing, 05 comparison with company costing, 06 reconciliation, 07 rule results, 08 result JSON, 09 draft report (gu, en), 10 CMA review list (gu, en).

## Knowledge used
- knowledge_base/ company costing knowledge.
- industry_knowledge_base/ steel process-costing knowledge.
- rule_engine/ rules with ids, sources and results.

## Limit
The rebuild starts from the P&L column of the company Control sheet and the allocation bases. Raw material valuation (FIFO, landed cost), depreciation and quantities cannot be rebuilt from the eight input files alone, because those inputs were not supplied.
