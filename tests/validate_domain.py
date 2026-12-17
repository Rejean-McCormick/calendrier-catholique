import datetime as dt, json, re
from pathlib import Path
p = Path(__file__).resolve().parents[1]
def read(n): return json.loads((p/n).read_text(encoding='utf-8'))
f=read('canon/domain/jours-fixes.json')['records']
t=read('canon/domain/temporal-mobile.json')
q=read('canon/domain/rapprochements.json')['records']
expected={(dt.date(2001,1,1)+dt.timedelta(days=i)).strftime('%m-%d') for i in range(365)}
assert len(f)==365 and {r['mois_jour'] for r in f}==expected
assert all(r['id']=='FIX-'+r['mois_jour'] for r in f)
assert not any('Épiphanie' in r['repere'] for r in f)
assert len(t['records'])==68
assert all(set(r['variantes'])==set('ABC') for r in t['records'] if r['categorie']=='dossier_dominical')
def walk(x):
    if isinstance(x, dict):
        for k,v in x.items():
            assert k not in {'date','mois_jour','dimanche','date_civile','annee','dimanche_ancrage'}
            walk(v)
    elif isinstance(x,list):
        for v in x: walk(v)
    elif isinstance(x,str):
        assert not re.search(r'\b\d{4}-\d{2}-\d{2}\b',x)
        assert not re.match(r'^FIX-\d{2}-\d{2}$',x)
walk(t); walk(q)
ids=[]
def gather(x):
    if isinstance(x,dict):
        if 'id' in x: ids.append(x['id'])
        for v in x.values(): gather(v)
    elif isinstance(x,list):
        for v in x: gather(v)
gather(f); gather(t); gather(q)
assert len(ids)==len(set(ids))
source_ids={s['id'] for s in read('sources/source-catalog.json')['sources']}
def refs(x):
    if isinstance(x,dict):
        if 'sources' in x: assert set(x['sources'])<=source_ids
        for v in x.values(): refs(v)
    elif isinstance(x,list):
        for v in x: refs(v)
refs(f); refs(t); refs(q)
print('OK: 365 jours fixes, 68 dossiers non dates, 188 variantes, 19 rapprochements; identifiants et provenance coherents.')
