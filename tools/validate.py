#!/usr/bin/env python3
import collections,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; data=json.loads((ROOT/'catalog/agents.json').read_text()); agents=data['agents']; errors=[]
ids=[a['id'] for a in agents]
if len(ids)!=len(set(ids)): errors.append('duplicate ids')
if data.get('count')!=len(agents): errors.append('count mismatch')
counts=collections.Counter(a['squad'] for a in agents)
for squad,n in counts.items():
 if squad!='orchestration' and n<28: errors.append(f'squad {squad} only {n} (<28, domain incomplete)')
for a in agents:
 for field in ('workflow','rubric','pitfalls','keywords','inputs','evals'):
  if not a.get(field): errors.append(f"{a['id']} empty {field}")
 if len(a.get('evals',[]))!=3: errors.append(f"{a['id']} evals != 3")
 if not a.get('output_contract') or not a.get('escalation'): errors.append(f"{a['id']} missing contract/escalation")
 p=ROOT/'.claude/agents'/f"{a['id']}.md"
 if not p.exists(): errors.append(f"missing {a['id']}"); continue
 t=p.read_text()
 for needle in (f"name: {a['id']}","description:","## Mission","## Inputs required","## Workflow","## Output contract","## Quality gate","## Evals","## Pitfalls","## Escalation"):
  if needle not in t: errors.append(f"{a['id']} missing {needle}")
 if len(t.split())<160: errors.append(f"{a['id']} too short")
text='\n'.join(p.read_text(errors='ignore') for p in ROOT.rglob('*') if p.is_file() and p.suffix in ('.md','.json','.py','.txt','.mdc','.toml') and 'validate.py' not in str(p))
for term in ('YOUR_NAME','YOUR_USERNAME','YOUR_PRIVATE_PROJECT'):
 if term.lower() in text.lower(): errors.append(f'personal term {term}')
if re.search(r'(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})',text): errors.append('possible secret')
print(f"{'OK' if not errors else 'FAIL'} {len(agents)} agents, {len(counts)} squads {dict(sorted(counts.items()))}")
for e in errors[:50]: print('-',e)
sys.exit(1 if errors else 0)
