"""Give every page under games/ the shared link style and a back link. Run from the repo root."""
import re
from pathlib import Path

CSS = '<link rel="stylesheet" href="/games/links.css">'
landing = Path('games/index.html')

for page in sorted(Path('games').rglob('*.htm*')):
    text = page.read_bytes().decode('utf-8', 'surrogateescape')
    nl = '\r\n' if '\r\n' in text else '\n'
    new = text
    if CSS not in new:
        new = re.sub(r'</head\s*>', lambda m: CSS + nl + m.group(0), new, count=1, flags=re.I)
    href, label = ('/', 'Home') if page == landing else ('/games/', 'All games')
    if not re.search(r'href\s*=\s*["\']' + href + r'(index\.html)?["\']', new):
        link = f'<a class="back" href="{href}">&larr; {label}</a>'
        new = re.sub(r'<body\b[^>]*>', lambda m: m.group(0) + nl + link, new, count=1, flags=re.I)
    if new != text:
        page.write_bytes(new.encode('utf-8', 'surrogateescape'))
        print('updated:', page)