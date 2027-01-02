# Costing Agent

Work of CMA Vanraj Kher, Founder of AccoTechAI LLP.

This repository is a costing system. It takes the data given for a company, fills the costing from those inputs, and writes draft output results for CMA review. Nothing here is signed, filed or sent.

## What the system is

- **Specialist costing agent for all costing.** One agent runs the costing for every company. The company profile names the costing method.
- **Costing knowledge base for all costing.** General costing knowledge that applies to any company.
- **Industry knowledge base for the company industry.** One folder for each industry.
- **Rule engine for each company.** Shared checks, plus that company's own rules.
- **Added part: one folder per company.** Profile, mapping, company knowledge, company rules and source data.

A new part can be added when a company needs it. The work uses only the data given. Missing figures are not filled in. Year conflicts and mismatches stay as review items for the CMA.

## Parts in this repository

The general system is in `general_costing_system/`.

| Part | Where |
|---|---|
| Specialist costing agent | `general_costing_system/specialist_costing_agent/` |
| Costing methods | `general_costing_system/specialist_costing_agent/methods/` |
| Costing knowledge base for all costing | `general_costing_system/knowledge_base/` |
| Industry knowledge base | `general_costing_system/industry_knowledge_base/` |
| Rule engine | `general_costing_system/rule_engine/` |
| Company folders | `general_costing_system/companies/` |
| Output results | `general_costing_system/outputs/` |

Structure guides: `general_costing_system/structure_guide_en.md` and `general_costing_system/structure_guide_gu.md`.

## Earlier README

The earlier root README described only the Kothi Steel costing system for 2017-18. That earlier system is still in this repository:

- Root files: `agent/`, `data/`, `knowledge_base/`, `rule_engine/`, `outputs/`
- Combined write-up: `kothi_costing_system_gu.md` and `kothi_costing_system_en.md`
- Mapping: `input_output_mapping_gu.md` and `input_output_mapping_en.md`
- Unchanged copy: `general_costing_system/legacy_kothi/`

This README now describes the general costing system, which covers every company on `main`, including Kothi Steel.

## Companies on main

| Company | Folder | Industry | Method |
|---|---|---|---|
| Kothi Steel Limited, Godhra | `kothi_steel` | steel | `control_sheet_process_costing` |
| Denis Chem Lab Limited, Chhatral, Kalol | `denis_chem_lab` | pharmaceutical formulations and IV fluids | `department_allocation_formulation_costing` |
| HK Ispat Private Limited, Godhra | `hk_ispat` | steel | `hk_sizewise_control_costing` |
| M V Omni Projects (India) Limited, Ahmedabad | `mv_omni_projects` | construction and infrastructure | `construction_project_activity_costing` |
| Hester Biosciences Limited, Ahmedabad | `hester_biosciences` | animal vaccines and biologicals | `animal_vaccine_process_costing` |
| Arvind Limited, Naroda Road, Ahmedabad | `arvind_limited` | textiles | `textile_division_process_costing` |

`companies/_template/` is the starting folder for a new company.

## Input, mapping and output

Each company folder holds:

- `company_profile.json` — name, period, industry, and costing method
- `mapping.json` — which input files, sheets and cells fill the costing, and which outputs they produce
- `knowledge_base/` — facts about that company
- `rules/` — that company's rules
- `data/company_source/` — the input files and the supplied output files, read only

The mapping Markdown file shows how the inputs are used to fill the data, and how the output results are produced.

| Company | Mapping | Flow of work | Workflow image |
|---|---|---|---|
| Kothi Steel | `input_output_mapping_gu.md`, `input_output_mapping_en.md` | earlier Kothi Steel system at the repository root | not in the general output folder |
| Denis Chem Lab | `general_costing_system/outputs/denis_chem_lab/denis_input_output_mapping_gu.md` | `general_costing_system/outputs/denis_chem_lab/denis_flow_gu.md` | `general_costing_system/outputs/denis_chem_lab/denis_costing_workflow.png` |
| HK Ispat | `general_costing_system/outputs/hk_ispat/hk_ispat_input_output_mapping_gu.md` | `general_costing_system/outputs/hk_ispat/hk_ispat_flow_gu.md` | `general_costing_system/outputs/hk_ispat/hk_ispat_costing_workflow.png` |
| M V Omni Projects | `general_costing_system/outputs/mv_omni_projects/mv_omni_input_output_mapping_gu.md` | `general_costing_system/outputs/mv_omni_projects/mv_omni_flow_gu.md` | `general_costing_system/outputs/mv_omni_projects/mv_omni_costing_workflow.png` |
| Hester Biosciences | `general_costing_system/outputs/hester_biosciences/hester_biosciences_input_output_mapping_gu.md` | `general_costing_system/outputs/hester_biosciences/hester_biosciences_flow_gu.md` | `general_costing_system/outputs/hester_biosciences/hester_biosciences_costing_workflow.png` |
| Arvind Limited | `general_costing_system/outputs/arvind_limited/arvind_limited_input_output_mapping_gu.md` | `general_costing_system/outputs/arvind_limited/arvind_limited_flow_gu.md` | `general_costing_system/outputs/arvind_limited/arvind_limited_costing_workflow.png` |

English copies of the mapping and flow files are beside the Gujarati files.

## Flow of work from input to final output

1. Receive the company inputs and the supplied outputs.
2. Store the files in that company's `data/company_source/` folder and check them.
3. Read the company profile, the industry, and the year as labelled. Keep a year conflict for CMA review.
4. Use the mapping to read the input data.
5. Run the specialist costing method named in the profile.
6. Rebuild the costing from the given data and compare it with the supplied outputs.
7. Reconcile cost profit with financial profit.
8. Run the rule engine for that company.
9. Write the draft report, the CMA review list, the mapping, the flow, and the workflow image.
10. The CMA reviews the draft. The draft is not signed, filed or sent.

## Workflow image

The workflow image shows the same path, from the inputs to the CMA review, with an explanation under the steps.

![Hester Biosciences Limited costing workflow](general_costing_system/outputs/hester_biosciences/hester_biosciences_costing_workflow.png)

## How to run

```
cd general_costing_system
python3 run.py --company kothi_steel
```

Use the company folder name in place of `kothi_steel`. Results are written to `general_costing_system/outputs/<company>/`.

## Adding a company

1. Copy `general_costing_system/companies/_template/` to `general_costing_system/companies/<company>/`.
2. Fill the profile, and put the given files in `data/company_source/`.
3. Write the mapping from those inputs to the output results.
4. Add company knowledge and company rules.
5. If the industry is new, add `industry_knowledge_base/<industry>/`.
6. If the costing layout is new, add a method in `specialist_costing_agent/methods/`.
7. Run `python3 run.py --company <company>`.
8. Keep the result as a draft for CMA review.

## Review

Use only the data given. Do not invent figures. Keep year conflicts and mismatches as review items for the CMA. All outputs are drafts for CMA review.
