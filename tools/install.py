#!/usr/bin/env python3
"""Install selected squads into .claude/agents. Preview by default."""
import argparse,shutil
from pathlib import Path
R=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(); p.add_argument('--squad',action='append',default=[]); p.add_argument('--all',action='store_true'); p.add_argument('--target',default='.claude/agents'); p.add_argument('--apply',action='store_true'); a=p.parse_args()
ids=[]
if a.all: ids=[x.stem for x in (R/'.claude/agents').glob('*.md')]
for s in a.squad: ids += (R/'squads'/f'{s}.txt').read_text().splitlines()
ids=sorted(set(ids)); target=Path(a.target)
print(f"{len(ids)} agents -> {target} ({'APPLY' if a.apply else 'PREVIEW'})")
for i in ids: print('-',i)
if a.apply:
 target.mkdir(parents=True,exist_ok=True)
 for i in ids:
  dst=target/f'{i}.md'
  if dst.exists(): print('skip existing',dst); continue
  shutil.copy2(R/'.claude/agents'/f'{i}.md',dst)
