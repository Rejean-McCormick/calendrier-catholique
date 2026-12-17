import json, collections, re
from pathlib import Path
p=Path(__file__).resolve().parents[1]
def read(f):return json.loads((p/f).read_text())
c=read('canon/domain/collection-themes.json'); l=read('canon/domain/liens-themes.json')['records']; rr=c['records']; ids={r['id']:r for r in rr}
assert len(ids)==len(rr)==80
assert collections.Counter(r['orientation'] for r in rr)=={'pratique':40,'abstrait':40}
assert all(ids[r['theme_complementaire_ref']]['theme_complementaire_ref']==r['id'] and ids[r['theme_complementaire_ref']]['famille']==r['famille'] and ids[r['theme_complementaire_ref']]['orientation']!=r['orientation'] for r in rr)
anchors={}
for f,axis in [('jours-fixes','fixe'),('temporal-mobile','temporal_non_date')]:
 def walk(x):
  if isinstance(x,dict):
   if 'mots_cles_recherche' in x: anchors[x['id']]=axis
   for v in x.values():walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(read('canon/domain/'+f+'.json'))
for r in read('canon/domain/rapprochements.json')['records']:anchors[r['id']]='rapprochement_non_date'
assert len({(r['ancrage_ref'],r['theme_collection_ref']) for r in l})==len(l)
assert {r['ancrage_ref'] for r in l}==set(anchors)
assert {r['theme_collection_ref'] for r in l}==set(ids)
for r in l:
 assert anchors[r['ancrage_ref']]==r['axe_ancrage'] and r['theme_collection_ref'] in ids
 if r['axe_ancrage']!='fixe':
  assert not re.search(r'FIX-\d{2}-\d{2}|\b\d{4}-\d{2}-\d{2}\b',json.dumps(r))
 assert not set(r)&{'date','date_civile','mois_jour','annee'}
for a in anchors:
 assert {ids[r['theme_collection_ref']]['orientation'] for r in l if r['ancrage_ref']==a}=={'pratique','abstrait'}
assert not c['liaison_corpus']['passages_refs']
sources={s['id'] for s in read('sources/source-catalog.json')['sources']}
assert all(set(r['sources'])<=sources for r in rr)
print(f'OK: {len(rr)} thèmes, {len(anchors)} ancrages, {len(l)} relations, équilibre et intégrité référentielle.')
