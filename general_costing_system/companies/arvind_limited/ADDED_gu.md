# અરવિંદ લિમિટેડ - શું ઉમેર્યું (મુસદ્દો)

CMAની તપાસ માટેનો મુસદ્દો. સહી, ફાઇલ કે મોકલેલ નથી. આ કામમાં GitHub અપડેટ કર્યું નથી.

- companies/arvind_limited/: profile, mapping, કંપની knowledge base, કંપનીના નિયમો (rules.json, rules_en.md, rules_gu.md, company_rules.py), સ્ત્રોત નકલો અને SHA256SUMS.
- specialist_costing_agent/methods/textile_division_process_costing.py: કાપડના વિભાગ પ્રમાણેના પ્રોસેસ કોસ્ટિંગ માટે નવી પદ્ધતિ. તે વર્કબુકનાં સૂત્રો ફરી ગણવા specialist_costing_agent/methods/_arvind_formula_engine.py વાપરે છે. જૂની પદ્ધતિઓ બદલાઈ નથી.
- industry_knowledge_base/textiles/: કાપડ માટે નવું industry knowledge base, ફક્ત અરવિંદની ફાઇલો પરથી. બીજાં industry knowledge base બદલ્યાં નથી.
- outputs/arvind_limited/: ગણતરીની ફાઇલો, મુસદ્દા રિપોર્ટ, CMA review યાદી, mapping, flow અને workflow ચિત્ર, અંગ્રેજી અને ગુજરાતીમાં.

ચલાવો: python3 run.py --company arvind_limited
