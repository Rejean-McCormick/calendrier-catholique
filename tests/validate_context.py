import json,re,collections
from pathlib import Path
p=Path(__file__).resolve().parents[1]
def read(n):return json.loads((p/n).read_text())
def dom(n):return read('canon/domain/'+n+'.json')
char=dom('charte-contexte'); ref=dom('referentiel-ratings'); cat=dom('evenements-contextualises'); plan=dom('programmation-horaire')
assert len(char['invariants'])==10 and all(not a['modifiable_par_rating'] for a in char['invariants'])
anchors={r['ancrage_ref']:r['axe_ancrage'] for r in dom('liens-themes')['records']}
anchors.update({r['id']:'collection_libre' for r in dom('collection-themes')['records']})
anchors.update({r['id']:r['axe'] for r in cat['ancrages']})
assert len(anchors)==679
E={e['id']:e for e in cat['records']}; assert len(E)==len(cat['records'])==2716
assert collections.Counter(e['ancrage_ref'] for e in E.values())==dict.fromkeys(anchors,4)
for e in E.values():
 assert e['axe']==anchors[e['ancrage_ref']] and e['charte_ref']==char['id']
 r=e['rating']; ax=ref['axes']
 for k in ['enfants','posture_foi','moderation']:assert r[k] in ax[k]
 assert str(r['contradiction']) in ax['contradiction'] and set(r['sensibilites'])<=set(ax['sensibilites'])
 assert r['contradiction']!=3 or r['enfants']=='ADULTES'
 if e['parite_heure']=='paire':assert e['parole']=='corpus_autorise_seulement' and r['contradiction']==0 and r['posture_foi']=='LECTURE'
 if r['posture_foi']=='CRITIQUE':assert any('Questionnement critique' in w for w in r['avertissements'])
 if e['ancrage_ref'] in {'CTX-SUJET-AVORTEMENT','CTX-SUJET-SEXUALITE','CTX-SUJET-VIRGINITE','CTX-SUJET-POLITIQUE'}:assert r['enfants']=='ADULTES'
 if e['axe']!='fixe':assert not re.search(r'FIX-\d{2}-\d{2}|\b\d{4}-\d{2}-\d{2}\b',json.dumps(e))
assert len(plan['records'])==len({r['id'] for r in plan['records']})==679
assert {r['ancrage_ref'] for r in plan['records']}==set(anchors)
for x in plan['records']:
 assert x['axe']==anchors[x['ancrage_ref']] and len(x['plages'])==12
 for i,s in enumerate(x['plages']):
  h=8+i; assert s['debut']==f'{h:02}:00' and s['fin']==f'{h+1:02}:00'
  e=E[s['evenement_ref']]; assert e['parite_heure']==('impaire' if h%2 else 'paire')
  if h%2:
   assert e['format']=='entrees_sorties_discussions_libres'
   opts=[E[o] for o in s['options_annoncees_avant_publication_refs']]
   assert {o['rating']['posture_foi'] for o in opts}=={'AFFIRMATIVE','CRITIQUE'}
   assert all(o['parite_heure']=='impaire' and o['ancrage_ref']==e['ancrage_ref'] for o in opts)
  else:assert 'options_annoncees_avant_publication_refs' not in s
 if x['axe']!='fixe':assert not re.search(r'FIX-\d{2}-\d{2}|\b\d{4}-\d{2}-\d{2}\b',json.dumps(x))
print('OK: 679 gabarits, 2716 événements classifiés, 8148 plages, 10 invariants, parité, liens et séparation du mobile.')
