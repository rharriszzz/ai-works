"""Render the standalone reading edition from the GitHub-readable manuscript."""
import argparse
from base64 import b64encode
from html import escape
from pathlib import Path
import re

from markdown_it import MarkdownIt

DIR = Path(__file__).resolve().parent
CHAPTERS = [
    ('start', 'Reading guide'), ('finder', 'Choose by job'),
    ('materials', 'Names and formulas'), ('bandgap', 'Bandgaps and light'),
    ('junctions', 'Doping and junctions'), ('logic', 'Silicon and CMOS'),
    ('losses', 'Power calculator'), ('power', 'Silicon, SiC or GaN'),
    ('diamond', 'Diamond electronics'), ('venus', 'Circuits on Venus'),
    ('wide', 'Oxides and wide gaps'), ('radio', 'Analog and radio'),
    ('oscilloscope', '110 GHz oscilloscope'), ('jitter', 'Timing and precision'),
    ('microscope', 'Inside a 40 GHz driver'), ('microwaves', 'Gunn diodes and YIG'),
    ('photonics', 'LEDs, lasers and fibre'),
    ('detectors', 'Cameras and detectors'), ('solar', 'Solar cells'),
    ('displays', 'Displays and organics'), ('atomic', '2D materials and tubes'),
    ('memory', 'Memory and computing'), ('quantum', 'MEMS, heat and spins'),
    ('process', 'Making wafers and chips'), ('packaging', 'Packaging and heat'),
    ('evidence', 'Checking a product claim'),
]
PARTS = {1:'Getting started', 4:'How devices work', 7:'Power and extreme conditions',
         12:'High-speed instruments', 17:'Light and images', 21:'New devices and memory',
         24:'From wafer to product'}
JOBS = ['logic','junctions','power','venus','radio','photonics','detectors','solar',
        'displays','photonics','memory','atomic','atomic','quantum']


def build():
    source = (DIR/'README.md').read_text(encoding='utf-8')
    html = MarkdownIt('commonmark', {'html': True}).enable('table').render(source)
    if re.search(r'\]\[[a-z0-9-]+\]', html):
        raise ValueError('Undefined reference in the guide')
    nav, pages = [], []
    for i, ((slug, label), chapter) in enumerate(
            zip(CHAPTERS, re.split('(?=<h2>)', html), strict=True), 1):
        if i in PARTS:
            part = PARTS[i]
        nav.append(f'<a href="#{slug}"><span>{i:02}</span>{escape(label)}</a>')
        if slug == 'finder':
            jobs = iter(JOBS)
            chapter = re.sub(r'<tr>\n<td>(.*?)</td>', lambda m:
                f'<tr>\n<td><a href="#{next(jobs)}">{m[1]}</a></td>', chapter)
            if next(jobs, None):
                raise ValueError('Missing job in the table')
        if slug == 'bandgap':
            chapter = re.sub(r'(<td[^>]*>)(.*?)((?:\d\.)\d+) eV</td>', lambda m:
                f'{m[1]}{m[2]}{m[3]} eV<i class="gapbar" style="width:{float(m[3])/6.1:.1%}"></i></td>', chapter)
        if slug == 'start':
            # Screen navigation already links to the PDF. Keep the PDF links public.
            chapter = chapter.replace('https://rharriszzz.github.io/ai-works/semiconductors/guide-', 'guide-')
        chapter = chapter.replace('href="https://rharriszzz.github.io/ai-works/semiconductors/#', 'href="#')
        pages.append(f'<article id="{slug}" aria-label="{escape(label)}">\n'
                     f'<div class="folio"><b>{i:02} &nbsp; / &nbsp; {part}</b>'
                     f'<span>Semiconductors &nbsp; · &nbsp; December 2026</span></div>\n'
                     f'{chapter}</article>')
    icon = b64encode((DIR.parent/'calendar/favicon.svg').read_bytes()).decode()
    page = (DIR/'template.html').read_text(encoding='utf-8')
    for key, content in [('icon', icon), ('nav', '\n'.join(nav)), ('chapters', '\n'.join(pages))]:
        page = page.replace('<!-- '+key+' -->', content)
    return page


def add_bookmarks(pdf, destination):
    """Add a navigable chapter index to the A4 file printed by Chrome."""
    import pymupdf

    with pymupdf.open(pdf) as doc:
        if len(doc) != len(CHAPTERS):
            raise ValueError('Print one chapter per page before creating bookmarks')
        toc = []
        for number, (_, name) in enumerate(CHAPTERS, 1):
            page = doc[number - 1]
            if not page.get_text().lstrip().startswith(f'{number:02}'):
                raise ValueError(f'Chapter {number} starts on the wrong page')
            if any(link.get('file') or link.get('uri', '').startswith('file:') for link in page.get_links()):
                raise ValueError(f'Local file link on page {number}')
            toc.append([1, name, number])
        doc.set_toc(toc)
        doc.set_metadata({**doc.metadata, 'title': 'A field guide to semiconductors',
                          'subject': 'Materials, instruments and manufacturing · December 2026'})
        doc.save(destination, garbage=4, deflate=True)


if __name__ == '__main__':
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--bookmark', type=Path, nargs=2, metavar=('PRINTED_PDF', 'OUTPUT_PDF'))
    options = args.parse_args()
    if options.bookmark:
        add_bookmarks(*options.bookmark)
    else:
        (DIR/'index.html').write_text(build(), encoding='utf-8')
