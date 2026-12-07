"""Check the actual publishing folder for broken local resources and metadata."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1] / 'site'
DOMAIN = 'https://moazalnor.me'
errors = []


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.headings = 0
        self.canonical = None
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if attributes.get('id'):
            identifier = attributes['id']
            if identifier in self.ids:
                errors.append(f'{self.path.name}: duplicate id {identifier}')
            self.ids.add(identifier)
        if tag == 'h1':
            self.headings += 1
        if tag == 'link' and attributes.get('rel') == 'canonical':
            self.canonical = attributes.get('href')
        if tag == 'img' and attributes.get('src') and not attributes.get('alt'):
            errors.append(f'{self.path.name}: image is missing descriptive alt text')
        for key in ('href', 'src', 'data-zoom'):
            if attributes.get(key):
                self.links.append(attributes[key])


documents = {path.resolve(): Document(path) for path in ROOT.glob('*.html')}
if not (ROOT / 'index.html').is_file():
    errors.append('Missing index.html')


def check_link(source, value):
    link = urlsplit(value)
    if link.scheme or link.netloc:
        return
    if not link.path:
        target = source.resolve()
    else:
        base = ROOT if link.path.startswith('/') else source.parent
        target = (base / unquote(link.path).lstrip('/')).resolve()
        if target.is_dir():
            target = target / 'index.html'
    if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
        errors.append(f'{source.name}: missing local resource {value}')
    elif link.fragment and target in documents and unquote(link.fragment) not in documents[target].ids:
        errors.append(f'{source.name}: missing anchor {value}')


for path, document in documents.items():
    if document.headings != 1:
        errors.append(f'{path.name}: expected one h1, found {document.headings}')
    expected = DOMAIN + ('/' if path.name == 'index.html' else '/' + path.name)
    if document.canonical != expected:
        errors.append(f'{path.name}: incorrect canonical URL')
    for value in document.links:
        check_link(path, value)

for path in ROOT.rglob('*.css'):
    for value in re.findall(r'url\([\s\"\']*([^\)\"\']+)', path.read_text()):
        check_link(path, value.strip())

for path in ROOT.rglob('*'):
    if path.is_file() and path.suffix in {'.html', '.js', '.css', '.txt', '.xml'}:
        if 'flashygrape16.chatgpt.site' in path.read_text():
            errors.append(f'{path.name}: stale preview URL')
if (ROOT / '.openai').exists():
    errors.append('Hosting-specific metadata must not be deployed to GitHub Pages')
if (ROOT / 'CNAME').read_text().strip() != 'moazalnor.me':
    errors.append('Incorrect CNAME')
try:
    sitemap = ET.parse(ROOT / 'sitemap.xml')
    for location in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc'):
        url = urlsplit(location.text)
        if url.netloc != 'moazalnor.me':
            errors.append('Incorrect sitemap domain')
        check_link(ROOT / 'index.html', url.path)
except ET.ParseError as exc:
    errors.append(f'Invalid sitemap: {exc}')

if errors:
    raise SystemExit('\n'.join(errors))
print(f'Validated {len(documents)} pages, local links, images, fonts, sitemap, and domain metadata.')
