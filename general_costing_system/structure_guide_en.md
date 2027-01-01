# General costing system - structure guide

This system takes the Kothi Steel costing system and separates it into parts that are general, parts for one industry, and parts for one company. All results are drafts for CMA review. Nothing is signed, filed or sent.

## How to run

    cd /workspace/costing-system-general
    python3 run.py --company kothi_steel

Results go to outputs/kothi_steel/.

## Folder layout

    costing-system-general/
      run.py                              starts the agent for one company
      specialist_costing_agent/           1. specialist costing agent for all costing
        costing_agent.py
        methods/control_sheet_process_costing.py
      knowledge_base/                     2. costing knowledge for all costing
      industry_knowledge_base/steel/      3. industry knowledge for steel
      rule_engine/                        4. shared part of the rule engine
      companies/                          5. added part: one folder per company
        kothi_steel/
          company_profile.json
          mapping.json
          knowledge_base/
          rules/
          data/company_source/
        _template/
      outputs/kothi_steel/                results of the Kothi Steel run
      legacy_kothi/                       unchanged copy of the earlier Kothi Steel system

## 1. Specialist costing agent for all costing

Files: specialist_costing_agent/costing_agent.py and specialist_costing_agent/methods/control_sheet_process_costing.py

The agent is given a company name, for example --company kothi_steel. It reads that company's profile, mapping, knowledge and rules, runs the costing method, runs the rule engine, and writes the outputs.

The agent and the method do not contain Kothi Steel file names, sheet names, cells, plants, products or year. Those are in companies/kothi_steel/mapping.json.

The method is the calculation: cost-centre allocation from a Control sheet (Proforma F), quantities, product costing, comparison with the company costing sheet, and reconciliation. It works for a company whose workings follow this Control-sheet layout. A company with a different layout needs a new method module.

## 2. Knowledge base for all costing

Folder: knowledge_base/

This holds general costing knowledge that applies to any company. It has the 4 facts that the earlier industry knowledge base marked as general knowledge: process costing flow, normal and abnormal process loss, the order of cost from prime cost to profit, and reconciliation items.

The 59 facts about Kothi Steel that were in the earlier knowledge base are now in companies/kothi_steel/knowledge_base/.

## 3. Industry knowledge base for the company's industry

Folder: industry_knowledge_base/steel/

Kothi Steel's industry is steel. This folder holds the earlier steel industry knowledge base, 14 facts, unchanged, with a scope note on each fact. Another industry gets its own folder, for example industry_knowledge_base/<industry>/. The company profile names the industry, so the agent picks the right folder.

## 4. Rule engine for each company

Shared part: rule_engine/rule_engine.py and rule_engine/general_checks.json

The shared part has the rule helpers and a list of 12 general checks, such as trial balance debit equals credit, ledger lines equal the ledger total, production plus opening stock minus closing stock equals sales, and allocation percentages add to 100%.

Company part: companies/kothi_steel/rules/

Kothi Steel keeps its current 114 rules here, unchanged. The engine runs this company rule set and marks each result as general or company. In the Kothi Steel run, 86 results are general checks and 28 are company checks. The statuses are the same as before.

## 5. Added part: company profile and mapping

Folder: companies/<company>/

- company_profile.json: company name, period, year, industry, costing method, and where the mapping, data, knowledge and rules are.
- mapping.json: file names, sheet names, cells, rows, columns, cost centres, plants, products, and the allocation plan.
- knowledge_base/: facts about this company.
- rules/: this company's rule set.
- data/company_source/: this company's files, read only.

This part connects one company's inputs to the general agent.

## What is general, industry-specific and company-specific

| Part | General | Industry | Company |
|---|---|---|---|
| Specialist costing agent and method | yes | no | no |
| Knowledge base | yes | no | no |
| Industry knowledge base | no | yes, one folder per industry | no |
| Rule engine helpers and general checks | yes | no | no |
| Company rules | no | no | yes |
| Company profile, mapping, company knowledge, company data | no | no | yes |

## How to add another company

1. Copy companies/_template/ to companies/<company_id>/.
2. Fill company_profile.json: name, period, year and industry.
3. Put the company's files in companies/<company_id>/data/company_source/.
4. Write mapping.json for that company's files, sheets, cells, plants, products and allocation plan. Use companies/kothi_steel/mapping.json as the example.
5. Put the company's facts in companies/<company_id>/knowledge_base/facts.jsonl.
6. Put the company's rules in companies/<company_id>/rules/company_rules.py with a function run_rules(ctx).
7. If the industry is new, add industry_knowledge_base/<industry>/.
8. Run: python3 run.py --company <company_id>
9. The CMA checks the draft results.

## Kothi Steel rerun in the new structure

- Cost profit: ₹2,03,98,617.36
- Financial profit after reconciliation: ₹2,83,61,126
- Rules: 89 PASS, 8 FAIL, 9 REVIEW, 8 INFO
- Control allocation differences: 0
- Product costing: 184 values compared, 0 mismatches

The output CSV files and the draft reports are the same as the earlier Kothi Steel system. 08_costing_result.json has the same figures, plus new fields for industry, method, knowledge bases used and rule scope. It also lists production by raw material group, including awakhal_production and ctd_production.

## Limits

- The costing method fits a Control-sheet (Proforma F) layout like Kothi Steel's. Another layout needs a new method module.
- The general knowledge base is small. It has only the 4 facts already marked as general knowledge. No new costing knowledge was added.
- Kothi Steel's company rules still contain Kothi Steel file names, cells and figures. That is allowed, because they are company rules.
- Missing inputs are still missing: raw material purchase register or FIFO workings, depreciation schedule, and the Mamsa billet sales ledger. Nothing was filled in, and no CMA decision was added on the 8 failed and 9 review rules.
- The earlier Kothi Steel system is kept unchanged in legacy_kothi/. The original files in data/company_source/ were not changed.
