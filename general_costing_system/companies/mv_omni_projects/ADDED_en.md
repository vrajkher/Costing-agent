# What was added for M V OMNI PROJECTS (INDIA) LIMITED, Ahmedabad (draft)

Draft for CMA review. Not signed, filed or sent. Nothing was pushed, and no pull request or merge was made.

- companies/mv_omni_projects/: company_profile.json, mapping.json, knowledge_base/ (12 company facts, Gujarati and English), rules/ (company_rules.py, rules.json, rules_en.md, rules_gu.md), and data/company_source/ with unchanged copies of the 10 supplied files and SHA256SUMS.
- specialist_costing_agent/methods/construction_project_activity_costing.py: a new method for construction / infrastructure activity-group costing. The shared agent calls it through the existing hook: if a method defines run_company, the agent lets it run the company flow. The shared agent, run.py and the existing methods were not changed.
- industry_knowledge_base/construction_infrastructure/: new industry knowledge base, 10 facts, Gujarati and English.
- outputs/mv_omni_projects/: source check, Control allocation, activity group costing on both workings layouts, comparisons, workings differences, WIP, reconciliation, rule results, error cells, year labels, draft reports and CMA review lists in Gujarati and English, mapping, flow and workflow image.
- Mapping, flow and workflow image are also copied to /workspace/mv-omni-mapping-flow/.
- Year: the files carry conflicting year labels. No year was chosen. Recorded as REVIEW M-YR-01.
- Result: 70 rules. PASS 44, FAIL 0, REVIEW 16, INFO 10. Cost profit Rs. 27,89,58,870.46, financial profit rebuilt Rs. 26,20,19,644.46, check -Rs. 0.72. The rebuild matches the output workings Costing (115 values), the input workings Costing (55 values) and annexure C2 and D1 (90 values).
