"""Package native PreTeXt HTML and the reviewed PDF for GitHub Pages."""
from pathlib import Path
import shutil
from lxml import html, etree
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'output/web'
site=ROOT/'site'
reader=site/'book'
if not (source/'frontmatter.html').is_file():
    raise SystemExit('Build web first: pretext build web')
pdf=ROOT/'downloads/well-connected-applied-maths.pdf'
if not pdf.is_file():
    raise SystemExit('The reviewed downloadable PDF is missing.')
site.mkdir(exist_ok=True)
if reader.exists():
    shutil.rmtree(reader)  # Only this script-owned, reproducible output directory.
shutil.copytree(source,reader)
(site/'assets').mkdir(exist_ok=True)
for name in ['applied-maths-cover.png','five-dots.svg']:
    shutil.copy2(ROOT/'assets'/name,site/'assets'/name)
(site/'downloads').mkdir(exist_ok=True)
shutil.copy2(pdf,site/'downloads'/pdf.name)
shutil.copy2(ROOT/'assets/five-dots.svg',site/'favicon.svg')
(site/'.nojekyll').write_text('')
for path in reader.glob('*.html'):
    tree=html.parse(str(path));root=tree.getroot();root.set('lang','en-GB')
    body=root.find('body')
    nav=html.fragment_fromstring('<nav class="wc-book-nav" aria-label="Book and collection"><a href="../index.html">Book cover</a><a href="https://ronandownes.github.io/#books">All books</a><a href="https://ronandownes.github.io/">All resources</a><a href="../downloads/well-connected-applied-maths.pdf" download>Download PDF</a></nav>')
    body.insert(0,nav)
    if path.name=='frontmatter.html':
        section=root.xpath('//*[@id="frontmatter"]')
        if section:
            root.find('head/title').text = 'Applied Maths | Book cover'
            block=html.fragment_fromstring('<div class="wc-book-cover"><img src="external/applied-maths-cover.png" alt="Well Connected Applied Maths. Model. Solve. Interpret. Ronan Downes." width="1024" height="1536"><p><a class="wc-start" href="welcome.html">Start reading</a></p></div>')
            section[0].insert(0,block)
    head=root.find('head')
    js=etree.SubElement(head,'script',src='external/reading-support.js');js.set('defer','defer')
    path.write_text('<!DOCTYPE html>\n'+html.tostring(root,encoding='unicode',method='html'),encoding='utf-8')
print(f'Packaged {len(list(reader.glob("*.html")))} native reader pages into {site}')
