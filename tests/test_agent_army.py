import json,subprocess,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'tools'))
import agent_army
class T(unittest.TestCase):
 def test_catalog(self): self.assertGreaterEqual(len(agent_army.CAT),200)
 def test_route_video(self): self.assertTrue(any('video' in x['id'] or 'editing' in x['id'] for x in agent_army.route('montage vidéo hook sous-titres voix',8)))
 def test_route_security(self): self.assertTrue(any(x['squad']=='security-law' or 'security' in x['id'] for x in agent_army.route('cybersecurity prompt injection privacy',8)))
 def test_plan_gates(self):
  p=agent_army.plan('legal health finance advice'); self.assertEqual(p['sequence'][3]['owner'],'adversarial-verifier')
 def test_validate(self): self.assertEqual(subprocess.run([sys.executable,str(ROOT/'tools/validate.py')],capture_output=True).returncode,0)
if __name__=='__main__': unittest.main()

class Completeness(unittest.TestCase):
 def test_every_squad_complete(self):
  import collections
  counts=collections.Counter(a['squad'] for a in agent_army.CAT)
  for squad,n in counts.items():
   if squad!='orchestration': self.assertGreaterEqual(n,28,squad)
 def test_every_agent_deep(self):
  for a in agent_army.CAT:
   self.assertTrue(a['workflow'] and a['rubric'] and a['pitfalls'] and a['inputs'],a['id'])
   self.assertEqual(len(a['evals']),3,a['id'])
   self.assertTrue(a['output_contract'] and a['escalation'],a['id'])
 def test_route_each_domain(self):
  cases={'business':'pricing churn subscription unit economics',
         'science-learning':'biology spaced repetition exam revision',
         'life-health':'home safety fire alarm insurance',
         'security-law':'gdpr contract incident response privacy',
         'engineering':'rust compiler observability reliability',
         'creative-media':'illustration typography color comic',
         'general':'fact check logic fallacy critical thinking'}
  for squad,task in cases.items():
   self.assertTrue(any(x['squad']==squad for x in agent_army.route(task,8)),(squad,task))
