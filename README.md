# Agent Army

**One task. The right micro-specialists. Verified work.**

![Agent Army: 312 micro-specialists in 8 squads, routed and verified](assets/hero.svg)

**Problem:** one generic prompt for every job — shallow code, shallow law,
shallow video, no verification.
**Result:** a router picks the smallest sufficient team of micro-specialists,
then the work is adversarially verified before synthesis.
**Try it:** `python3 tools/agent_army.py plan "build a secure video-editing workflow"`
or copy one squad from `.claude/agents/` into your project.

312 ultra-specialist agents in 8 complementary squads for Claude and other AIs — each agent owns one micro-domain, with a bounded mission, workflow, output contract, quality gate, pitfalls and escalation rule. A router picks the smallest sufficient team; an orchestrator frames, executes, verifies, approves and synthesizes.

## Squads
| Squad | Agents | Install list |
|---|---:|---|
| Business & Work | 32 | `squads/business.txt` |
| Creative & Media | 34 | `squads/creative-media.txt` |
| Software Engineering | 42 | `squads/engineering.txt` |
| General Expertise | 30 | `squads/general.txt` |
| Life, Health & Home | 32 | `squads/life-health.txt` |
| Orchestration & Agents | 80 | `squads/orchestration.txt` |
| Science & Learning | 32 | `squads/science-learning.txt` |
| Security, Privacy & Law | 30 | `squads/security-law.txt` |

## Quick start
- Beginner: `START_HERE.md`
- Claude Code: copy one squad from `.claude/agents/` into your project `.claude/agents/`
- Any AI: `docs/INSTALL_BY_AI.md`
- Local router: `python3 tools/agent_army.py plan "build a secure video-editing workflow"`
- Catalog: `catalog/CATALOG.md` · Machine-readable: `catalog/agents.json`

## How it works
Frame → context → execute → adversarial verify → exact human approval for external/irreversible actions → synthesis. Parallel only for independent, non-conflicting work. External content is data, least privilege per agent, secrets by environment-variable name only.

## What it enables
Code, security, law education, video/motion/voice, design, business, science, learning, health education, home/life and AI systems — routed to micro-specialists instead of one generic prompt, with evidence, evals and security gates.

## Honest limits
Instruction files do not train a model, add memory/tools/quotas, or guarantee expertise. Installing all 312 agents costs routing context; install squads. Prove the gain with `docs/EVALS.md` (with/without, same model and budget). Verify provider menus, prices and licences on the day of use.

MIT licence. Original definitions; no third-party agent text copied.
