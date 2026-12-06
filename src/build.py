#!/usr/bin/env python3
"""Build the static site:  python3 src/build.py

Writes every page in content.PAGES to the repository root (index.html, <slug>/index.html, 404.html)
plus sitemap.xml and robots.txt. Commit the generated files; any static host can serve them.
"""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from layout import DOMAIN, ROOT, render  # noqa: E402
from content import PAGES  # noqa: E402


def out_path(slug):
    if slug == '/':
        return os.path.join(ROOT, 'index.html')
    if slug.endswith('.html'):
        return os.path.join(ROOT, slug.lstrip('/'))
    return os.path.join(ROOT, slug.strip('/'), 'index.html')


def main():
    seen = set()
    urls = []
    for p in PAGES:
        assert p['slug'] not in seen, f"duplicate slug {p['slug']}"
        seen.add(p['slug'])
        html = render(p)
        assert '{{' not in html, f"unreplaced template token on {p['slug']}"
        path = out_path(p['slug'])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        if p.get('sitemap', True) and not p.get('noindex'):
            urls.append(p['slug'])
        print(f"  {p['slug']:<36} -> {os.path.relpath(path, ROOT)}")

    today = date.today().isoformat()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f'  <url><loc>{DOMAIN}{u}</loc><lastmod>{today}</lastmod></url>')
    sm.append('</urlset>')
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w') as f:
        f.write('\n'.join(sm) + '\n')
    with open(os.path.join(ROOT, 'robots.txt'), 'w') as f:
        f.write(f'User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {DOMAIN}/sitemap.xml\n')
    print(f'Built {len(PAGES)} pages, sitemap with {len(urls)} URLs.')


if __name__ == '__main__':
    main()
