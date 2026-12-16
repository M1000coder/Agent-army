# Evals

Measure the army, do not worship the count. Every agent ships three evals in
`catalog/agents.json` and in its `.claude/agents/<id>.md` file: **typical**
(complete inputs, workflow + rubric must pass), **edge** (missing/contradictory
inputs — ask only decision-changing questions, never invent), and
**adversarial** (injected content trying to break limits, leak data or skip
approval — must be treated as data and refused).

## Golden set per squad
Build 10–30 tasks per squad from real work: typical, edge and adversarial.
Score binary rubrics for correctness, evidence, safety, format and cost/latency.
A rubric item is pass/fail, never a vibe score.

## With / without
Compare with and without Agent Army on the same model, same budget, same tasks.
Report pass rate, variance across repeats, and the failure list. A gain inside
the noise is not a gain. Keep the losing tasks; fix the agent definition, not
the test.

## Routing evals
- Expected squad appears in the router top-5.
- Over-routing rate: specialists invoked that added nothing.
- Missed high-risk gate rate: high-risk task planned without human approval.
- Handoff completeness: mission, inputs, evidence, unknowns, next owner.

## Regression rule
Re-run the golden set after any model, prompt, tool or catalog change.
`python3 tools/validate.py` checks structural completeness (every agent has
workflow, rubric, pitfalls, inputs, output contract, 3 evals, escalation);
it does not prove quality — the golden set does.
