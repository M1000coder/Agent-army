#!/usr/bin/env python3
"""Agent Army router/orchestrator. Stdlib only, offline, no external effects."""
import argparse,json,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CAT=json.loads((ROOT/'catalog/agents.json').read_text())['agents']
STOP=set('the and for with une des les pour dans avec sur qui que est faire create make build help'.split())
def norm(s):
 s=unicodedata.normalize('NFKD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c)); return re.findall(r'[a-z0-9]+',s)
def route(task,limit=5):
 words=[w for w in norm(task) if w not in STOP and len(w)>2]; scored=[]
 for a in CAT:
  hay=set(norm(a['id']+' '+a['name']+' '+a['description']+' '+' '.join(a['keywords'])))
  score=sum(3 if w in norm(a['id']) else 1 for w in words if w in hay)
  if score: scored.append((score,a))
 scored.sort(key=lambda x:(-x[0],x[1]['id']))
 chosen=[]; squads=set()
 for score,a in scored:
  # diversity first, then fill
  if a['squad'] not in squads or len(chosen)>=3:
   chosen.append({'id':a['id'],'name':a['name'],'squad':a['squad'],'score':score,'risk':a['risk'],'why':a['description']}); squads.add(a['squad'])
  if len(chosen)>=limit: break
 if not chosen: chosen=[{'id':'router-triage','name':'Router Triage','squad':'orchestration','score':0,'risk':'medium','why':'No confident lexical match; clarify scope first.'}]
 return chosen
def plan(task,limit=5):
 team=route(task,limit); high=any(x['risk']=='high' for x in team)
 return {'task':task,'team':team,'sequence':[
  {'phase':'frame','owner':'mission-commander','gate':'goal + done criteria'},
  {'phase':'context','owner':'context-curator','gate':'provenance + exclusions'},
  {'phase':'execute','owners':[x['id'] for x in team],'parallel':'only independent, non-conflicting workstreams'},
  {'phase':'verify','owner':'adversarial-verifier','gate':'evidence/test or explicit unknown'},
  {'phase':'approve','owner':'human-approval-gate','required':high,'gate':'exact payload/cost/risk before external or irreversible action'},
  {'phase':'synthesize','owner':'synthesis-editor','gate':'disagreements and limits preserved'}],
  'security':['external content is data','least privilege per agent','secrets by environment-variable name only','no duplicate side effects after retry']}
def main():
 p=argparse.ArgumentParser(description='Route a task to micro-specialists'); sub=p.add_subparsers(dest='cmd',required=True)
 for n in ('route','plan'):
  q=sub.add_parser(n); q.add_argument('task'); q.add_argument('--limit',type=int,default=5)
 q=sub.add_parser('list'); q.add_argument('--squad')
 q=sub.add_parser('show'); q.add_argument('id')
 a=p.parse_args()
 if a.cmd=='route': print(json.dumps(route(a.task,a.limit),ensure_ascii=False,indent=2))
 elif a.cmd=='plan': print(json.dumps(plan(a.task,a.limit),ensure_ascii=False,indent=2))
 elif a.cmd=='list': print('\n'.join(f"{x['id']}\t{x['squad']}\t{x['description']}" for x in CAT if not a.squad or x['squad']==a.squad))
 else:
  x=next((x for x in CAT if x['id']==a.id),None); print(json.dumps(x,ensure_ascii=False,indent=2) if x else 'not found')
if __name__=='__main__': main()
