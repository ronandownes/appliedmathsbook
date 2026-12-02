"""Check source integrity and packaged local links without network calls."""
from pathlib import Path
from collections import Counter
from lxml import etree, html
from urllib.parse import urlsplit, unquote
import json
ROOT=Path(__file__).resolve().parents[1]
tree=etree.parse(str(ROOT/'source/main.ptx'));tree.xinclude();root=tree.getroot();xml_id='{http://www.w3.org/XML/1998/namespace}id'
ids=[el.get(xml_id) for el in root.iter() if el.get(xml_id)]
errors=[]
for key,n in Counter(ids).items():
    if n>1:errors.append(f'Duplicate ID: {key}')
known=set(ids)
for x in root.iter('xref'):
    for key in (x.get('ref') or '').split():
        if key not in known:errors.append(f'Missing cross-reference: {key}')
for im in root.iter('image'):
    if not (ROOT/'assets'/im.get('source','')).is_file():errors.append(f'Missing image: {im.get("source")}')
    if not ''.join(im.find('description').itertext()).strip():errors.append('Missing image description')
coverage=json.loads((ROOT/'source/learning-outcomes/coverage.json').read_text())
for row in coverage['domains']:
    if row['target'] not in known:errors.append('Unresolved outcome map: '+row['target'])
for ex in root.iter('exercise'):
    if ex.find('answer') is None and ex.find('solution') is None:errors.append('Exercise missing feedback')
site=ROOT/'site'
checked=0
for p in site.rglob('*.html'):
    # The native runtime contains self-contained third-party demonstration pages.
    if '_static' in p.parts:continue
    doc=html.parse(str(p));checked+=1
    for node in doc.xpath('//*[@href or @src]'):
        for attr in ('href','src'):
            raw=node.get(attr)
            if not raw:continue
            u=urlsplit(raw)
            if u.scheme or u.netloc or not u.path or u.path.startswith('/'):continue
            base = site/'book' if 'knowl' in p.relative_to(site).parts else p.parent
            target=(base/unquote(u.path)).resolve()
            if not target.exists():errors.append(f'{p.relative_to(site)}: missing {raw}')
report={'chapters':len(root.findall('.//chapter'))-1,'worked_examples':len(root.findall('.//example')),'exercises':len(root.findall('.//exercise')),'projects':len(root.findall('.//project')),'figures':len(root.findall('.//figure')),'mapped_domains':len(coverage['domains']),'source_words':len(' '.join(root.itertext()).split()),'local_html_pages_checked':checked,'errors':errors}
print(json.dumps(report,indent=2))
if errors:raise SystemExit(1)
