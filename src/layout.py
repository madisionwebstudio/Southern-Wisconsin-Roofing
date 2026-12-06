"""Shared layout, components and structured data for the Southern Wisconsin Roofing site.

Pages are plain dicts (see content.py). build.py renders every page to <slug>/index.html.
"""
import html
import json
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, 'src', 'templates')

# TODO(client): set the live domain. Used for canonical URLs, Open Graph, schema and sitemap.
DOMAIN = 'https://www.YOUR-DOMAIN.com'

BUSINESS = {
    'name': 'Southern Wisconsin Roofing Co., Inc.',
    'short': 'Southern Wisconsin Roofing',
    'street': '3202 Kingsley Way',
    'city': 'Madison',
    'region': 'WI',
    'zip': '53713',
    'phone': '(608) 271-7171',
    'tel': '+16082717171',
    'hours': 'Mon–Fri, 7:00 AM – 5:00 PM',
    'founded': '1937',
    'years': date.today().year - 1937,
    # TODO(client): verify coordinates for 3202 Kingsley Way.
    'lat': 43.0317, 'lng': -89.4012,
    # TODO(client): real profile URLs (Google Business Profile, Facebook, LinkedIn, BBB) or leave empty.
    'same_as': [],
}

NAV = [
    ('/commercial-roofing/', 'Commercial'),
    ('/residential-roofing/', 'Residential'),
    ('/roof-repair/', 'Repairs'),
    ('/roof-maintenance/', 'Maintenance'),
    ('/about/', 'About'),
    ('/careers/', 'Careers'),
    ('/contact/', 'Contact'),
]


def tpl(name):
    with open(os.path.join(TPL, name), encoding='utf-8') as f:
        return f.read()


def esc(s):
    return html.escape(s, quote=True)


def url(slug):
    return DOMAIN + slug


def icon(name, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} aria-hidden="true"><use href="#i-{name}"/></svg>'


def img(name, alt, sizes='(min-width:1000px) 560px, 100vw', w=1200, h=800, eager=False, style=''):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    st = f' style="{style}"' if style else ''
    return (f'<img src="/assets/img/{name}-640.jpg" srcset="/assets/img/{name}-640.jpg 640w, /assets/img/{name}-1200.jpg 1200w" '
            f'sizes="{sizes}" alt="{esc(alt)}" width="{w}" height="{h}" {load} decoding="async"{st}>')


# ---------------------------------------------------------------- structured data

def business_node(full=False):
    b = BUSINESS
    node = {
        '@type': 'RoofingContractor',
        '@id': url('/#business'),
        'name': b['name'],
        'url': url('/'),
        'telephone': '+1-608-271-7171',
        'foundingDate': b['founded'],
        'priceRange': '$$',
        'image': url('/assets/img/commercial-rooftop-equipment-1200.jpg'),
        'address': {'@type': 'PostalAddress', 'streetAddress': b['street'], 'addressLocality': b['city'],
                    'addressRegion': b['region'], 'postalCode': b['zip'], 'addressCountry': 'US'},
        'geo': {'@type': 'GeoCoordinates', 'latitude': b['lat'], 'longitude': b['lng']},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
                                       'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
                                       'opens': '07:00', 'closes': '17:00'}],
    }
    if b['same_as']:
        node['sameAs'] = b['same_as']
    if full:
        from content import CITIES, SERVICES
        node['description'] = ("Madison's original roofing company, established in 1937. Commercial flat roofing (TPO, EPDM, "
                               "built-up), roof replacement, tear-offs, roof repair and leak response, preventive maintenance "
                               "programs, new construction and residential roofing throughout Dane County, Wisconsin.")
        node['areaServed'] = [{'@type': 'City', 'name': f"{c['name']}, WI"} for c in CITIES if c['slug'] != 'dane-county'] + \
                             [{'@type': 'AdministrativeArea', 'name': 'Dane County, WI'}]
        node['hasOfferCatalog'] = {'@type': 'OfferCatalog', 'name': 'Roofing services', 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['name'], 'url': url(s['url'])}} for s in SERVICES]}
    return node


def breadcrumb_node(crumbs):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': url(u)} for i, (u, n) in enumerate(crumbs)]}


def faq_node(faqs, slug):
    return {'@type': 'FAQPage', '@id': url(slug + '#faq'), 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in faqs]}


def service_node(name, slug, desc, service_type, area='Dane County, WI'):
    return {'@type': 'Service', '@id': url(slug + '#service'), 'name': name, 'serviceType': service_type,
            'url': url(slug), 'description': desc, 'provider': {'@id': url('/#business')},
            'areaServed': {'@type': 'City' if area != 'Dane County, WI' else 'AdministrativeArea', 'name': area}}


def strip_tags(s):
    import re
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def schema_script(nodes):
    data = {'@context': 'https://schema.org', '@graph': nodes}
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=1) + '\n</script>'


# ---------------------------------------------------------------- layout

def head(p):
    canon = url(p['slug'])
    og = url('/assets/img/' + p.get('og_image', 'commercial-rooftop-equipment') + '-1200.jpg')
    robots = 'noindex, follow' if p.get('noindex') else 'index, follow, max-image-preview:large'
    return f'''<!DOCTYPE html>
<html lang="en-US">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['description'])}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#1b1d1f">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(BUSINESS['name'])}">
<meta property="og:title" content="{esc(p.get('og_title', p['title']))}">
<meta property="og:description" content="{esc(p['description'])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='10' fill='%231b1d1f'/%3E%3Cpath d='M8 38 32 16l24 22' fill='none' stroke='%23d9541e' stroke-width='7' stroke-linejoin='round'/%3E%3Crect x='18' y='42' width='28' height='6' fill='%23f7f4ef'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css">
<script>addEventListener('error',function(e){{var t=e.target;if(t&&t.tagName==='IMG'){{t.classList.add('is-missing')}}}},true);</script>
<script src="/assets/js/site.js" defer></script>
{schema_script(p['schema'])}
</head>
'''


def quote_href(p):
    return '#quote' if p.get('quote', True) else '/contact/#quote'


def header(p):
    cur = p['slug']
    items = []
    for u, n in NAV:
        active = cur == u or (u != '/' and cur.startswith(u))
        items.append(f'<li><a href="{u}"{" aria-current=\"page\"" if active else ""}>{n}</a></li>')
    nav = '\n          '.join(items)
    q = quote_href(p)
    logo = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="6" fill="#b3361b"/>'
            '<path d="M7 27 24 12l17 15" fill="none" stroke="#fff" stroke-width="4.5" stroke-linejoin="round"/>'
            '<path d="M13 31h22M13 36h22" stroke="#fff" stroke-width="3"/></svg>')
    return f'''<body>
<a class="skip" href="#main">Skip to main content</a>
{tpl('sprite.html')}
<header class="site-header">
  <div class="wrap">
    <div class="header-inner">
      <a class="logo" href="/" aria-label="Southern Wisconsin Roofing Co., Inc. home">
        {logo}
        <span class="logo-text"><span class="logo-name">Southern Wisconsin Roofing</span><span class="logo-sub">Est. 1937 · Madison</span></span>
      </a>
      <nav class="nav" aria-label="Primary">
        <ul>
          {nav}
        </ul>
      </nav>
      <a class="header-phone" href="tel:{BUSINESS['tel']}" data-track="call-header">{icon('phone')}{BUSINESS['phone']}</a>
      <a class="btn btn-primary header-cta" href="{q}" data-track="quote-header">Get a <span class="long">Free&nbsp;</span>Quote</a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu">
        {icon('menu')}
      </button>
    </div>
    <nav id="mobile-nav" class="mobile-nav" aria-label="Mobile">
      <ul>
        {nav}
      </ul>
      <a class="btn btn-white btn-block" href="tel:{BUSINESS['tel']}">{icon('phone')}Call {BUSINESS['phone']}</a>
    </nav>
  </div>
</header>
'''


def footer(p):
    f = tpl('footer.html').replace('{{YEAR}}', str(date.today().year))
    q = quote_href(p)
    return f'''{f}

<div class="mobile-bar" role="region" aria-label="Quick contact">
  <a class="btn btn-call" href="tel:{BUSINESS['tel']}" data-track="call-mobilebar">{icon('phone')}Call</a>
  <a class="btn btn-primary" href="{q}" data-track="quote-mobilebar">Free Quote</a>
</div>
</body>
</html>
'''


# ---------------------------------------------------------------- components

QF_OPTIONS = [
    ('commercial-repair', 'Commercial: roof repair / leak'),
    ('commercial-replacement', 'Commercial: roof replacement'),
    ('commercial-maintenance', 'Commercial: maintenance program'),
    ('new-construction', 'New construction roofing'),
    ('residential-repair', 'Residential: repair'),
    ('residential-replacement', 'Residential: roof replacement'),
    ('other', 'Not sure / other'),
]


def quick_form(p):
    sel = p.get('qf_default')
    opts = '\n'.join(f'              <option value="{v}"{" selected" if v == sel else ""}>{t}</option>' for v, t in QF_OPTIONS)
    return (tpl('quickform.html').replace('{{OPTIONS}}', opts)
            .replace('{{QF_TITLE}}', p.get('qf_title', 'Get a Free Quote'))
            .replace('data-form-name="hero-quick-quote"', f'data-form-name="quick-quote{p["slug"].replace("/", "-").rstrip("-")}"'))


def trust_bar():
    return tpl('trust.html')


def quote_section(title='Request Your Free Roofing Quote',
                  lead='Three quick steps, about 60 seconds. An estimator who knows Madison roofs will follow up to schedule your free inspection.'):
    return tpl('quote.html').replace('{{QUOTE_TITLE}}', title).replace('{{QUOTE_LEAD}}', lead)


def crumbs_html(crumbs):
    parts = []
    for i, (u, n) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            parts.append(f'<li aria-current="page">{esc(n)}</li>')
        else:
            parts.append(f'<li><a href="{u}">{esc(n)}</a></li>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + ''.join(parts) + '</ol></nav>'


def page_hero(p):
    points = ''.join(f'<li>{icon("check")}{pt}</li>' for pt in p.get('hero_points', []))
    pts = f'<ul class="hero-points">{points}</ul>' if points else ''
    right = quick_form(p) if p.get('quick_form', True) else p.get('hero_aside', '')
    q = quote_href(p)
    cls = 'hero page-hero' + ('' if right else ' no-aside')
    return f'''<section class="{cls}" aria-labelledby="page-title">
  <div class="wrap hero-inner">
    <div>
      {crumbs_html(p['crumbs'])}
      <p class="eyebrow">{p.get('eyebrow', 'Est. 1937 · Madison, WI')}</p>
      <h1 id="page-title">{p['h1']}</h1>
      <p class="hero-sub">{p['sub']}</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="tel:{BUSINESS['tel']}" data-track="call-hero">{icon('phone')}Call {BUSINESS['phone']}</a>
        <a class="btn btn-outline" href="{q}" data-track="quote-hero">{p.get('hero_cta', 'Request a Free Quote')} {icon('arrow')}</a>
      </div>
      {pts}
    </div>
    {right}
  </div>
</section>
'''


def section(inner, cls='on-light', label=None, sid=None, title_id=None):
    a = f' aria-labelledby="{title_id}"' if title_id else (f' aria-label="{esc(label)}"' if label else '')
    i = f' id="{sid}"' if sid else ''
    return f'<section class="section {cls}"{a}{i}>\n  <div class="wrap">\n{inner}\n  </div>\n</section>\n'


def head_block(eyebrow, title, tid, lead='', center=False):
    c = ' center' if center else ''
    l = f'<p class="lead{c}">{lead}</p>' if lead else ''
    return f'<div class="section-head{c}"><p class="eyebrow">{eyebrow}</p><h2 id="{tid}">{title}</h2>{l}</div>'


def split(tid, eyebrow, title, body_html, image, alt, reverse=False, cls='on-light', stamp=None, style=''):
    st = f'<div class="maint-stamp"><strong>{stamp[0]}</strong><span>{stamp[1]}</span></div>' if stamp else ''
    media = f'<div class="maint-media"><div class="ph" data-label="Photo">{img(image, alt, style=style)}</div>{st}</div>'
    text = f'<div class="prose-block"><p class="eyebrow">{eyebrow}</p><h2 id="{tid}">{title}</h2>{body_html}</div>'
    inner = f'<div class="maint-grid{" reverse" if reverse else ""}">{text if reverse else media}{media if reverse else text}</div>'
    return section(inner, cls=cls, title_id=tid)


def check_list(items):
    return '<ul class="check-list">' + ''.join(f'<li>{icon("check")}<span>{i}</span></li>' for i in items) + '</ul>'


def feature_grid(items, cols=3):
    """items: (icon, title, text)"""
    cards = ''.join(f'<div class="feat"><span class="feat-ico">{icon(ic)}</span><h3>{t}</h3><p>{x}</p></div>' for ic, t, x in items)
    return f'<div class="feat-grid cols-{cols}">{cards}</div>'


def faq_section(faqs, title='Frequently Asked Questions', tid='faq-title', lead='', slug=''):
    items = []
    for n, (q, a) in enumerate(faqs, 1):
        body = a if a.lstrip().startswith('<p') else f'<p>{a}</p>'
        items.append(f'''      <div class="faq-item">
        <h3><button class="faq-q" type="button" aria-expanded="false" aria-controls="faq-a{n}" id="faq-q{n}">{esc(q)}<span class="faq-icon" aria-hidden="true">{icon('plus').replace(' aria-hidden="true"', '')}</span></button></h3>
        <div class="faq-a" id="faq-a{n}" role="region" aria-labelledby="faq-q{n}" hidden>{body}</div>
      </div>''')
    lead_html = lead or f"Straight answers from a roofing contractor that's worked through {BUSINESS['years']} Wisconsin winters."
    return f'''<section class="section on-light" aria-labelledby="{tid}" id="faq">
  <div class="wrap faq-grid">
    <div class="faq-aside">
      <p class="eyebrow">FAQ</p>
      <h2 id="{tid}">{title}</h2>
      <p class="lead">{lead_html}</p>
      <div class="faq-box">
        <h3>Have a specific question?</h3>
        <p>Talk to an estimator about your building. No obligation.</p>
        <a class="btn btn-primary btn-block" href="tel:{BUSINESS['tel']}">{icon('phone')}{BUSINESS['phone']}</a>
      </div>
    </div>
    <div class="faq-list">
{chr(10).join(items)}
    </div>
  </div>
</section>
'''


def steps_section(title='A Straightforward 4-Step Roofing Process', lead='No pressure and no surprises. You\'ll know exactly what\'s happening on your roof, and why.', steps=None):
    steps = steps or [
        ('clip', 'Inspection', 'We walk the roof, check drains, seams, flashing and decking, and photograph everything we find.'),
        ('report', 'Detailed Proposal', 'An itemized written proposal with clear options (repair, restore or replace) and no vague line items.'),
        ('hammer', 'Professional Install', 'Experienced crews, safety-first job sites and daily cleanup, coordinated around your tenants or family.'),
        ('shield', 'Warranty &amp; Maintenance', 'Manufacturer and workmanship warranties, plus optional maintenance to keep your roof performing.'),
    ]
    lis = ''.join(f'<li><div class="step-ico" aria-hidden="true">{icon(i).replace(" aria-hidden=\"true\"", "")}</div><h3>{t}</h3><p>{x}</p></li>' for i, t, x in steps)
    return f'''<section class="section dark" aria-labelledby="process-title">
  <div class="wrap">
    {head_block('How it works', title, 'process-title', lead, center=True)}
    <ol class="steps">{lis}</ol>
    <div class="process-cta"><a class="btn btn-primary" href="#quote" data-track="quote-process">Start With a Free Inspection</a></div>
  </div>
</section>
'''


def leak_band():
    return f'''<section class="urgent" aria-labelledby="leak-title">
  <div class="wrap urgent-inner">
    <div class="urgent-icon" aria-hidden="true"><svg><use href="#i-drop"/></svg></div>
    <div>
      <h2 id="leak-title">Roof Leak? Fast Response.</h2>
      <p>Water coming through the ceiling, a ponding flat roof or storm damage? Call now and we'll get a crew out to find the source and stop further damage.</p>
    </div>
    <div>
      <a class="btn btn-white" href="tel:{BUSINESS['tel']}" data-track="call-leak">{icon('phone')}{BUSINESS['phone']}</a>
      <small>Mon–Fri 7 AM – 5 PM. <!-- TODO(client): add after-hours / emergency policy here --></small>
    </div>
  </div>
</section>
'''


def final_cta(title='Ready for a Roof You Don\'t Have to Worry About?', text='Free estimates for commercial and residential roofing across Dane County.', href='#quote'):
    return f'''<section class="final-cta" aria-labelledby="final-title">
  <div class="wrap final-inner">
    <div>
      <h2 id="final-title">{title}</h2>
      <p>{text}</p>
    </div>
    <div class="btn-row">
      <a class="btn btn-white" href="tel:{BUSINESS['tel']}">{icon('phone')}{BUSINESS['phone']}</a>
      <a class="btn btn-primary" href="{href}">Get a Free Quote</a>
    </div>
  </div>
</section>
'''


def related_services(exclude_url, title='Related Roofing Services', ids=None):
    from content import SERVICES
    svcs = [s for s in SERVICES if s['url'] != exclude_url]
    if ids:
        svcs = [s for s in svcs if s['url'] in ids]
    cards = ''.join(f'''<a class="rel-card" href="{s['url']}"><span class="feat-ico">{icon(s['icon'])}</span><span><strong>{s['name']}</strong><small>{s['short']}</small></span>{icon('arrow', 'rel-arrow')}</a>''' for s in svcs)
    return section(f'{head_block("Services", title, "rel-title")}<div class="rel-grid">{cards}</div>', cls='services on-light', title_id='rel-title')


def city_links(title='Serving Madison &amp; All of Dane County', exclude=None, service_label=None):
    from content import CITIES
    lis = ''.join(f'<li><a href="/roofing-{c["slug"]}-wi/">{icon("pin")}{c["name"] if c["slug"] != "dane-county" else "All Dane County"}</a></li>'
                  for c in CITIES if c['slug'] != exclude)
    lead = service_label or 'Our crews work on commercial and residential roofs throughout the greater Madison area.'
    return section(f'{head_block("Service area", title, "area-title", lead)}<ul class="city-list">{lis}</ul>',
                   cls='area on-light', title_id='area-title', sid='service-area')


def render(p):
    body = p['body']
    if p.get('quote', True):
        body += quote_section(*p.get('quote_text', ()))
    if p.get('closing'):
        body += p['closing']
    hero = p.get('hero_html') or page_hero(p)
    return head(p) + header(p) + '<main id="main">\n' + hero + body + '</main>\n' + footer(p)
