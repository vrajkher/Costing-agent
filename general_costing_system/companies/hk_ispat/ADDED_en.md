# What was added for HK Ispat Private Limited, Godhra (draft)

Draft for CMA review. Not signed, filed or sent. Nothing was pushed, and no pull request or merge was made.

- companies/hk_ispat/: company_profile.json, mapping.json, knowledge_base/ (22 company facts, Gujarati and English), rules/ (company_rules.py, rules.json, rules_en.md, rules_gu.md), and data/company_source/ with unchanged copies of the 12 supplied files (4 output, 8 input, plus the converted copy of the policy .xls) and SHA256SUMS.
- specialist_costing_agent/methods/hk_sizewise_control_costing.py: a new method for the HK Ispat layout (Control allocation to cost columns, then size-wise costing of nine TMT sizes and Round Bar). The shared agent calls it through the existing hook: if a method defines run_company, the agent lets it run the company flow. The shared agent, the general costing knowledge base and the steel industry knowledge base are reused and were not changed. No HK file name or cell is in the shared code.
- The steel industry knowledge base was reused as it is. HK facts are kept in the company knowledge base, so the Kothi industry fact count stays 14.
- outputs/hk_ispat/: input ledger summary, rebuilt Control allocation, size-wise costing, comparisons, reconciliation, rule results, error cells, year labels, draft reports and CMA review lists in Gujarati and English, the short mapping, and the full mapping, flow and workflow image in Gujarati and English (mapping also as txt).
- Year: the files carry conflicting year labels. No year was chosen. Recorded as REVIEW H-YR-01.
- Result: 78 rules. PASS 56, FAIL 0, REVIEW 17, INFO 5. Cost profit Rs. 2,86,49,152.13, financial profit Rs. 2,63,19,083.92, check Rs. 0.00. The rebuild matches the workings and annexure D1 and D2.
- Kothi Steel results are unchanged: cost profit Rs. 2,03,98,617.36, financial profit Rs. 2,83,61,126, 89 PASS, 8 FAIL, 9 REVIEW, 8 INFO.
- Denis Chem Lab results are unchanged: cost profit -Rs. 1,21,38,704.43, financial profit Rs. 65,73,887.50, check -Rs. 3,78,072.38, 28 PASS, 14 FAIL, 10 REVIEW, 10 INFO.
