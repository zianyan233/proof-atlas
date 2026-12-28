"""Optional LeanProofAudit integration. Only reads local snapshot data."""
from hashlib import sha256
from pathlib import Path


def review(records, graph, paper_id, before, after, reach):
    try:
        from leanproofaudit.models import parse_snapshot_json, MAX_JSON_BYTES
        from leanproofaudit.compare import compare
    except ImportError as exc:
        raise ValueError('LeanProofAudit not available; see docs/audit.md') from exc

    def read(path):
        p = Path(path)
        if not p.is_file():
            raise ValueError('snapshot is not a regular file')
        with p.open('rb') as f:
            raw = f.read(MAX_JSON_BYTES + 1)
        return parse_snapshot_json(raw), sha256(raw).hexdigest()

    record = next((r for r in records if r['id'] == paper_id), None)
    if not record:
        raise ValueError('unknown project')
    names = {(c['module'], c['declaration']): c['key']
             for c in record['claims'] if 'declaration' in c}
    if not names:
        raise ValueError('no mapped declarations in this record')
    base, base_hash = read(before)
    new, new_hash = read(after)
    seen = {(d.module, d.name) for d in base.declarations}
    missing = names.keys() - seen
    if missing:
        raise ValueError('baseline missing mapped declarations: ' + str(sorted(missing)))
    diff = compare(base, new, strict_private=True, strict_axioms=True)
    direct, downstream, changes = set(), set(), []
    for ch in diff['changes']:
        key = names.get((ch['module'],ch['name']))
        if ch['category'] == 'module_changed':
            key = names.get((ch['before'],ch['name']))
        changes.append({**{k: ch[k] for k in ('module','name','category','severity')}, 'claim': key})
        if key:
            direct.add(key)
            downstream.update(reach(graph, key, reverse=True))
    affected = direct | downstream
    return {
        'schema':'proof-atlas.review/v1', 'record':paper_id,
        'reference_revision':record['revision'],
        'snapshot_sha256':[base_hash, new_hash], 'lean_version':base.lean_version,
        'policy':diff['policy'], 'result':diff['result'],
        'comparison_performed':diff['comparison_performed'],
        'mapped_declarations':len(names), 'direct':sorted(direct),
        'downstream':sorted(downstream-direct),
        'review_records':sorted({graph[k][0]['id'] for k in affected} |
                                ({paper_id} if diff['result']!='pass' or changes else set())),
        'changes':changes,
        'scope':'Structural comparison only. Pins and snapshots are not authenticated. Unmapped effects and proof bodies require separate review.'
    }
