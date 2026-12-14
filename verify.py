from pathlib import Path
import json, sys, hashlib
if not __debug__:
    raise RuntimeError('Assertions required')
assert sys.argv[1:] in ([],['--siblings'])
rows=json.loads(Path('claims.json').read_text())
assert len(set(x['id'] for x in rows))==len(rows)==6
text=Path('WHITEPAPER.md').read_text()
assert all(x in text for x in ['366,844','284,317','1,390,639','3,969,077','9,333','2,222','245'])
for row in rows:
    assert row['method'] and row['excluded'] and len(row['sha256'])==64
    if len(sys.argv)>1:
        assert row['repository'] in {'benchmarks','recovery','research','quantum-vault'}
        folder=Path('..',row['repository']).resolve()
        target=(folder/row['path']).resolve()
        assert target.is_relative_to(folder)
        assert hashlib.sha256(target.read_bytes()).hexdigest()==row['sha256']
print('PASS six evidence entries', 'including sibling hashes' if len(sys.argv)>1 else 'structure only')
