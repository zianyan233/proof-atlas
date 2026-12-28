#!/usr/bin/env python3
"""Read a batch of arXiv HTML papers; print leads, never post issues."""
import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.parse import quote, urlencode
import atlas

REPO = 'zianyan233/proof-atlas'
ROOT = 'https://github.com/' + REPO
IDENT = re.compile(r'\d{4}\.\d{4,5}(?:v[1-9]\d*)?')
LINK = re.compile(r'(?i)\barxiv\.org/(?:pdf|html|abs)/(\d{4}\.\d{4,5})(?:v\d+)?(?!\d)')
MARK = re.compile(r'(?i)\b(?:open (?:problems?|questions?)|conjecture|future (?:work|directions?|research)|remains? open|we (?:ask|conjecture|leave open)|it would be interesting|is it (?:true|possible)|can one|does there exist)\b|^(?:question|problem)\s+\d',re.I)
HEAD = {'h1','h2','h3','h4','h5','h6'}


class Reader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.parts = []
        self.mode = None
        self.anchor = ''
        self.in_open = False
        self.rows = []
        self.title = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in {'img','br','hr','input','link','meta','wbr','source','area','base','col','embed','param','track'}:
            return
        hidden = bool(self.stack and self.stack[-1][2]) or tag in {
            'style','script','nav','footer','aside','annotation','svg','math'
        } or 'ltx_bibliography' in (a.get('class') or '').split()
        ident = a.get('id') or (self.stack[-1][1] if self.stack else '')
        self.stack.append((tag, ident, hidden))
        if hidden:
            return
        if tag in HEAD or tag=='p':
            self.parts, self.mode, self.anchor = [], tag, ident

    def handle_data(self, data):
        if self.mode and self.stack and not self.stack[-1][2]:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if not self.stack:
            return
        if tag == self.mode and not self.stack[-1][2]:
            text = ' '.join(''.join(self.parts).split())
            if tag=='h1' and not self.title:
                self.title=text[:160]
            if tag in {'h2','h3','h4'}:
                self.in_open=bool(re.search('open (questions?|problems?)|future (work|research)|conclusion',text,re.I))
            if text and tag!='h1' and (MARK.search(text) or
                    (self.in_open and tag=='p' and '?' in text)):
                self.rows.append((self.anchor, 'section' if tag in HEAD and self.in_open else
                                  'question' if self.in_open or tag in HEAD else 'lead'))
            self.parts, self.mode = [], None
        for j in range(len(self.stack)-1,-1,-1):
            if self.stack[j][0]==tag:
                del self.stack[j:]
                break


def overlaps(number, records, issues):
    key=number.split('v')[0]
    projects=sorted(r['id'] for r in records if key in LINK.findall(
        ' '.join(s['url'] for s in r['sources'])+' '+r['scope']))
    tickets=[]
    for i in issues:
        if re.search(r'(?<![\d.])'+re.escape(key)+r'(?!\d)',i['title']+' '+(i.get('body') or '')):
            tickets.append(str(int(i['number'])))
    return projects, tickets


def scan(number, source, records, issues):
    if not IDENT.fullmatch(number):
        raise ValueError('expected a modern numeric arXiv ID')
    parser=Reader()
    parser.feed(source)
    parser.close()
    if not parser.title:
        raise ValueError('missing article heading; check HTML manually')
    url='https://arxiv.org/html/'+number
    projects,tickets=overlaps(number,records,issues)
    lines=[f'### [{number}]({url}) · {atlas.clean(parser.title)}',
           'Catalogue matches · 已有同源条目：'+(', '.join(
               f'[{k}]({ROOT}/blob/main/data/records/{k}.json)' for k in projects) or '—'),
           'Matching issues · 可能重复：'+(', '.join(
               f'[#{n}]({ROOT}/issues/{n})' for n in tickets) or '—')]
    anchors=sorted(dict.fromkeys(parser.rows),key=lambda x: ['section','question','lead'].index(x[1]))
    if not anchors:
        lines.append('No explicit markers. Inspect the PDF manually. 未检出标记不代表没有开放问题。')
    for anchor,kind in anchors[:15]:
        label=atlas.clean(anchor or 'article')
        location=url+('#'+quote(anchor,safe='') if anchor else '')
        params=urlencode(dict(template='research.md',title=f'[Research] arXiv:{number} · {anchor[:80]} · '))
        lines.append(f'- {kind} · [{label}]({location}) · [Draft issue / 记录线索]({ROOT}/issues/new?{params})')
    if len(anchors)>15:
        lines.append(f'{len(anchors)-15} additional matches omitted.')
    return '\n\n'.join(lines[:3])+'\n\n'+'\n'.join(lines[3:])


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('ids',nargs='+',help='one to five modern arXiv IDs')
    cli.add_argument('--cache',type=Path,help='offline: directory of <id>.html')
    cli.add_argument('--issues',type=Path,help='local JSON from gh issue list')
    args=cli.parse_args()
    ids=list(dict.fromkeys(args.ids))
    if len(ids)>5 or not all(IDENT.fullmatch(k) for k in ids):
        cli.error('supply 1–5 numeric IDs, e.g. 2510.09128v2')
    topics,records=atlas.load()
    atlas.validate(topics,records)
    issues=json.loads(args.issues.read_text(encoding='utf-8')) if args.issues else []
    print('## Paper scout · 论文选题\n\nCandidates only. Check the exact question, later versions and independent work before starting. 仅定位线索，不判定问题仍开放。')
    print(f'\nIssue snapshot: {len(issues)} issues; not a lock.' if args.issues else '\nIssue matching **not run**.')
    good=0
    for i,k in enumerate(ids):
        print()
        try:
            if args.cache:
                body=(args.cache/(k+'.html')).read_bytes()
            else:
                if i:
                    time.sleep(3.2)
                body=subprocess.check_output(['curl','-q','-fsS','--max-time','35',
                    '--max-filesize','12582912','-A','ProofAtlas/1.0 (+'+ROOT+')',
                    'https://arxiv.org/html/'+k],timeout=40)
            print(scan(k,body.decode('utf-8'),records,issues))
            good+=1
        except (ValueError,OSError,subprocess.SubprocessError,RecursionError) as e:
            print(f'[{k}](https://arxiv.org/abs/{k}) — HTML unavailable; review manually.')
            print(f'{k}: {type(e).__name__}',file=sys.stderr)
    return 0 if good==len(ids) else 2


if __name__=='__main__':
    sys.exit(main())
