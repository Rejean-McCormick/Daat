"""Check only this candidate export against exact owner files."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def verify():
    data=json.loads((ROOT/'contracts/contract-catalog.a11.json').read_bytes());seen=set()
    if data['format']!='koa.owner-contract-catalog.v1' or data['classification']!='OBSERVED_SNAPSHOT_CANDIDATE':raise ValueError('Catalogue format')
    for c in data['contracts']:
        if c['id'] in seen or c['owner']!=data['owner']:raise ValueError('Catalogue identity')
        seen.add(c['id'])
        for f in c['files']:
            rel=f['path'];p=ROOT/rel
            if f['repo']!=data['owner'] or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_./-]{0,249}',rel) or any(x in ('','.','..') for x in rel.split('/')) or not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(ROOT) or hashlib.sha256(p.read_bytes()).hexdigest()!=f['sha256']:raise ValueError('Owner reference differs: '+rel)
    return len(seen)
if __name__=='__main__':print('Owner reference export:',verify(),'entries; not qualified')
