"""Add the site favicon to every HTML page. Run from the repo root: python add_favicon.py"""
import re
from pathlib import Path

TAGS = [
    '<link rel="icon" href="/images/favicon.ico" sizes="48x48">',
    '<link rel="icon" href="/images/favicon.svg" type="image/svg+xml">',
    '<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">',
]
# Matches existing favicon and apple-touch-icon links
OLD = re.compile(r'[ \t]*<link\b[^>]*\brel\s*=\s*["\'](?:(?:shortcut )?icon|apple-touch-icon(?:-precomposed)?)["\'][^>]*>[ \t]*\r?\n?', re.I)
HEAD_END = re.compile(r'[ \t]*</head\s*>', re.I)

for page in sorted(Path('.').rglob('*.htm*')):
    if '.git' in page.parts or 'node_modules' in page.parts:
        continue
    text = page.read_bytes().decode('utf-8', 'surrogateescape')
    nl = '\r\n' if '\r\n' in text else '\n'
    if not HEAD_END.search(text):
        print('SKIPPED (no </head>, add by hand):', page)
        continue
    block = ''.join('    ' + tag + nl for tag in TAGS)
    new = HEAD_END.sub(lambda m: block + m.group(0), OLD.sub('', text), count=1)
    if new != text:
        page.write_bytes(new.encode('utf-8', 'surrogateescape'))
        print('updated:', page)