# Arvind Limited - what was added (draft)

Draft for CMA review. Not signed, filed or sent. GitHub was not updated by this build.

- companies/arvind_limited/: profile, mapping, company knowledge base, company rules (rules.json, rules_en.md, rules_gu.md, company_rules.py), source copies and SHA256SUMS.
- specialist_costing_agent/methods/textile_division_process_costing.py: new method for textile division process costing. It uses specialist_costing_agent/methods/_arvind_formula_engine.py to recompute the workbook formulas. Existing methods were not changed.
- industry_knowledge_base/textiles/: new industry knowledge base for textiles, built only from the Arvind files. Other industry knowledge bases were not changed.
- outputs/arvind_limited/: calculation files, draft report, CMA review list, mapping, flow and workflow image, English and Gujarati.

Run: python3 run.py --company arvind_limited
