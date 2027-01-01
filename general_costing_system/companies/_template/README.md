# Template for a new company

Copy this folder to companies/<company_id>/ and fill company_profile.json.
Then add, using companies/kothi_steel/ as the worked example:

- mapping.json: file names, sheet names, cells, rows, columns, cost centres, plants, products and the allocation plan.
- data/company_source/: the company's own files, unchanged.
- knowledge_base/facts.jsonl: facts about this company only.
- rules/company_rules.py: this company's rule set, with a function run_rules(ctx).

If the company's industry has no folder yet, add industry_knowledge_base/<industry>/.
If the company's costing layout is not a Control-sheet layout, a new method module is needed in specialist_costing_agent/methods/.
