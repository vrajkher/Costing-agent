#!/usr/bin/env python3
"""Specialist costing agent for all costing (DRAFT FOR CMA REVIEW).

Usage:
    python3 specialist_costing_agent/costing_agent.py --company kothi_steel
    python3 run.py --company kothi_steel

The agent is not tied to one company. For each run it reads the company profile
(companies/<company>/company_profile.json), which names the company's industry,
its mapping (file names, sheets, cells, plants, products, year), its knowledge base
and its rule set. The calculation method named in the profile does the costing.
The agent only reads company files. It never signs, files, emails or uploads anything.
"""
import argparse, csv, importlib.util, json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
COMPANIES = os.path.join(ROOT, "companies")


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_jsonl(path):
    if not os.path.exists(path):
        return []
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def load_company(company_id):
    cdir = os.path.join(COMPANIES, company_id)
    profile = load_json(os.path.join(cdir, "company_profile.json"))
    profile["_dir"] = cdir
    profile["mapping_data"] = load_json(os.path.join(cdir, profile["mapping"]))
    return profile


def knowledge_used(profile):
    """Collect the knowledge bases the agent consults: general costing, industry, company."""
    cdir = profile["_dir"]
    kb = {
        "general_costing": load_jsonl(os.path.join(ROOT, "knowledge_base", "facts.jsonl")),
        "industry": load_jsonl(os.path.join(ROOT, "industry_knowledge_base", profile["industry"], "facts.jsonl")),
        "company": load_jsonl(os.path.join(cdir, profile["knowledge_base"], "facts.jsonl")),
    }
    return {k: len(v) for k, v in kb.items()}


def inr(x, dec=2):
    if x is None:
        return "-"
    if isinstance(x, str):
        return x
    neg = x < 0
    s = f"{abs(x):.{dec}f}"
    whole, _, frac = s.partition(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts + [tail])
    out = whole + ("." + frac if dec else "")
    return ("-" if neg else "") + out


def write_csv(path, rows, fields):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def Counter_(it):
    return Counter(it)


def write_reports(out_dir, ctx, result, profile, missing, PRODUCTS):
    P = ctx["products"]["products"]
    T = ctx["products"]["totals"]
    rec = ctx["reconciliation"]
    rules = ctx["rules"]
    counts = result["rule_counts"]
    bad = [r for r in rules if r["status"] in ("FAIL", "REVIEW")]
    names = {k: n for k, n, _, _ in PRODUCTS}

    def product_table(lang):
        h = ("| ઉત્પાદન | ઉત્પાદન MT | ઉત્પાદન પડતર ₹ | વેચાયેલ MT | વેચાણની પડતર ₹ | ચોખ્ખું વેચાણ ₹ | નફો ₹ |",
             "|---|---:|---:|---:|---:|---:|---:|") if lang == "gu" else (
             "| Product | Production MT | Cost of production ₹ | Sold MT | Cost of sales ₹ | Net sales ₹ | Margin ₹ |",
             "|---|---:|---:|---:|---:|---:|---:|")
        lines = list(h)
        for key, name, row, plant in PRODUCTS:
            d = P[key]
            lines.append(f"| {name} | {inr(d['production_qty'], 3)} | {inr(d['cost_of_production'])} | {inr(d['sold_qty'], 3)} | {inr(d['cost_of_sales'])} | {inr(d['net_sales'])} | {inr(d['margin'])} |")
        tot_lbl = "કુલ" if lang == "gu" else "Total"
        lines.append(f"| {tot_lbl} | {inr(T['production_qty'], 3)} | {inr(T['cost_of_production'])} | {inr(T['sold_qty'], 3)} | {inr(T['cost_of_sales'])} | {inr(T['net_sales'])} | {inr(T['margin'])} |")
        return "\n".join(lines)

    def rule_table(lang):
        lines = ["| નિયમ | સ્થિતિ | તપાસ | અપેક્ષિત | મળેલ | તફાવત |", "|---|---|---|---:|---:|---:|"] if lang == "gu" else \
                ["| Rule | Status | Check | Expected | Actual | Difference |", "|---|---|---|---:|---:|---:|"]
        for r in bad:
            chk = r["check_gu"] if lang == "gu" else r["check_en"]
            f = lambda x: inr(x, 3) if isinstance(x, float) else ("-" if x is None else str(x))
            lines.append(f"| {r['id']} | {r['status']} | {chk} | {f(r['expected'])} | {f(r['actual'])} | {f(r['difference'])} |")
        return "\n".join(lines)

    pc = result["product_comparison"]
    en = f"""# {profile["company_name"]} - Costing result (DRAFT FOR CMA REVIEW)

Period: {profile["period_en"]}. Prepared by the specialist costing agent. This is a draft. It is not signed, filed or sent.

## Flow

1. Inputs: trial balance, sales/excise/VAT/RM summary, sales ledgers, and the company workings (for quantities and allocation bases that are not in the input files).
2. Validation rules: {sum(counts.values())} rules run. PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.
3. Cost-centre allocation rebuilt from the P&L column and allocation bases: {len(ctx['control']['diffs'])} cells differ from the company Control sheet.
4. Product costing rebuilt and compared with the company Costing sheet: {pc['values_compared']} values compared, {len(pc['mismatches'])} differ by more than Rs. 1.
5. Reconciliation of cost profit with financial profit.
6. This draft report and the CMA review list.

## Product costing (rebuilt)

{product_table('en')}

## Reconciliation

| Item | ₹ |
|---|---:|
| Profit as per cost accounts | {inr(rec['cost_profit'])} |
| Add: incomes not considered in cost accounts | {inr(rec['incomes_not_in_cost'])} |
| Less: expenses not considered in cost accounts | {inr(rec['expenses_not_in_cost'])} |
| Stock valuation difference (finance - costing) | {inr(rec['stock_valuation_difference'])} |
| Profit as per financial accounts (rebuilt) | {inr(rec['financial_profit_rebuilt'])} |
| Profit as per financial accounts (books) | {inr(rec['financial_profit_books'])} |
| Difference | {inr(rec['difference'])} |

## Failed and review rules

{rule_table('en')}

## Inputs that are missing

""" + "\n".join(f"- {m[0]}: {m[2]}" for m in missing) + """

## CMA review

The CMA should check every FAIL and REVIEW item, decide the treatment, and only then approve. The agent does not sign or file.
"""
    gu = f"""# {profile["company_name"]} - પડતરનું પરિણામ (CMAની તપાસ માટે મુસદ્દો)

સમયગાળો: {profile["period_gu"]}. Specialist costing agent દ્વારા તૈયાર. આ મુસદ્દો છે. તેના પર સહી કરી નથી, તે ફાઇલ કર્યો નથી અને ક્યાંય મોકલ્યો નથી.

## કામનો ક્રમ

1. ઇનપુટ: ટ્રાયલ બેલેન્સ, વેચાણ/એક્સાઇઝ/VAT/કાચા માલનો સારાંશ, વેચાણ ખાતાં, અને કંપનીનું કાર્યપત્રક (ઇનપુટ ફાઇલોમાં ન હોય તેવા જથ્થા અને વહેંચણીના આધાર માટે).
2. તપાસના નિયમો: {sum(counts.values())} નિયમ ચલાવ્યા. PASS {counts.get('PASS', 0)}, FAIL {counts.get('FAIL', 0)}, REVIEW {counts.get('REVIEW', 0)}, INFO {counts.get('INFO', 0)}.
3. P&L ખાના અને વહેંચણીના આધાર પરથી ખર્ચ કેન્દ્રની વહેંચણી ફરી કરી: કંપનીના Control પત્રકથી {len(ctx['control']['diffs'])} ખાનાં જુદાં છે.
4. ઉત્પાદનની પડતર ફરી ગણીને કંપનીના Costing પત્રક સાથે સરખાવી: {pc['values_compared']} આંકડા સરખાવ્યા, {len(pc['mismatches'])}માં ₹1થી વધુ તફાવત છે.
5. પડતરના નફા અને નાણાકીય નફાનો મેળ.
6. આ મુસદ્દા અહેવાલ અને CMA માટે તપાસની યાદી.

## ઉત્પાદનની પડતર (ફરી ગણેલી)

{product_table('gu')}

## મેળ

| વિગત | ₹ |
|---|---:|
| પડતર હિસાબ મુજબ નફો | {inr(rec['cost_profit'])} |
| ઉમેરો: પડતર હિસાબમાં ન લીધેલી આવક | {inr(rec['incomes_not_in_cost'])} |
| બાદ: પડતર હિસાબમાં ન લીધેલો ખર્ચ | {inr(rec['expenses_not_in_cost'])} |
| સ્ટોક મૂલ્યાંકનનો તફાવત (નાણાકીય - પડતર) | {inr(rec['stock_valuation_difference'])} |
| નાણાકીય હિસાબ મુજબ નફો (ફરી ગણેલો) | {inr(rec['financial_profit_rebuilt'])} |
| નાણાકીય હિસાબ મુજબ નફો (ચોપડા) | {inr(rec['financial_profit_books'])} |
| તફાવત | {inr(rec['difference'])} |

## નિષ્ફળ અને તપાસવાના નિયમો

{rule_table('gu')}

## જે ઇનપુટ મળ્યા નથી

""" + "\n".join(f"- {m[1]}: {m[3]}" for m in missing) + """

## CMAની તપાસ

CMAએ દરેક FAIL અને REVIEW બાબત તપાસવી, તેની ગણતરી નક્કી કરવી, અને પછી જ મંજૂરી આપવી. Agent સહી કરતો નથી કે ફાઇલ કરતો નથી.
"""
    open(os.path.join(out_dir, "09_draft_report_en.md"), "w", encoding="utf-8").write(en)
    open(os.path.join(out_dir, "09_draft_report_gu.md"), "w", encoding="utf-8").write(gu)
    # CMA review list
    lines_en = ["# CMA review list (DRAFT)", "", "| Rule | Status | Check | Note | Source |", "|---|---|---|---|---|"]
    lines_gu = ["# CMA માટે તપાસની યાદી (મુસદ્દો)", "", "| નિયમ | સ્થિતિ | તપાસ | નોંધ | સ્ત્રોત |", "|---|---|---|---|---|"]
    for r in bad:
        clean = lambda s: str(s).replace("|", "/").replace("\n", " ")
        lines_en.append(f"| {r['id']} | {r['status']} | {clean(r['check_en'])} | {clean(r['note_en'])} | {clean(r['source'])} |")
        lines_gu.append(f"| {r['id']} | {r['status']} | {clean(r['check_gu'])} | {clean(r['note_gu'])} | {clean(r['source'])} |")
    lines_en += ["", "## Missing inputs", ""] + [f"- {m[0]}: {m[2]}" for m in missing]
    lines_gu += ["", "## જે ઇનપુટ મળ્યા નથી", ""] + [f"- {m[1]}: {m[3]}" for m in missing]
    open(os.path.join(out_dir, "10_cma_review_list_en.md"), "w", encoding="utf-8").write("\n".join(lines_en) + "\n")
    open(os.path.join(out_dir, "10_cma_review_list_gu.md"), "w", encoding="utf-8").write("\n".join(lines_gu) + "\n")



def run(company_id, data_dir=None, out_dir=None):
    profile = load_company(company_id)
    cdir = profile["_dir"]
    m = profile["mapping_data"]
    method = load_module(os.path.join(ROOT, "specialist_costing_agent", "methods", profile["method"] + ".py"), "method_" + profile["method"])
    rules_mod = load_module(os.path.join(cdir, profile["rules"]), "company_rules_" + company_id)
    general_rules = load_module(os.path.join(ROOT, "rule_engine", "rule_engine.py"), "general_rule_engine")
    data_dir = data_dir or os.path.join(cdir, profile["data_dir"])
    out_dir = out_dir or os.path.join(ROOT, "outputs", company_id)
    os.makedirs(out_dir, exist_ok=True)

    # A method module may run the whole company flow itself (for a layout the shared
    # Control-sheet flow below does not fit). It then writes its own outputs.
    if hasattr(method, "run_company"):
        return method.run_company(company_id=company_id, profile=profile, mapping=m, data_dir=data_dir,
                                  out_dir=out_dir, rules_module=rules_mod, rule_engine=general_rules,
                                  knowledge_used=knowledge_used(profile), root=ROOT)

    b = method.Books(data_dir, m)
    PRODUCTS = method.products(m)
    CENTRES = m["centres"]
    CENTRE_NAMES = m["centre_names"]
    ctx = {"books": b, "product_list": PRODUCTS, "mapping": m, "profile": profile}
    ctx["ledgers"] = method.load_ledgers(b, m)
    ctx["tb"] = method.load_tb(b, m)
    ctx["summary"] = method.load_summary(b, m)
    ctx["inputs"] = method.load_company_inputs(b, m)
    ctx["control"] = method.allocate_control(b, ctx["inputs"], m)
    ctx["quantities"] = method.compute_quantities(ctx["inputs"], m)
    ctx["products"] = method.compute_products(b, ctx["inputs"], ctx["control"], ctx["quantities"], m)
    ctx["reconciliation"] = method.reconcile(b, ctx["control"], ctx["products"], m)
    ctx["comparison"] = method.compare_products(b, ctx["products"], m)

    # rule engine for this company: shared general checks + this company's own rules
    rules = general_rules.run_company_rules(rules_mod, ctx)
    ctx["rules"] = rules
    missing = [tuple(x) for x in profile.get("missing_inputs", [])]

    led = []
    for k, lg in ctx["ledgers"].items():
        led.append({"ledger": k, "sheet": lg["sheet"], "lines": lg["lines"], "qty_mt": lg["qty"], "value_rs": lg["value"],
                    "net_sales_col_total": (lg["grand_total_row"] or {}).get("salescol"), "excise": lg["excise"],
                    "date_from": lg["date_from"], "date_to": lg["date_to"], "voucher_types": json.dumps(lg["voucher_types"])})
    write_csv(os.path.join(out_dir, "01_inputs_sales_ledgers.csv"), led, list(led[0].keys()))
    write_csv(os.path.join(out_dir, "02_trial_balance_vs_control.csv"), ctx.get("tb_mapping", []),
              ["control_row", "label", "tb_accounts", "tb_value", "control_value", "difference", "status"])
    rows = []
    for r, rr in sorted(ctx["control"]["rows"].items()):
        rows.append({"row": r, "label": rr["label"], "basis": rr["basis"], "pnl": rr["C"], "not_for_costing": rr["D"],
                     "direct": rr["E"], "balance": rr["F"], **{CENTRE_NAMES[c]: rr[c] for c in CENTRES}})
    write_csv(os.path.join(out_dir, "03_cost_centre_allocation_rebuilt.csv"), rows, list(rows[0].keys()))
    P = ctx["products"]["products"]
    prow = []
    for key, name, row, plant in PRODUCTS:
        d = P[key]
        prow.append({"product": name, "plant": plant, **{k: d.get(k) for k in [
            "production_qty", "rm_cost", "salaries", "power", "stores", "direct_expenses", "repairs", "depreciation",
            "factory_oh", "recoveries", "cost_of_production", "cop_per_mt", "opening_qty", "opening_value", "closing_qty",
            "closing_value", "closing_extra", "sold_qty", "cogs", "admin", "selling", "finance", "cost_of_sales",
            "net_sales", "margin", "cos_per_mt"]}})
    prow.append({"product": "TOTAL", "plant": "", **{k: v for k, v in ctx["products"]["totals"].items()}})
    write_csv(os.path.join(out_dir, "04_product_costing_rebuilt.csv"), prow, list(prow[0].keys()))
    write_csv(os.path.join(out_dir, "05_comparison_with_company_costing.csv"), ctx["comparison"],
              ["product", "field", "cell", "company", "rebuilt", "diff", "match"])
    rec = ctx["reconciliation"]
    write_csv(os.path.join(out_dir, "06_reconciliation.csv"), [{"item": k, "amount": v} for k, v in rec.items() if not isinstance(v, dict)] +
              [{"item": k, "amount": v} for k, v in rec["items"].items()], ["item", "amount"])
    write_csv(os.path.join(out_dir, "07_rule_results.csv"), rules,
              ["id", "group", "status", "check_en", "check_gu", "expected", "actual", "difference", "source", "note_en", "note_gu"])
    counts = Counter_(r["status"] for r in rules)
    result = {
        "status": "DRAFT FOR CMA REVIEW - not signed, not filed, not sent",
        "company": profile["company_name"],
        "period": profile["period_en"],
        "industry": profile["industry"],
        "method": profile["method"],
        "knowledge_bases_used": knowledge_used(profile),
        "rule_scope_counts": dict(Counter_(r.get("scope", "company") for r in rules)),
        "source_sha256": b.hashes,
        "rule_counts": dict(counts),
        "control_allocation_differences": ctx["control"]["diffs"],
        "product_comparison": {"values_compared": len(ctx["comparison"]),
                                "mismatches": [c for c in ctx["comparison"] if not c["match"]]},
        "totals": ctx["products"]["totals"],
        "reconciliation": rec,
        "quantities": ctx["quantities"],
        "missing_inputs": [{"en": x[0], "gu": x[1], "why_en": x[2], "why_gu": x[3]} for x in missing],
    }
    with open(os.path.join(out_dir, "08_costing_result.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False, default=str)
    write_reports(out_dir, ctx, result, profile, missing, PRODUCTS)
    result["_out_dir"] = out_dir
    return result


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Specialist costing agent for all costing (draft for CMA review)")
    ap.add_argument("--company", required=True, help="company folder name under companies/")
    ap.add_argument("--data", default=None, help="folder with the company source files")
    ap.add_argument("--out", default=None, help="output folder")
    a = ap.parse_args()
    res = run(a.company, a.data, a.out)
    if "control_allocation_differences" in res:
        summary = {"company": res["company"], "status": res["status"], "rule_counts": res["rule_counts"],
                   "control_differences": len(res["control_allocation_differences"]),
                   "product_values_compared": res["product_comparison"]["values_compared"],
                   "product_mismatches": len(res["product_comparison"]["mismatches"]),
                   "cost_profit": round(res["totals"]["margin"], 2),
                   "financial_profit_rebuilt": round(res["reconciliation"]["financial_profit_rebuilt"], 2),
                   "knowledge_bases_used": res["knowledge_bases_used"],
                   "rule_scope_counts": res["rule_scope_counts"]}
    else:
        # a method that runs the whole company flow reports its own summary
        summary = {k: res.get(k) for k in ("company", "status", "financial_year", "method", "rule_counts", "rule_scope",
                                          "knowledge_used", "control_differences", "product_values_compared",
                                          "product_mismatches", "ceta_values_compared", "ceta_mismatches")}
        summary["cost_profit"] = round(res["totals"]["margin"], 2)
        summary["financial_profit_rebuilt"] = round(res["reconciliation"]["financial_profit_rebuilt"], 2)
    print(json.dumps(summary, indent=1, ensure_ascii=False))
