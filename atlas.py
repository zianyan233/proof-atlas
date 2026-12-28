#!/usr/bin/env python3
"""Proof Atlas: offline catalogue and explicit, partial proof dependency maps."""
import argparse
import collections
import csv
import html
import io
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent
LEVELS = {
    "module": "Lean module · 模块",
    "scoped": "Scoped Lean · 局部",
    "conditional": "Conditional Lean · 有前提",
    "python": "Python · 计算",
    "note": "Note · 研究笔记",
    "collection": "Collection · 合集",
}
STATES = {"source", "premise", "candidate", "withdrawn"}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def load(root=ROOT):
    topics = json.loads((root / 'data/topics.json').read_text(encoding='utf-8'))
    records = []
    for path in sorted((root / 'data/records').glob('*.json')):
        item = json.loads(path.read_text(encoding='utf-8'))
        require(item['id'] == path.stem, f'{path.name}: id mismatch')
        records.append(item)
    return topics, records


def valid_path(path):
    return bool(path and not path.startswith('/') and '\\' not in path
                and all(p not in {'', '.', '..'} for p in path.split('/')))


def validate(topics, records):
    """Return claim -> (record, claim); never infer a proof edge from tags."""
    require(records, 'empty catalogue')
    for key, names in topics.items():
        require(re.fullmatch(r'[a-z0-9-]+', key) and len(names) == 2, 'bad topic')
    seen, claims = set(), {}
    for r in records:
        k = r['id']
        require(re.fullmatch(r'[a-z0-9][a-z0-9._-]*', k), k)
        require(r['topic'] in topics and r['evidence'] in LEVELS, k + ': classification')
        require(all(isinstance(r[f], str) and r[f].strip() for f in ('title', 'scope')), k + ': title/scope')
        require(isinstance(r['authors'], list) and r['authors'] and
                all(isinstance(a, str) and a.strip() for a in r['authors']), k + ': authors')
        require(re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+', r['repository']), k + ': repository')
        require(re.fullmatch(r'[a-f0-9]{40}', r['revision']), k + ': pin a commit')
        require(r['pdf'] is None or (valid_path(r['pdf']) and r['pdf'].lower().endswith('.pdf')), k + ': PDF')
        require(type(r['lean_files']) is int and r['lean_files'] >= 0, k + ': Lean file count')
        require(isinstance(r['doi'], list), k + ': DOI array')
        for d in r['doi']:
            require(re.fullmatch(r'10\.\d{4,9}/[-._;()/:a-zA-Z0-9]+', d), k + ': DOI')
        for v in [k, r['repository'], *r['doi']]:
            require(v.lower() not in seen, k + ': duplicate ' + v)
            seen.add(v.lower())
        for s in r['sources']:
            u = urlsplit(s['url'])
            require(u.scheme == 'https' and u.hostname and not u.username and
                    not re.search(r'\s', s['url']) and s['label'], k + ': source')
        bindings = set()
        for c in r['claims']:
            key = c['key']
            if 'module' in c or 'declaration' in c:
                pair = (c['module'], c['declaration'])
                require(all(pair) and pair not in bindings, key + ': ambiguous Lean binding')
                bindings.add(pair)
            require(re.fullmatch('[a-z][a-z0-9.-]*', key) and key not in claims, 'bad/duplicate claim ' + key)
            require(c['status'] in STATES and c['statement'].strip(), key + ': status or statement')
            require(valid_path(c['path']) and re.fullmatch(r'[1-9]\d*(-[1-9]\d*)?', c['lines']), key + ': locator')
            bounds = list(map(int, c['lines'].split('-')))
            require(bounds[0] <= bounds[-1], key + ': reversed lines')
            deps = c['requires']
            require(isinstance(deps, list) and len(set(deps)) == len(deps), key + ': requires')
            claims[key] = r, c
    from graphlib import TopologicalSorter
    edges = {k: c['requires'] for k, (_, c) in claims.items()}
    for k, deps in edges.items():
        for dep in deps:
            require(dep in claims, k + ': missing ' + dep)
    tuple(TopologicalSorter(edges).static_order())
    return claims


def closure(claims, key, reverse=False):
    require(key in claims, 'unknown claim: ' + key)
    adj = collections.defaultdict(set)
    for k, (_, c) in claims.items():
        for parent in c['requires']:
            a, b = (parent, k) if reverse else (k, parent)
            adj[a].add(b)
    seen, todo = set(), [key]
    while todo:
        k = todo.pop()
        if k not in seen:
            seen.add(k)
            todo.extend(adj[k])
    return sorted(seen - {key})


def effective(claims, key):
    state = claims[key][1]['status']
    upstream = {claims[k][1]['status'] for k in closure(claims, key)}
    if state != 'withdrawn' and 'withdrawn' in upstream:
        return 'needs-review'
    if state == 'source' and 'candidate' in upstream:
        return 'depends-on-candidate'
    if state == 'source' and 'premise' in upstream:
        return 'conditional'
    return state


def blob(r, path, lines=None):
    url = r['repository'] + '/blob/' + r['revision'] + '/' + quote(path)
    return url if not lines else url + '#L' + lines.replace('-', '-L')


def clean(x):
    return html.escape(' '.join(x.split()), quote=False).replace('|', '&#124;').replace('[', '&#91;').replace(']', '&#93;')


def source_groups(records):
    groups = collections.defaultdict(set)
    for r in records:
        for s in r['sources']:
            groups[s['url'].split('#')[0]].add(r['id'])
    return {k: sorted(v) for k, v in sorted(groups.items()) if len(v) > 1}


def render(topics, records, claims):
    out = {}
    count = collections.Counter(r['topic'] for r in records)
    home = '[Proof Atlas](../README.md) · [中文](../README.zh-CN.md)'
    nav = home + ' · [CSV](catalog.csv) · [Map](claims.md)'
    index = [home, '# Browse the collection · 分类浏览',
             'Counts refer to records, not solved problems. One primary topic per record.',
             '| Topic | 方向 | Records |\n|:---|:---|---:|']
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator='\n')
    writer.writerow(['id', 'topic', 'evidence', 'title', 'zh', 'authors', 'repository', 'DOIs', 'PDF', 'Lean files', 'revision'])
    for r in records:
        row = [r['id'], r['topic'], r['evidence'], r['title'], r.get('zh',''), '; '.join(r['authors']),
               r['repository'], '; '.join(r['doi']), blob(r, r['pdf']) if r['pdf'] else '', r['lean_files'], r['revision']]
        writer.writerow(["'" + v if isinstance(v, str) and v.lstrip().startswith(('=', '+', '-', '@')) else v for v in row])
    out['catalog.csv'] = buf.getvalue()
    for topic, (en, zh) in topics.items():
        if not count[topic]:
            continue
        index.append(f'| [{en}]({topic}.md) | [{zh}]({topic}.md) | {count[topic]} |')
        page = [nav + ' · [Topics](README.md)', f'# {en} · {zh}',
                f'{count[topic]} records · [Evidence labels / 核验口径](../docs/method.md) · DOI links follow the original entries.']
        for r in sorted((x for x in records if x['topic'] == topic), key=lambda x:x['title'].casefold()):
            k = r['id']
            page.append('## ' + clean(r['title']))
            if r.get('zh') and r['zh'] != r['title']:
                page.append(clean(r['zh']))
            actions = [f"[Repository]({r['repository']})", f"[Record](../data/records/{k}.json)"]
            if r['pdf']:
                actions.append('[PDF](' + blob(r, r['pdf']) + ')')
            if r['lean_files']:
                actions.append(f"[Tree · {r['lean_files']} Lean]({r['repository']}/tree/{r['revision']})")
            actions.extend(f'[{doi}](https://doi.org/{quote(doi)})' for doi in r['doi'])
            if r['claims']:
                actions.append('[Dependencies](claims.md#' + k + ')')
            page.append('**' + LEVELS[r['evidence']] + '** · ' + ' · '.join(actions))
            page.append(clean(', '.join(r['authors'])))
            if any(effective(claims, c['key']) in ('withdrawn', 'needs-review') for c in r['claims']):
                page.append('> **Review required · 涉及撤回的命题，需复查**')
            page.append(r['scope'])
            if r.get('scope_zh') and r['scope_zh'] != r['scope']:
                page.append(r['scope_zh'])
            if r.get('verification'):
                page.append('**Reported checks** · ' + clean(r['verification']))
            for s in r['sources']:
                page.append('[Source · ' + clean(s['label']) + '](' + s['url'].replace('(', '%28').replace(')', '%29') + ')')
        out[topic+'.md'] = '\n\n'.join(page) + '\n'
    out['README.md'] = '\n\n'.join(index[:3]) + '\n\n' + '\n'.join(index[3:]) + '\n\n' + nav + ' · [Common sources](sources.md)\n'
    listing = [nav, '# Shared readings · 共同文献',
               'Same source URL ignoring page fragments. This is not a proof dependency. 同一来源不代表互相证明。']
    for url, ids in source_groups(records).items():
        listing.extend(['[Source](' + url.replace('(', '%28').replace(')', '%29') + ')',
                        '\n'.join(f'- [{k}](../data/records/{k}.json)' for k in ids)])
    out['sources.md'] = '\n\n'.join(listing) + '\n'
    graph = [home, '# Selected proof dependencies · 证明依赖',
             'Hand-mapped excerpts, not exhaustive proof terms or fresh Lean runs. An arrow goes from a prerequisite to its use. [Status guide](../docs/method.md)']
    for r in records:
        if not r['claims']:
            continue
        graph.append('## ' + r['id'])
        edges, table = [], ['| Claim | Effective state | Direct inputs | Statement & source |', '|---|---|---|---|']
        for c in r['claims']:
            k = c['key']
            for d in c['requires']:
                edges.append(f'  {d.replace(".", "_")}["{d}"] --> {k.replace(".", "_")}["{k}"]')
            link = blob(r,c['path'],c['lines'])
            table.append(f"| `{k}` | {effective(claims,k)} | {', '.join(c['requires']) or '—'} | [{clean(c['statement'])}]({link}) |")
        if edges:
            graph.append('```mermaid\nflowchart TD\n' + '\n'.join(edges) + '\n```')
        graph.append('\n'.join(table))
    out['claims.md'] = '\n\n'.join(graph) + '\n'
    return out


def build(root, views, check=False):
    folder = root / 'browse'
    if not check:
        folder.mkdir(exist_ok=True)
    for name, text in views.items():
        p = folder / name
        if check:
            require(p.is_file() and p.read_bytes()==text.encode(), 'stale: '+name)
        else:
            p.write_bytes(text.encode())
    extra = {p.name for p in folder.iterdir() if p.suffix in ('.md','.csv')} - views.keys()
    require(not extra, 'obsolete views (check before removing): '+str(extra))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='cmd',required=True)
    sub.add_parser('build', help='render browse/ from the JSON records')
    sub.add_parser('check', help='validate records, pins and acyclic references').add_argument('--views', action='store_true')
    find = sub.add_parser('search')
    find.add_argument('text', nargs='?', default='')
    find.add_argument('--topic')
    find.add_argument('--evidence', choices=LEVELS)
    find.add_argument('--json', action='store_true')
    for command in ('impact','needs'):
        sub.add_parser(command).add_argument('key')
    audit = sub.add_parser('audit', help='compare two trusted LeanProofAudit snapshots')
    audit.add_argument('paper_id')
    audit.add_argument('baseline')
    audit.add_argument('candidate')
    args = parser.parse_args()
    topics, records = load()
    graph = validate(topics, records)
    if args.cmd == 'audit':
        from audit_bridge import review
        report = review(records, graph, args.paper_id, args.baseline, args.candidate, closure)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return {'pass': 0, 'fail': 1, 'indeterminate': 2}[report['result']]
    if args.cmd == 'search':
        hits = [r for r in records if (not args.topic or r['topic']==args.topic)
                and (not args.evidence or r['evidence']==args.evidence)
                and args.text.casefold() in json.dumps([r,topics[r['topic']]],ensure_ascii=False).casefold()]
        if args.json:
            print(json.dumps(hits,ensure_ascii=False,indent=2))
        else:
            for r in hits:
                print(r['id'],r['evidence'],r['title'],r['repository'],sep='\t')
        return
    if args.cmd in ('impact','needs'):
        for key in closure(graph, args.key, args.cmd=='impact'):
            print(key, effective(graph,key),graph[key][0]['id'],sep='\t')
        return
    if args.cmd=='build' or args.views:
        build(ROOT,render(topics,records,graph),args.cmd=='check')
    print(f"{len(records)} records; {sum(len(r['doi']) for r in records)} record DOIs; {len(graph)} mapped claims; {sum(len(c['requires']) for _, c in graph.values())} dependencies")


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f'atlas: {exc}', file=sys.stderr)
        sys.exit(2)
