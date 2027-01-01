#!/usr/bin/env python3
"""General rule engine for costing (DRAFT FOR CMA REVIEW).

Shared by every company:
  - rule helpers (make a rule result, compare two values with a tolerance)
  - the list of general checks: checks that apply to costing in general, whatever the company
  - a runner that runs a company's own rule set and marks each result as general or company

Each company keeps its own rule set in companies/<company>/rules/. Company-specific checks
(company file names, sheets, cells, plants, products, known differences) stay there.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

TOL_RS = 1.0      # rupees
TOL_MT = 0.001    # MT


def make_rule(rid, group, en, gu, source, status, expected=None, actual=None, diff=None, note_en="", note_gu=""):
    return {"id": rid, "group": group, "check_en": en, "check_gu": gu, "source": source, "status": status,
            "expected": expected, "actual": actual, "difference": diff, "note_en": note_en, "note_gu": note_gu}


def compare(rid, group, en, gu, source, expected, actual, tol, note_en="", note_gu="", fail_status="FAIL"):
    if expected is None or actual is None:
        return make_rule(rid, group, en, gu, source, "REVIEW", expected, actual, None,
                         note_en or "Value missing.", note_gu or "આંકડો મળ્યો નથી.")
    d = actual - expected
    st = "PASS" if abs(d) <= tol else fail_status
    return make_rule(rid, group, en, gu, source, st, expected, actual, d, note_en, note_gu)


def general_checks():
    with open(os.path.join(HERE, "general_checks.json"), encoding="utf-8") as f:
        return json.load(f)


def run_company_rules(company_rules_module, ctx):
    """Run the company's rule set and tag each result with its scope (general or company)."""
    results = company_rules_module.run_rules(ctx)
    general_ids = set()
    for g in general_checks():
        general_ids.update(g.get("company_rule_ids", []))
        for prefix in g.get("company_rule_prefixes", []):
            general_ids.update(r["id"] for r in results if r["id"].startswith(prefix))
    for r in results:
        r["scope"] = "general" if r["id"] in general_ids else "company"
    return results
