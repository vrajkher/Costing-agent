# What was added for Denis Chem Lab Limited (draft)

- companies/denis_chem_lab/: company_profile.json, mapping.json, knowledge_base/ (11 company facts), rules/ (company_rules.py, rules.json, rules_en.md, rules_gu.md), and data/company_source/ with copies of the five supplied files and SHA256SUMS. The originals were not changed.
- industry_knowledge_base/pharmaceutical_formulations_iv_fluids/: 11 facts, only from the supplied files.
- specialist_costing_agent/methods/department_allocation_formulation_costing.py: a new method for the Denis Control layout (14 departments, second allocation of service departments, CETA groups). The shared agent calls it through a small hook: if a method defines run_company, the agent lets it run the company flow. The shared agent and the general knowledge base are reused. No Denis file name or cell is in the shared code.
- The two known reuse bugs (Control allocation keys C/D/E/F, ledger date column A) do not block Denis, so they were not changed.
- outputs/denis_chem_lab/: rebuilt Control allocation, product costing, CETA groups, comparisons, reconciliation, rule results, error cells, year labels, draft reports and CMA review lists in Gujarati and English, and the input-to-output mapping in Gujarati and English.
- Year: the files carry conflicting year labels. No year was chosen. Recorded as REVIEW D-YR-01 and D-YR-02.
- Result: 62 rules. PASS 28, FAIL 14, REVIEW 10, INFO 10. The rebuild matches the workings. It does not match the annexure, which links to workbooks that were not supplied.
- Kothi Steel results are unchanged: cost profit Rs. 2,03,98,617.36, financial profit Rs. 2,83,61,126, 89 PASS, 8 FAIL, 9 REVIEW, 8 INFO.
