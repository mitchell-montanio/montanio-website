"""Add the site favicon to every HTML page. Run from the repo root: python add_favicon.py"""
import re
from pathlib import Path

TAG = '<link rel="icon" type="image/png" href="/images/m_favicon_simple_t.png">'
# Matches existing favicon links (not apple-touch-icon)
OLD = re.compile(r'[ \t]*<link\b[^>]*\brel\s*=\s*["\'](?:shortcut )?icon["\'][^>]*>[ \t]*\r?\n?', re.I)
HEAD_END = re.compile(r'</head\s*>', re.I)

for page in sorted(Path('.').rglob('*.htm*')):
    if '.git' in page.parts:
        continue
    text = page.read_bytes().decode('utf-8', 'surrogateescape')
    nl = '\r\n' if '\r\n' in text else '\n'
    if not HEAD_END.search(text):
        print('SKIPPED (no </head>, add by hand):', page)
        continue
    if TAG in text and len(OLD.findall(text)) == 1:
        continue
    new = OLD.sub('', text)
    new = HEAD_END.sub(lambda m: '    ' + TAG + nl + m.group(0), new, count=1)
    page.write_bytes(new.encode('utf-8', 'surrogateescape'))
    print('updated:', page)