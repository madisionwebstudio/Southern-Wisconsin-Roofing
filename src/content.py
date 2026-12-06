"""Page content for the Southern Wisconsin Roofing site.

Edit copy here, then run:  python3 src/build.py
Anything marked TODO(client) needs a fact the business must supply or confirm.
Do not add testimonials, ratings, warranty lengths, certifications or project
claims unless the client has confirmed them.
"""
from layout import (BUSINESS, url, breadcrumb_node, business_node, check_list, city_links, faq_node, faq_section,
                  feature_grid, final_cta, head_block, icon, img, leak_band, related_services, section,
                  service_node, split, steps_section, tpl, trust_bar, quote_section, quick_form, esc)

Y = BUSINESS['years']
PHONE = BUSINESS['phone']
TEL = BUSINESS['tel']

# ---------------------------------------------------------------- services index
SERVICES = [
    {'url': '/commercial-roofing/', 'name': 'Commercial Roofing', 'short': 'Flat &amp; low-slope roofs for businesses', 'icon': 'building'},
    {'url': '/tpo-roofing/', 'name': 'TPO Roofing', 'short': 'Heat-welded, reflective single-ply', 'icon': 'shield'},
    {'url': '/epdm-roofing/', 'name': 'EPDM Roofing', 'short': 'Durable rubber membrane for cold climates', 'icon': 'shield'},
    {'url': '/built-up-roofing/', 'name': 'Built-Up Roofing', 'short': 'Multi-ply BUR &amp; gravel roofs', 'icon': 'building'},
    {'url': '/roof-repair/', 'name': 'Roof Repair &amp; Leaks', 'short': 'Find the source, stop the damage', 'icon': 'drop'},
    {'url': '/roof-replacement/', 'name': 'Roof Replacement', 'short': 'Tear-offs &amp; re-roofing', 'icon': 'hammer'},
    {'url': '/roof-maintenance/', 'name': 'Roof Maintenance', 'short': 'Inspections, reports, longer roof life', 'icon': 'cal'},
    {'url': '/new-construction-roofing/', 'name': 'New Construction', 'short': 'Roofing partner for GCs', 'icon': 'clip'},
    {'url': '/residential-roofing/', 'name': 'Residential Roofing', 'short': 'Roofs for Madison-area homes', 'icon': 'home'},
]

# ---------------------------------------------------------------- service area
# 'intro' is unique, factual, general local context. TODO(client): add real local projects per city
# (2-3 named jobs with photos make each page genuinely useful and avoid "doorway page" thin content).
CITIES = [
    {'slug': 'madison', 'name': 'Madison', 'img': 'commercial-flat-roof',
     'intro': "Madison is home base. Our shop on Kingsley Way on the city's south side has sent crews to Madison rooftops since 1937, from downtown commercial buildings and the near east side to west side office parks and established neighborhoods across the city.",
     'types': ['Office and retail buildings', 'Apartment and condo buildings', 'Warehouses and light industrial', 'Churches, schools and institutional buildings', 'Single-family homes and duplexes']},
    {'slug': 'middleton', 'name': 'Middleton', 'img': 'project-new-construction',
     'intro': "Just west of Madison, Middleton mixes busy business parks and commercial corridors with established and newer residential neighborhoods. We serve property managers, building owners and homeowners throughout the city.",
     'types': ['Business park and office buildings', 'Retail and mixed-use buildings', 'Multi-family and HOA properties', 'Single-family homes']},
    {'slug': 'fitchburg', 'name': 'Fitchburg', 'img': 'project-brick-home',
     'intro': "Fitchburg borders Madison's south side, minutes from our Kingsley Way shop. That short drive means fast inspections and quick leak response for Fitchburg's commercial buildings, industrial properties and homes.",
     'types': ['Commercial and industrial buildings', 'Office and tech campuses', 'Multi-family housing', 'Single-family homes']},
    {'slug': 'verona', 'name': 'Verona', 'img': 'project-suburban-home',
     'intro': "Southwest of Madison, Verona has seen steady commercial and residential growth. We handle new construction roofing for builders as well as repairs, replacements and maintenance for existing buildings and homes.",
     'types': ['New commercial construction', 'Retail and service buildings', 'Multi-family housing', 'Single-family homes']},
    {'slug': 'sun-prairie', 'name': 'Sun Prairie', 'img': 'project-apartment-building',
     'intro': "Northeast of Madison, Sun Prairie is one of Dane County's fastest-growing cities, with new apartment communities, commercial development and established neighborhoods that all need dependable roofing.",
     'types': ['Apartment and multi-family communities', 'Retail and commercial buildings', 'Industrial and warehouse space', 'Single-family homes']},
    {'slug': 'monona', 'name': 'Monona', 'img': 'project-lakeside-home',
     'intro': "Surrounded by Madison on the shore of Lake Monona, Monona's homes and businesses face wind off the water and hard Wisconsin winters. We repair and replace roofs on both commercial buildings and residences here.",
     'types': ['Lakeside and single-family homes', 'Retail and commercial buildings', 'Multi-family properties', 'Municipal and institutional buildings']},
    {'slug': 'mcfarland', 'name': 'McFarland', 'img': 'project-lakeside-home',
     'intro': "Southeast of Madison along Lake Waubesa, McFarland is a short trip from our shop. Homeowners and local businesses count on us for storm damage repair, roof replacement and preventive maintenance.",
     'types': ['Single-family homes', 'Small commercial buildings', 'Multi-family properties', 'Agricultural and outbuildings']},
    {'slug': 'waunakee', 'name': 'Waunakee', 'img': 'project-suburban-home',
     'intro': "North of Madison, Waunakee combines growing residential neighborhoods with commercial and light industrial buildings. We bring the same standard of work to a family home as to a business roof.",
     'types': ['Single-family homes', 'Commercial and retail buildings', 'Light industrial buildings', 'Multi-family housing']},
    {'slug': 'oregon', 'name': 'Oregon', 'img': 'project-brick-home',
     'intro': "South of Madison, the village of Oregon's homes and businesses deal with the same freeze-thaw cycles, snow loads and summer storms as the rest of Dane County. We inspect, repair and replace roofs throughout the village.",
     'types': ['Single-family homes', 'Main street and retail buildings', 'Commercial and industrial buildings', 'Multi-family properties']},
    {'slug': 'stoughton', 'name': 'Stoughton', 'img': 'project-epdm-roof',
     'intro': "Southeast of Madison on the Yahara River, Stoughton has a historic downtown alongside newer commercial and residential areas. Older buildings often need careful flat roof repair or replacement, which is work we've done for decades.",
     'types': ['Historic downtown commercial buildings', 'Industrial buildings', 'Single-family homes', 'Multi-family properties']},
    {'slug': 'deforest', 'name': 'DeForest', 'img': 'commercial-rooftop-equipment',
     'intro': "North of Madison along the interstate corridor, DeForest has a strong base of industrial, warehouse and distribution buildings, many with large low-slope roofs, plus growing residential neighborhoods.",
     'types': ['Warehouse and distribution buildings', 'Industrial and manufacturing facilities', 'Commercial buildings', 'Single-family homes']},
    {'slug': 'dane-county', 'name': 'Dane County', 'img': 'commercial-flat-roof',
     'intro': f"For {Y} years we've roofed commercial buildings and homes across Dane County, from Madison and its neighboring cities to the villages and towns beyond. If your property is in Dane County, we can get a crew there.",
     'types': ['Commercial and industrial buildings', 'Multi-family and HOA properties', 'Institutional buildings', 'Homes across the county']},
]

QUOTE_COMMERCIAL = ('Request Your Free Commercial Roofing Quote',
                    'Tell us about your building in three quick steps. An estimator will follow up to schedule a free roof inspection and written proposal.')
QUOTE_RESIDENTIAL = ('Request Your Free Home Roofing Quote',
                     'Three quick steps, about 60 seconds. We will call to set up a free inspection at a time that works for you.')


def svc_cta(prefill='commercial', service=None, label='Get a Free Quote'):
    s = f' data-service="{service}"' if service else ''
    return (f'<div class="btn-row" style="margin-top:28px"><a class="btn btn-primary" href="#quote" data-prefill="{prefill}"{s}>{label}</a>'
            f'<a class="btn btn-outline" href="tel:{TEL}">{icon("phone")}{PHONE}</a></div>')


def service_page(slug, title, description, h1, sub, crumbs, hero_points, body, faqs, svc_name, svc_type, svc_desc,
                 qf_default=None, quote_text=QUOTE_COMMERCIAL, og_image='commercial-flat-roof', eyebrow=None, qf_title=None):
    full = trust_bar() + body + faq_section(faqs, slug=slug, title=f'{svc_name} Questions') \
        + related_services(slug) + city_links()
    return {
        'slug': slug, 'title': title, 'description': description, 'h1': h1, 'sub': sub,
        'crumbs': crumbs, 'hero_points': hero_points, 'body': full, 'qf_default': qf_default,
        'quote_text': quote_text, 'og_image': og_image, 'eyebrow': eyebrow or f'Est. 1937 · {svc_name}',
        'qf_title': qf_title or 'Get a Free Quote',
        'schema': [business_node(), service_node(svc_name, slug, svc_desc, svc_type), faq_node(faqs, slug), breadcrumb_node(crumbs)],
    }


PAGES = []

# ================================================================ COMMERCIAL ROOFING
crumbs = [('/', 'Home'), ('/commercial-roofing/', 'Commercial Roofing')]
body = split('c-intro', 'Commercial roofing Madison WI', "A Commercial Roofer Built for Property &amp; Facility Managers", f'''
<p class="lead">When you manage a building, a roof problem is a tenant problem, a budget problem and a liability problem. For {Y} years, Madison's property managers, facility teams, HOAs and general contractors have called Southern Wisconsin Roofing because we answer the phone, show up when we say we will and document everything.</p>
{check_list(['<strong>Single-ply TPO and EPDM</strong> and <strong>built-up</strong> roofing systems for flat and low-slope roofs',
             '<strong>Photo-documented inspections</strong> and written proposals you can take to owners and boards',
             '<strong>Occupied-building experience:</strong> safety plans, tenant notices, protected entrances and clean sites',
             '<strong>Repair, restore or replace:</strong> honest options with the cost and expected life of each'])}
{svc_cta('commercial', label='Get a Commercial Quote')}''', 'commercial-flat-roof',
             'Large commercial flat roof with a mechanical penthouse in Madison, WI', stamp=('Since 1937', 'Commercial roofing for Dane County properties'))
body += section(head_block('Roof systems', 'Commercial Roofing Systems We Install', 'sys-title',
                           'Every building is different. We recommend the system that fits your roof deck, drainage, budget and how long you plan to own the property.', center=True)
                + feature_grid([
                    ('shield', '<a href="/tpo-roofing/">TPO Roofing</a>', 'White, heat-welded single-ply membrane. Reflective, strong seams and a popular choice for new roofs and re-roofs.'),
                    ('shield', '<a href="/epdm-roofing/">EPDM Roofing</a>', 'Synthetic rubber membrane with a long track record in cold climates and excellent flexibility through freeze-thaw cycles.'),
                    ('building', '<a href="/built-up-roofing/">Built-Up Roofing</a>', 'Multiple plies of reinforcing felts and bitumen, often with a gravel surface. Very durable and resistant to foot traffic.'),
                    ('drop', '<a href="/roof-repair/">Repairs &amp; Leak Response</a>', 'Seams, flashing, drains, curbs and punctures repaired by crews who work on flat roofs every day.'),
                    ('hammer', '<a href="/roof-replacement/">Tear-Offs &amp; Re-Roofing</a>', 'Full tear-off to the deck, insulation upgrades and new membrane, or a recover where code and conditions allow.'),
                    ('cal', '<a href="/roof-maintenance/">Maintenance Programs</a>', 'Scheduled inspections, drain clearing and condition reports that protect warranties and extend roof life.'),
                ]), cls='services on-light', title_id='sys-title')
body += section(head_block('Who we work with', 'Commercial Roofing for Every Kind of Building', 'who-title') + '<div class="two-col">' +
                check_list(['Office buildings and business parks', 'Retail centers and restaurants', 'Warehouses, distribution and light industrial',
                            'Apartment buildings, condos and HOAs', 'Schools, churches and institutional buildings', 'Medical and professional offices']) +
                f'''<div class="note-card"><h3>General contractors</h3><p>Need a roofing sub you can count on? We provide accurate bids, coordinate with your schedule and other trades, and install to the specifications and code requirements of the project.</p><a class="btn btn-primary" href="/new-construction-roofing/">New Construction Roofing</a></div></div>''',
                title_id='who-title')
body += leak_band() + steps_section()
faqs = [
    ('How much does a commercial flat roof cost in Madison, WI?', "Cost depends on roof size, the membrane system (TPO, EPDM or built-up), insulation required under the Wisconsin energy code, whether a full tear-off is needed, deck condition, drainage and rooftop penetrations, and site access. We inspect the roof first and give you a free, itemized written proposal so you can compare options and budget with confidence."),
    ('Should I repair, restore or replace my commercial roof?', "It depends on how much of the roof is wet or failing, the age of the system and how long you plan to own the building. Isolated damage on a roof with good remaining life is usually worth repairing. Widespread wet insulation, repeated leaks or an aging membrane usually point to replacement. We show you photos and explain the trade-offs of each option."),
    ('Can you work while our building is occupied?', "Yes. Most of our commercial work happens on occupied buildings. We plan staging, safety, protected entrances, odor and noise considerations, and tenant notices with you before work begins, and we clean up the site every day."),
    ('Do you provide documentation for owners, boards or insurance?', "Yes. Our inspections include photos and a written summary of conditions and recommendations. Property managers use them for budgeting, board meetings and insurance discussions."),
    ('Do you work with general contractors on new construction?', "Yes. We bid and install roofing on new commercial construction and additions, coordinating with your schedule, specifications and other trades."),
]
PAGES.append(service_page('/commercial-roofing/', 'Commercial Roofing Madison WI | Flat Roof Contractor Since 1937',
    'Commercial roofing contractor in Madison, WI since 1937. TPO, EPDM & built-up flat roofs, repairs, replacement and maintenance. Request a free quote.',
    'Commercial Roofing in Madison, WI', f"Flat and low-slope roofing for offices, retail, warehouses, apartments and institutions across Dane County, from the company that's protected Madison buildings for {Y} years.",
    crumbs, ['TPO, EPDM &amp; built-up systems', 'Free written proposals with photos', 'Occupied-building experience', 'Repairs to full tear-offs'],
    body, faqs, 'Commercial Roofing', 'Commercial roofing',
    'Single-ply TPO and EPDM membrane roofing and built-up roofing systems, repair, replacement and maintenance for commercial buildings in Madison, WI.',
    qf_default='commercial-replacement'))

# ================================================================ TPO
crumbs = [('/', 'Home'), ('/commercial-roofing/', 'Commercial Roofing'), ('/tpo-roofing/', 'TPO Roofing')]
body = split('t-intro', 'TPO roofing Madison', 'What Makes TPO a Smart Choice', '''
<p class="lead">Thermoplastic polyolefin (TPO) is a single-ply roofing membrane installed over insulation on flat and low-slope roofs. Its seams are heat-welded with hot air, fusing the sheets into one continuous, watertight surface.</p>
''' + check_list(['<strong>Heat-welded seams</strong> that are typically stronger than the membrane itself',
                  '<strong>Reflective white surface</strong> that helps reduce cooling loads in summer',
                  '<strong>Mechanically attached or fully adhered</strong> installation options for different decks',
                  '<strong>Works for new roofs and re-roofs</strong> on most commercial building types']) + svc_cta('commercial', label='Get a TPO Roofing Quote'),
    'commercial-rooftop-equipment', 'Commercial low-slope roof with rooftop units, a typical TPO roofing application')
body += section(head_block('Comparison', 'TPO vs. EPDM vs. Built-Up', 'cmp-title', 'A quick, general comparison. Your inspection and proposal will cover what fits your specific building.') + '''
<div class="table-wrap"><table class="cmp">
<thead><tr><th scope="col">Feature</th><th scope="col">TPO</th><th scope="col"><a href="/epdm-roofing/">EPDM</a></th><th scope="col"><a href="/built-up-roofing/">Built-Up (BUR)</a></th></tr></thead>
<tbody>
<tr><th scope="row">Material</th><td>Thermoplastic single-ply</td><td>Synthetic rubber single-ply</td><td>Layers of felt &amp; bitumen</td></tr>
<tr><th scope="row">Seams</th><td>Heat-welded</td><td>Adhesive or tape</td><td>Continuous built-up layers</td></tr>
<tr><th scope="row">Typical color</th><td>White (reflective)</td><td>Black (also white)</td><td>Gravel or cap sheet</td></tr>
<tr><th scope="row">Strengths</th><td>Strong seams, energy efficiency</td><td>Flexibility in cold, long track record</td><td>Redundancy, foot-traffic resistance</td></tr>
<tr><th scope="row">Weight</th><td>Light</td><td>Light</td><td>Heavy</td></tr>
</tbody></table></div>''', title_id='cmp-title')
body += steps_section()
faqs = [
    ('How long does a TPO roof last in Wisconsin?', 'A properly installed TPO roof commonly lasts 20 to 30 years, depending on membrane thickness, installation quality, drainage and maintenance. Regular inspections and prompt repairs help it reach its full service life.'),
    ('Is TPO good for cold climates like Madison?', 'Yes. TPO is installed on buildings throughout cold-climate regions. What matters most in Wisconsin is correct insulation, good drainage, properly detailed flashing and a contractor who welds seams correctly in changing temperatures.'),
    ('Can TPO be installed over my existing roof?', 'Sometimes. Code allows a limited number of roof layers, and the existing roof must be dry and sound. We check for wet insulation and deck damage before recommending a recover or a full tear-off.'),
    ('TPO vs. EPDM: which should I choose?', 'Both are proven single-ply systems. TPO offers heat-welded seams and a reflective surface; EPDM offers excellent flexibility and a long cold-climate track record. We recommend based on your building, budget and goals.'),
]
PAGES.append(service_page('/tpo-roofing/', 'TPO Roofing Madison WI | Commercial Single-Ply Roofs',
    'TPO roofing in Madison, WI from a local commercial roofer since 1937. Heat-welded, energy-efficient single-ply roofs. Get a free TPO roofing quote.',
    'TPO Roofing in Madison, WI', 'Heat-welded, reflective single-ply roofing for commercial buildings across Dane County, installed by crews who do flat roofs every day.',
    crumbs, ['Heat-welded seams', 'Reflective, energy-efficient surface', 'New roofs &amp; re-roofs', 'Free written proposal'],
    body, faqs, 'TPO Roofing', 'TPO roofing', 'Installation and replacement of TPO single-ply membrane roofing systems on commercial buildings in Madison, WI.',
    qf_default='commercial-replacement', og_image='commercial-rooftop-equipment'))

# ================================================================ EPDM
crumbs = [('/', 'Home'), ('/commercial-roofing/', 'Commercial Roofing'), ('/epdm-roofing/', 'EPDM Roofing')]
body = split('e-intro', 'EPDM roofing Madison', 'Rubber Roofing Built for Wisconsin Winters', '''
<p class="lead">EPDM (ethylene propylene diene monomer) is a synthetic rubber roofing membrane used on low-slope roofs for decades. It stays flexible in deep cold, handles freeze-thaw cycles well and is a reliable choice for many Madison buildings.</p>
''' + check_list(['<strong>Proven cold-weather performance</strong> and flexibility', '<strong>Large sheets</strong> mean fewer seams on many roofs',
                  '<strong>Fully adhered, mechanically attached or ballasted</strong> options', '<strong>Repairable</strong> with compatible patches and flashing']) + svc_cta('commercial', label='Get an EPDM Roofing Quote'),
    'epdm-flat-roof', 'Single-ply EPDM rubber membrane installed on a flat roof')
body += section(head_block('EPDM services', 'EPDM Installation, Repair &amp; Replacement', 'es-title', center=True) + feature_grid([
    ('hammer', 'New EPDM Roofs', 'Complete EPDM systems with insulation, edge metal and flashing for new construction and replacements.'),
    ('drop', 'EPDM Repairs', 'Seam failures, shrinkage at perimeters, punctures and flashing issues found and repaired properly.'),
    ('cal', 'Inspections &amp; Maintenance', 'Seam checks, drain clearing and condition reports to keep EPDM roofs performing.'),
]), cls='services on-light', title_id='es-title')
body += steps_section()
faqs = [
    ('How long does an EPDM roof last?', 'EPDM roofs commonly last 25 to 30 years or more when properly installed and maintained. Seam and flashing condition are usually what determine when repairs or replacement are needed.'),
    ('Why does my EPDM roof leak at the seams?', 'Older EPDM roofs often used adhesive seams that can weaken with age, and membranes can shrink and pull at perimeters and penetrations. Most seam problems can be repaired; widespread failure may mean the roof is near the end of its life.'),
    ('Is EPDM or TPO better for my building?', 'Both are good single-ply systems. EPDM excels in flexibility and cold-climate longevity; TPO offers heat-welded seams and a reflective surface. We recommend based on your roof, budget and energy goals.'),
    ('Can you repair my existing rubber roof instead of replacing it?', 'Often, yes. If the membrane and insulation are mostly sound, targeted repairs can add years of service. We inspect first and tell you honestly whether repair makes sense.'),
]
PAGES.append(service_page('/epdm-roofing/', 'EPDM Roofing Madison WI | Rubber Roof Installation & Repair',
    'EPDM rubber roofing in Madison, WI. Installation, repair and replacement from a local commercial roofer since 1937. Request a free EPDM roofing quote.',
    'EPDM Rubber Roofing in Madison, WI', "Installation, repair and replacement of EPDM rubber roofs, a proven flat roof system for Wisconsin's freeze-thaw winters.",
    crumbs, ['Cold-climate performance', 'Installation &amp; repair', 'Commercial &amp; multi-family', 'Free inspection'],
    body, faqs, 'EPDM Roofing', 'EPDM roofing', 'Installation, repair and replacement of EPDM rubber membrane roofing in Madison, WI.',
    qf_default='commercial-replacement', og_image='epdm-flat-roof'))

# ================================================================ BUILT-UP
crumbs = [('/', 'Home'), ('/commercial-roofing/', 'Commercial Roofing'), ('/built-up-roofing/', 'Built-Up Roofing')]
body = split('b-intro', 'Built-up roofing Madison', 'Multi-Ply Roofs With Built-In Redundancy', '''
<p class="lead">Built-up roofing (BUR) layers multiple plies of reinforcing felt with bitumen, usually finished with gravel or a cap sheet. Many of Madison's older commercial and institutional buildings have BUR roofs, and we've repaired, maintained and replaced them for decades.</p>
''' + check_list(['<strong>Multiple layers</strong> of waterproofing protection', '<strong>Durable surface</strong> that tolerates foot traffic', '<strong>Repair, restoration or replacement</strong> options', '<strong>Experience with older buildings</strong> and their details']) + svc_cta('commercial', label='Get a Built-Up Roof Quote'),
    'flat-roof-gravel-vents', 'Gravel-surfaced built-up flat roof with vent stacks')
body += section(head_block('Common problems', 'Signs Your Built-Up Roof Needs Attention', 'bp-title', center=True) + feature_grid([
    ('drop', 'Blisters &amp; Ponding', 'Blisters, splits or standing water that remains 48 hours after rain point to trapped moisture or drainage problems.'),
    ('building', 'Bare Spots &amp; Gravel Loss', 'Displaced gravel exposes bitumen to UV and weather, accelerating aging.'),
    ('hammer', 'Flashing Failure', 'Cracked or separated base flashing at walls and curbs is a frequent source of leaks.'),
]), cls='services on-light', title_id='bp-title')
body += steps_section()
faqs = [
    ('How long does a built-up roof last?', 'Built-up roofs commonly last 20 to 30 years depending on the number of plies, surfacing, drainage and maintenance.'),
    ('Should I replace my built-up roof with TPO or EPDM?', 'Many building owners replace aging BUR with a single-ply system, which is lighter and often faster to install. Others prefer to keep BUR. We explain the trade-offs for your building in your proposal.'),
    ('Can a built-up roof be repaired?', 'Yes. Blisters, splits and flashing failures can usually be repaired. If moisture has spread through the insulation, replacement is usually the better long-term value.'),
]
PAGES.append(service_page('/built-up-roofing/', 'Built-Up Roofing Madison WI | BUR Repair & Replacement',
    'Built-up (BUR) and gravel roof repair, maintenance and replacement in Madison, WI from a local roofer since 1937. Get a free commercial roofing quote.',
    'Built-Up Roofing in Madison, WI', 'Repair, maintenance and replacement for built-up and gravel roofs on Madison-area commercial and institutional buildings.',
    crumbs, ['BUR &amp; gravel roofs', 'Repairs &amp; restoration', 'Replacement options', 'Free inspection'],
    body, faqs, 'Built-Up Roofing', 'Built-up roofing', 'Repair, maintenance and replacement of built-up (BUR) and gravel roofing systems in Madison, WI.',
    qf_default='commercial-repair', og_image='flat-roof-gravel-vents'))

# ================================================================ ROOF REPAIR
crumbs = [('/', 'Home'), ('/roof-repair/', 'Roof Repair')]
body = split('r-intro', 'Flat roof repair Madison', 'We Find the Source, Not Just the Drip', '''
<p class="lead">Water travels. On a flat roof, the leak above a ceiling stain might start 30 feet away at a failed seam, a cracked flashing or a clogged drain. Our crews trace leaks to the source, make a proper repair and tell you what else they saw while they were up there.</p>
''' + check_list(['<strong>Commercial flat roofs:</strong> TPO, EPDM, built-up and modified bitumen', '<strong>Homes:</strong> shingles, flashing, valleys, vents and chimneys',
                  '<strong>Storm and hail damage</strong> documented with photos', '<strong>Temporary protection</strong> when a permanent fix has to wait for weather']) + svc_cta('commercial', 'repair', 'Request a Roof Repair'),
    'roof-damage-inspection', 'Roofer inspecting a roof for storm damage before making repairs')
body += leak_band()
body += section(head_block('Common repairs', 'Roof Problems We Repair Every Week', 'cr-title', center=True) + feature_grid([
    ('drop', 'Seam &amp; Membrane Failures', 'Open seams, splits, punctures and shrinkage on single-ply and built-up roofs.'),
    ('hammer', 'Flashing &amp; Penetrations', 'Walls, curbs, rooftop units, pipes, skylights and chimneys: the most common leak points.'),
    ('building', 'Drains &amp; Ponding', 'Clogged drains and scuppers, sagging areas and ponding water that stresses the roof.'),
    ('shield', 'Storm &amp; Hail Damage', 'Wind-lifted edges, torn membrane and damaged shingles, documented for insurance.'),
    ('home', 'Ice Dam Damage', 'Eave leaks from ice dams, plus ventilation and insulation recommendations to prevent repeats.'),
    ('report', 'Repair Reports', 'Photos of the problem and the repair, with notes on anything else that needs watching.'),
]), cls='services on-light', title_id='cr-title')
body += steps_section(steps=[
    ('phone', 'You Call', 'Tell us where the leak shows up and what kind of roof you have.'),
    ('clip', 'We Investigate', 'We trace the leak to its source and photograph the problem.'),
    ('hammer', 'We Repair', 'A proper repair with compatible materials, not just a smear of sealant.'),
    ('report', 'You Get the Facts', 'Photos and a summary, plus honest advice if bigger issues are coming.'),
], title='How Our Leak Repair Works', lead='Clear communication from the first call to the final photo.')
faqs = [
    ('How quickly can you respond to a roof leak in Madison?', 'Call us at (608) 271-7171 during business hours (Mon–Fri, 7 AM – 5 PM) and we will schedule a crew as quickly as possible based on severity and weather. Active leaks on occupied buildings get priority.'),
    ('Can flat roofs be repaired in winter?', 'Many repairs can be made in cold weather with the right materials and techniques. When conditions prevent a permanent repair, we can make a temporary repair to stop water until weather allows.'),
    ('Is it worth repairing an old roof?', 'If the leak is isolated and the rest of the roof is in good condition, a repair is usually the most economical choice. If we find widespread wet insulation or repeated failures, we will tell you and explain replacement options.'),
    ('Do you help with insurance and storm damage claims?', 'Yes. We inspect, document storm and hail damage with photos and a written report, and can meet your adjuster on site. Your insurer decides the claim, but good documentation helps.'),
    ('Why does my roof leak only during certain storms?', 'Wind-driven rain, ice dams and heavy downpours can expose weaknesses in flashing, seams or drainage that stay dry in normal rain. We look for those conditional leak paths during our inspection.'),
]
PAGES.append(service_page('/roof-repair/', 'Roof Repair Madison WI | Flat Roof & Leak Repair Since 1937',
    'Flat roof repair and leak response in Madison, WI. Commercial & residential roof repairs, storm damage and ice dams. Call (608) 271-7171 or request a quote.',
    'Roof Repair &amp; Leak Response in Madison, WI', 'Flat roof repair for commercial buildings and roof repair for homes across Dane County. We find the real source of the leak and fix it properly.',
    crumbs, ['Commercial &amp; residential repairs', 'Leak tracing to the source', 'Storm &amp; hail documentation', 'Photo repair reports'],
    body, faqs, 'Roof Repair', 'Roof repair', 'Flat roof repair, leak response and storm damage repair for commercial and residential roofs in Madison, WI.',
    qf_default='commercial-repair', og_image='roof-damage-inspection', qf_title='Request a Repair'))

# ================================================================ ROOF REPLACEMENT
crumbs = [('/', 'Home'), ('/roof-replacement/', 'Roof Replacement')]
body = split('rr-intro', 'Roof replacement Madison', 'Tear-Offs and Re-Roofing Done Right', '''
<p class="lead">A roof replacement is a big investment, and how it's installed matters as much as what's installed. We remove the old roof, repair deck damage, bring insulation up to code and install a new system with flashing and edge details built for Wisconsin weather.</p>
''' + check_list(['<strong>Full tear-off</strong> to the deck, or a <strong>recover</strong> where code and conditions allow', '<strong>Deck repair</strong> and insulation upgrades',
                  '<strong>Commercial:</strong> TPO, EPDM and built-up systems', '<strong>Residential:</strong> asphalt shingle roofs with ice &amp; water protection']) + svc_cta('commercial', 'replacement', 'Get a Replacement Quote'),
    'shingle-roof-replacement', 'Roofer nailing new asphalt shingles during a roof replacement')
body += section(head_block('Is it time?', 'Signs You Need a New Roof', 'sn-title', center=True) + feature_grid([
    ('drop', 'Repeated Leaks', 'Patching the same areas over and over usually means the roof system is failing.'),
    ('building', 'Wet Insulation', 'Spongy areas or moisture under the membrane reduce insulation value and damage the deck.'),
    ('clip', 'Age', 'Many commercial flat roofs reach the end of service life at 20 to 30 years; many shingle roofs sooner.'),
    ('shield', 'Widespread Damage', 'Storm damage, curling or missing shingles, and membrane shrinkage across large areas.'),
    ('chart', 'Rising Repair Costs', 'When annual repairs approach the cost of replacement financing, replacement wins.'),
    ('report', 'Before a Sale or Refinance', 'Inspections often flag roofs. We provide clear documentation and proposals.'),
], cols=3), cls='services on-light', title_id='sn-title')
body += steps_section()
faqs = [
    ('How long does a roof replacement take?', 'Most homes are completed in one to a few days. Commercial replacements depend on roof size, system, access and weather; your proposal includes an estimated schedule.'),
    ('Do I need a full tear-off or can you roof over the existing roof?', 'Code limits the number of roof layers, and a recover is only appropriate when the existing roof and insulation are dry and sound. We check before recommending either option.'),
    ('What does a roof replacement cost in Madison?', 'Cost depends on size, system, tear-off layers, deck repairs, insulation requirements and access. We provide a free, itemized written proposal after inspecting your roof.'),
    ('Can you replace a roof in winter?', 'Some systems and conditions allow winter installation; others are better scheduled for warmer weather. We will tell you what is realistic for your project and protect the building in the meantime.'),
]
PAGES.append(service_page('/roof-replacement/', 'Roof Replacement Madison WI | Tear-Offs & Re-Roofing',
    'Roof replacement in Madison, WI for commercial and residential buildings. Tear-offs, re-roofing, deck repair and insulation upgrades. Get a free quote.',
    'Roof Replacement in Madison, WI', f'Complete tear-offs and re-roofing for commercial buildings and homes across Dane County, backed by {Y} years of Madison roofing experience.',
    crumbs, ['Tear-offs &amp; re-roofs', 'Commercial &amp; residential', 'Deck &amp; insulation upgrades', 'Itemized written proposals'],
    body, faqs, 'Roof Replacement', 'Roof replacement', 'Roof replacement, tear-offs and re-roofing for commercial and residential buildings in Madison, WI.',
    qf_default='commercial-replacement', og_image='shingle-roof-replacement'))

# ================================================================ ROOF MAINTENANCE
crumbs = [('/', 'Home'), ('/roof-maintenance/', 'Roof Maintenance')]
body = split('m-intro', 'Roof maintenance Madison', 'Plan Repairs. Not Emergencies.', '''
<p class="lead">Most flat roof failures start small: a clogged drain, a lifted seam, cracked flashing. A preventive maintenance program catches them early, protects your manufacturer warranty and gives you real numbers for capital planning.</p>
''' + check_list(['<strong>Spring and fall inspections</strong>, plus checks after major storms', '<strong>Drain, scupper and gutter clearing</strong>',
                  '<strong>Minor repairs</strong> to seams, flashing and penetrations', '<strong>Photo condition reports</strong> with prioritized, budget-ready recommendations']) + svc_cta('commercial', 'maintenance', 'Schedule a Roof Inspection'),
    'commercial-flat-roof', 'Commercial flat roof inspected as part of a preventive maintenance program')
body += section(head_block('What you get', "What's Included in a Maintenance Program", 'mi-title',
                           'Programs are tailored to your roofs and buildings.<!-- TODO(client): confirm standard inclusions and visit frequency. -->', center=True) + feature_grid([
    ('cal', 'Scheduled Inspections', 'Walk-throughs on a set schedule, so problems never wait for the next leak.'),
    ('report', 'Condition Reports', 'Photos, roof plan notes and prioritized recommendations for owners, boards and asset managers.'),
    ('chart', 'Capital Planning', 'Remaining-life estimates and budget ranges so replacements never come as a surprise.'),
    ('drop', 'Drain Clearing', 'Debris removal from drains, scuppers and gutters to prevent ponding and overflow.'),
    ('hammer', 'Minor Repairs', 'Small seam, flashing and sealant repairs handled during the visit or scheduled promptly.'),
    ('shield', 'Warranty Support', "Documentation of routine maintenance that many manufacturers' warranties expect."),
]), cls='services on-light', title_id='mi-title')
body += steps_section(steps=[
    ('clip', 'Baseline Inspection', 'We inspect each roof and document its current condition.'),
    ('report', 'Roof Report', 'You receive photos, findings and a prioritized plan.'),
    ('cal', 'Scheduled Visits', 'We return on schedule to inspect, clear drains and make minor repairs.'),
    ('chart', 'Plan Ahead', 'Updated reports keep your capital budget accurate year after year.'),
], title='How Our Maintenance Program Works', lead='Built for property managers, facility teams and HOAs.')
faqs = [
    ('What is included in a commercial roof maintenance plan?', 'Our preventive maintenance programs include scheduled inspections (typically spring and fall), debris and drain clearing, minor repairs to seams and flashing, and a written condition report with photos and budgeting recommendations.'),
    ('How often should a commercial roof be inspected?', 'Industry practice is at least twice a year, typically spring and fall, plus after major storms. Roofs with heavy foot traffic, rooftop equipment or a history of problems may benefit from more frequent checks.'),
    ('Does maintenance affect my roof warranty?', 'Many manufacturer warranties require the owner to maintain the roof and keep drains clear. Documented maintenance helps show the roof has been cared for if a warranty question comes up.'),
    ('Can you maintain roofs you did not install?', 'Yes. We inspect and maintain TPO, EPDM, built-up and other roof systems regardless of who installed them.'),
    ('Do you offer programs for multiple buildings?', 'Yes. Property managers and HOAs with multiple buildings can have all roofs on one schedule with consistent reporting.'),
]
PAGES.append(service_page('/roof-maintenance/', 'Roof Maintenance Madison WI | Commercial Inspection Programs',
    'Commercial roof maintenance in Madison, WI: scheduled inspections, drain clearing, minor repairs and photo reports that extend roof life. Schedule today.',
    'Commercial Roof Maintenance in Madison, WI', 'Preventive maintenance programs with scheduled inspections and clear reports that help Dane County property managers extend roof life and budget with confidence.',
    crumbs, ['Spring &amp; fall inspections', 'Photo condition reports', 'Drain clearing &amp; minor repairs', 'Capital planning support'],
    body, faqs, 'Roof Maintenance', 'Roof maintenance', 'Scheduled roof inspections, condition reports and preventive maintenance for commercial roofs in Madison, WI.',
    qf_default='commercial-maintenance', og_image='commercial-flat-roof', qf_title='Schedule an Inspection'))

# ================================================================ NEW CONSTRUCTION
crumbs = [('/', 'Home'), ('/new-construction-roofing/', 'New Construction Roofing')]
body = split('n-intro', 'New construction roofing', 'A Roofing Partner General Contractors Can Count On', f'''
<p class="lead">On a new building, the roof has to go on right and on time so interior trades can keep moving. For {Y} years, Dane County contractors have relied on us for accurate bids, coordinated schedules and code-compliant roofing installations.</p>
''' + check_list(['<strong>Bid-ready pricing</strong> from plans and specifications', '<strong>Schedule coordination</strong> with your superintendent and other trades',
                  '<strong>Commercial systems:</strong> TPO, EPDM and built-up', '<strong>Residential and multi-family</strong> new construction']) + svc_cta('commercial', 'new-construction', 'Send Us Your Plans'),
    'new-construction-crew', 'Construction crew on a new commercial building site')
body += section(head_block('Why contractors call us', 'What We Bring to Your Project', 'nc-title', center=True) + feature_grid([
    ('clip', 'Accurate Bids', 'Clear scopes and pricing based on your plans and specs, with questions raised early.'),
    ('cal', 'Reliable Scheduling', 'Crews that show up when the deck is ready and keep the building dried in.'),
    ('shield', 'Code &amp; Spec Compliance', 'Installations that meet project specifications, energy code and manufacturer requirements.'),
]), cls='services on-light', title_id='nc-title')
body += steps_section(steps=[
    ('report', 'Plans &amp; Bid', 'Send plans and specs; we return a clear scope and price.'),
    ('cal', 'Schedule', 'We coordinate start dates with your superintendent.'),
    ('hammer', 'Install', 'Professional installation with daily communication.'),
    ('shield', 'Closeout', 'Warranty paperwork and closeout documents delivered on time.'),
], title='How We Work With Contractors', lead='Straightforward from bid to closeout.')
faqs = [
    ('Do you bid on commercial new construction projects?', 'Yes. Send plans and specifications by calling (608) 271-7171 or through our quote form, and we will prepare a bid.<!-- TODO(client): add a plans email address. -->'),
    ('What roofing systems do you install on new buildings?', 'We install TPO, EPDM and built-up systems on commercial projects, and shingle roofing on residential and multi-family projects.'),
    ('Can you work with our project schedule?', 'Yes. We coordinate with your superintendent so the roof goes on when the deck is ready, keeping the building dried in for interior trades.'),
]
PAGES.append(service_page('/new-construction-roofing/', 'New Construction Roofing Madison WI | GC Roofing Partner',
    'New construction roofing in Madison & Dane County. Accurate bids, coordinated schedules and code-compliant TPO, EPDM & BUR installs. Send us your plans.',
    'New Construction Roofing in Madison, WI', 'Commercial, multi-family and residential new construction roofing for general contractors and builders across Dane County.',
    crumbs, ['Bids from plans &amp; specs', 'Schedule coordination', 'TPO, EPDM &amp; BUR', 'Closeout documentation'],
    body, faqs, 'New Construction Roofing', 'New construction roofing', 'Roofing installation for new commercial, multi-family and residential construction in Dane County, WI.',
    qf_default='new-construction', og_image='new-construction-crew', qf_title='Request a Bid'))

# ================================================================ RESIDENTIAL
crumbs = [('/', 'Home'), ('/residential-roofing/', 'Residential Roofing')]
body = split('h-intro', 'Residential roofing Madison', 'Your Home, Roofed by Madison\'s Original Roofer', f'''
<p class="lead">For {Y} years, Madison families have trusted Southern Wisconsin Roofing with the roof over their heads. We give you an honest inspection, a clear written proposal and a crew that treats your home and yard with respect.</p>
''' + check_list(['<strong>Roof replacement</strong> with quality underlayment and ice &amp; water shield', '<strong>Roof repair</strong> for leaks, flashing, vents and storm damage',
                  '<strong>Ice dam prevention:</strong> ventilation and insulation recommendations', '<strong>Insurance claim help</strong> with photo documentation']) + svc_cta('residential', label='Get a Home Roof Quote'),
    'residential-roofer-on-roof', 'Roofer working on a shingle roof of a brick home', style='object-position:50% 12%')
body += section(head_block('Built for Wisconsin', 'A Roof System Made for Madison Winters', 'w-title', center=True) + feature_grid([
    ('shield', 'Ice &amp; Water Shield', 'Self-sealing membrane at eaves, valleys and penetrations where ice dams and wind-driven rain cause leaks.'),
    ('home', 'Proper Ventilation', 'Balanced intake and exhaust ventilation keeps attics cold in winter, reducing ice dams and moisture.'),
    ('hammer', 'Quality Flashing', 'New flashing at chimneys, walls and skylights, the details that keep water out.'),
]), cls='services on-light', title_id='w-title')
body += split('h-clean', 'Respect for your home', 'Clean Sites and a Crew Lead You Can Talk To', check_list([
    'Driveways, landscaping and siding protected before work starts', 'Daily cleanup and magnetic nail sweeps', 'A crew lead on site to answer your questions',
    'Photos of any decking or hidden issues before we fix them']) + svc_cta('residential', label='Schedule a Free Inspection'),
    'roofer-shingle-roof', 'Roofer installing shingles on a residential roof', reverse=True, cls='on-light')
body += steps_section()
faqs = [
    ('How do I know if I need a new roof or just a repair?', "Curling, cracked or missing shingles across large areas, granules in gutters, repeated leaks and a roof near the end of its expected life point to replacement. Isolated damage can usually be repaired. We'll tell you honestly which you need."),
    ('How do you prevent ice dams?', 'Ice dams form when heat escaping into the attic melts snow that refreezes at the eaves. Lasting prevention combines attic air sealing and insulation, balanced ventilation and ice &amp; water shield at the eaves.'),
    ('Will you help with my insurance claim after a storm?', 'Yes. We inspect, photograph and document storm and hail damage and can meet your adjuster. Your insurer decides the claim, but clear documentation helps.'),
    ('How long does a home roof replacement take?', 'Most homes take one to a few days, depending on size, complexity, tear-off layers and weather.'),
    # TODO(client): add a financing FAQ if financing is offered.
]
PAGES.append(service_page('/residential-roofing/', 'Residential Roofing Madison WI | Roof Replacement & Repair',
    'Residential roofing in Madison, WI since 1937. Roof replacement, repair, ice dam prevention and storm damage help. Request your free home roof quote.',
    'Residential Roofing in Madison, WI', 'Roof replacement and repair for Madison-area homes, from a family-rooted company that has been protecting Dane County roofs since 1937.',
    crumbs, ['Honest inspections', 'Built for ice &amp; snow', 'Storm &amp; insurance help', 'Clean job sites'],
    body, faqs, 'Residential Roofing', 'Residential roofing', 'Roof replacement and repair for homes in Madison and Dane County, WI.',
    qf_default='residential-replacement', quote_text=QUOTE_RESIDENTIAL, og_image='residential-roofer-on-roof'))


# ================================================================ CITY PAGES
def city_page(c):
    name = c['name']
    slug = f"/roofing-{c['slug']}-wi/"
    is_county = c['slug'] == 'dane-county'
    loc = name if is_county else f'{name}, WI'
    crumbs = [('/', 'Home'), ('/roofing-dane-county-wi/', 'Service Area')] + ([] if is_county else [(slug, name)])
    if is_county:
        crumbs = [('/', 'Home'), (slug, 'Dane County Service Area')]
    rel = ''.join(f'''<a class="rel-card" href="{s['url']}"><span class="feat-ico">{icon(s['icon'])}</span><span><strong>{s['name']}</strong><small>{s['short']}</small></span>{icon('arrow', 'rel-arrow')}</a>''' for s in SERVICES)
    body = trust_bar()
    body += split('city-intro', f'Roofing contractor · {name}', f'Your Local Roofing Contractor in {loc}',
                  f'<p class="lead">{c["intro"]}</p><h3 class="mini-h">Buildings we roof in {name}</h3>' + check_list(c['types']) +
                  '<!-- TODO(client): add 2-3 real projects in this community (building type, roof system, photo). -->' + svc_cta('commercial'),
                  c['img'], f'Roofing project representative of work in {loc}', stamp=('Since 1937', f'Serving {name} from our Madison shop'))
    body += section(head_block('Services', f'Roofing Services in {loc}', 'cs-title',
                               f'Commercial roofing, flat roof repair, roof replacement and maintenance for {name} property owners and homeowners.') +
                    f'<div class="rel-grid">{rel}</div>', cls='services on-light', title_id='cs-title')
    body += leak_band() + steps_section()
    faqs = [
        (f'Do you provide roofing services in {name}?', f'Yes. Southern Wisconsin Roofing serves {loc} and all of Dane County from our shop at 3202 Kingsley Way in Madison. We handle commercial flat roofing, roof repair, replacement, maintenance and residential roofing.'),
        (f'Do you offer free roofing estimates in {name}?', f'Yes. We provide free inspections and itemized written estimates for commercial and residential roofs in {loc}. Call {PHONE} or request a quote online.'),
        ('Do you pull the required permits?', 'We handle the permits your municipality requires for your roofing project and schedule any required inspections.'),
        (f'Can you handle commercial flat roofs in {name}?', 'Yes. Commercial flat and low-slope roofing is a core part of our work: TPO, EPDM and built-up systems, repairs, replacements and preventive maintenance programs.'),
    ]
    body += faq_section(faqs, slug=slug, title=f'Roofing in {name}: FAQ', lead=f'Common questions from {name} property owners.')
    body += city_links('Other Communities We Serve', exclude=c['slug'])
    title = (f'Roofing Contractor {name} WI | Commercial & Residential' if not is_county
             else 'Dane County Roofing Contractor | Commercial & Residential')
    desc = (f'Roofing contractor serving {name}, WI since 1937. Commercial flat roofing, roof repair, replacement & maintenance. Free estimates. Call {PHONE}.'
            if not is_county else f'Commercial and residential roofing across Dane County, WI since 1937. Flat roofs, repairs, replacement & maintenance. Free estimates. Call {PHONE}.')
    return {
        'slug': slug, 'title': title, 'description': desc,
        'h1': f'{"Dane County" if is_county else name} Roofing Contractor' + ('' if is_county else ', WI'),
        'sub': f'Commercial and residential roofing for {loc}: flat roof repair, TPO and EPDM systems, roof replacement and maintenance from Madison\'s original roofing company.',
        'eyebrow': f'Serving {name} since 1937' if is_county else f'Serving {name}',
        'crumbs': crumbs, 'hero_points': ['Free estimates', 'Commercial &amp; residential', 'Licensed, bonded &amp; insured', f'Local crews from Madison'],
        'body': body, 'og_image': c['img'],
        'schema': [business_node(), service_node(f'Roofing services in {loc}', slug,
                   f'Commercial and residential roofing, flat roof repair, roof replacement and maintenance in {loc}.', 'Roofing contractor',
                   area='Dane County, WI' if is_county else f'{name}, WI'), faq_node(faqs, slug), breadcrumb_node(crumbs)],
    }


for c in CITIES:
    PAGES.append(city_page(c))

# ================================================================ ABOUT
crumbs = [('/', 'Home'), ('/about/', 'About')]
timeline = f'''<section class="section dark heritage" aria-labelledby="heritage-title">
  <span class="heritage-big" aria-hidden="true">1937</span>
  <div class="wrap" style="position:relative">
    {head_block('Our heritage', f'{Y} Years on Madison\'s Rooftops', 'heritage-title', 'Generations of property owners have trusted the same name, and the same standard of work.<!-- TODO(client): replace placeholder milestones with verified company history. -->')}
    <ol class="timeline">
      <li><span class="tl-year">1937</span><h3>Founded in Madison</h3><p>Southern Wisconsin Roofing Co. opens its doors, Madison's original roofing company. <span class="todo">Client: add founder detail</span></p></li>
      <li><span class="tl-year">19XX</span><h3>Milestone</h3><p>Placeholder: e.g. second generation joins the business. <span class="todo">Client to fill</span></p></li>
      <li><span class="tl-year">19XX</span><h3>Milestone</h3><p>Placeholder: e.g. expansion into commercial flat roofing. <span class="todo">Client to fill</span></p></li>
      <li><span class="tl-year">20XX</span><h3>Milestone</h3><p>Placeholder: e.g. move to 3202 Kingsley Way. <span class="todo">Client to fill</span></p></li>
      <li><span class="tl-year">Today</span><h3>{Y} Years Strong</h3><p>Still Madison-based and still protecting Dane County buildings every day.</p></li>
    </ol>
  </div>
</section>
'''
body = trust_bar()
body += split('a-story', 'Our story', "Madison's Original Roofing Company", f'''
<p class="lead">Southern Wisconsin Roofing Co., Inc. was founded in Madison in 1937. {Y} years later, we're still here, working on the same streets, for many of the same families and businesses, and for the next generation of Dane County building owners.</p>
<p>A lot has changed in roofing since 1937: new membranes, new codes, new tools. What hasn't changed is how we do business. We tell you the truth about your roof, put it in writing, do the work right and stand behind it.</p>
<p><span class="todo">Client</span> Add the family story: founder, generations, what makes the company different.</p>''',
    'careers-crew', 'Two roofing and construction workers in hard hats reviewing a job site')
body += section('<div class="stats">' + ''.join(f'<div class="stat"><strong>{a}</strong><span>{b}</span></div>' for a, b in [
    ('1937', 'Year founded'), (str(Y), 'Years in Madison'), ('12', 'Dane County communities served'), ('2', 'Specialties: commercial &amp; residential')]) + '</div>',
    cls='stats-band dark', label='Company facts')
body += timeline
body += section(head_block('How we work', 'What You Can Expect From Us', 'v-title', center=True) + feature_grid([
    ('clip', 'Honest Assessments', 'Repair when it\'s enough, replace only when it\'s not, with photos to show you why.'),
    ('report', 'Everything in Writing', 'Itemized proposals and clear scopes, so there are no surprises on the invoice.'),
    ('shield', 'Safety First', 'Safe job sites for our crews, your tenants and your family.<!-- TODO(client): note safety program/training. -->'),
    ('home', 'Respect for Your Property', 'Protected landscaping and entrances, daily cleanup and a crew lead you can talk to.'),
    ('phone', 'We Pick Up the Phone', 'A real Madison office that answers during business hours, Monday through Friday.'),
    ('building', 'Local for Generations', f'{Y} years in one community means our reputation is on every roof.'),
]), cls='services on-light', title_id='v-title')
body += section(head_block('Leadership', 'Meet the Team', 'team-title', 'The people behind the work.<!-- TODO(client): add owner/leadership names, roles and photos. Real faces build trust and conversions. --> <span class="todo">Client to fill</span>') +
                '<div class="team-grid">' + ''.join('<div class="team-slot"><div class="team-ph" aria-hidden="true"></div><strong>Name</strong><span>Title</span></div>' for _ in range(3)) + '</div>',
                title_id='team-title')
PAGES.append({
    'slug': '/about/', 'title': 'About Southern Wisconsin Roofing | Madison Roofer Since 1937',
    'description': f"Founded in Madison in 1937, Southern Wisconsin Roofing has protected Dane County buildings and homes for {Y} years. Learn our story and request a free quote.",
    'h1': 'About Southern Wisconsin Roofing', 'eyebrow': 'Est. 1937 · Madison, WI',
    'sub': f'{Y} years of commercial and residential roofing in Madison and Dane County, and the same commitment to honest, quality work.',
    'crumbs': crumbs, 'hero_points': ['Founded 1937', 'Commercial &amp; residential', 'Licensed, bonded &amp; insured', 'Madison-based'],
    'body': body, 'og_image': 'careers-crew',
    'schema': [business_node(full=True), {'@type': 'AboutPage', 'url': url('/about/'), 'about': {'@id': url('/#business')}}, breadcrumb_node(crumbs)],
})

# ================================================================ CAREERS
crumbs = [('/', 'Home'), ('/careers/', 'Careers')]
jobs = [
    ('Commercial Roofer', 'Full-time · Madison, WI', 'Install and repair TPO, EPDM and built-up roofing systems on commercial buildings. Experience preferred; we will train the right person.'),
    ('Roofing Foreman / Crew Lead', 'Full-time · Madison, WI', 'Lead a crew on commercial and residential projects: safety, quality, scheduling and customer communication.'),
    ('Roofing Apprentice / Laborer', 'Full-time · Madison, WI', 'Start a career in the trade. Learn on real projects from crews with decades of experience.'),
]
job_cards = ''.join(f'''<article class="job"><div><h3>{t}</h3><p class="job-meta">{m}</p><p>{d}</p></div><a class="btn btn-primary" href="#apply" data-position="{esc(t)}">Apply Now</a></article>''' for t, m, d in jobs)
apply_form = f'''<section class="section quote" aria-labelledby="apply-title" id="apply">
  <div class="wrap quote-grid">
    <div>
      <p class="eyebrow">Apply</p>
      <h2 id="apply-title">Apply to Join Our Crew</h2>
      <p class="lead">Fill out this short application and we'll be in touch. Prefer to talk? Call <a href="tel:{TEL}" style="color:#fff">{PHONE}</a> Mon–Fri, 7 AM – 5 PM.</p>
    </div>
    <div class="form-card on-light">
      <form class="js-lead-form" id="apply-form" method="post" enctype="multipart/form-data" novalidate data-form-name="job-application">
        <div class="form-body">
          <div class="hp" aria-hidden="true"><label for="ap-website">Leave this field empty</label><input type="text" id="ap-website" name="website" tabindex="-1" autocomplete="off"></div>
          <div class="row-2">
            <div class="field"><label for="ap-name">Full name <span class="req" aria-hidden="true">*</span></label><input type="text" id="ap-name" name="name" autocomplete="name" required aria-describedby="ap-name-err"><p class="field-error" id="ap-name-err">Please enter your name.</p></div>
            <div class="field"><label for="ap-phone">Phone <span class="req" aria-hidden="true">*</span></label><input type="tel" id="ap-phone" name="phone" autocomplete="tel" inputmode="tel" required pattern="[\\d\\s()+.\\-]{{10,}}" aria-describedby="ap-phone-err"><p class="field-error" id="ap-phone-err">Please enter a valid phone number.</p></div>
          </div>
          <div class="field"><label for="ap-email">Email <span class="req" aria-hidden="true">*</span></label><input type="email" id="ap-email" name="email" autocomplete="email" required aria-describedby="ap-email-err"><p class="field-error" id="ap-email-err">Please enter a valid email address.</p></div>
          <div class="row-2">
            <div class="field"><label for="ap-position">Position <span class="req" aria-hidden="true">*</span></label><select id="ap-position" name="position" required aria-describedby="ap-position-err"><option value="">Select a position…</option>{''.join(f'<option>{t}</option>' for t, _, _ in jobs)}<option>Other / general application</option></select><p class="field-error" id="ap-position-err">Please choose a position.</p></div>
            <div class="field"><label for="ap-exp">Roofing experience</label><select id="ap-exp" name="experience"><option>None, ready to learn</option><option>Less than 2 years</option><option>2–5 years</option><option>5+ years</option></select></div>
          </div>
          <div class="field"><label for="ap-resume">Resume <span style="font-weight:500">(optional, PDF or Word)</span></label><input type="file" id="ap-resume" name="resume" accept=".pdf,.doc,.docx"></div>
          <div class="field"><label for="ap-notes">Tell us about yourself <span style="font-weight:500">(optional)</span></label><textarea id="ap-notes" name="notes" rows="3"></textarea></div>
          <button class="btn btn-primary btn-block" type="submit">Submit Application {icon('arrow')}</button>
          <p class="form-fine">See our <a href="/privacy-policy/">privacy policy</a>. {BUSINESS['name']} is an equal opportunity employer. <!-- TODO(client): confirm EEO statement --></p>
        </div>
        <div class="form-success" role="status" tabindex="-1">{icon('check')}<h3>Application Received</h3><p>Thanks for your interest in joining our crew. We'll review your application and reach out soon.</p></div>
      </form>
    </div>
  </div>
</section>
'''
body = split('cr-intro', 'Careers', f'Join a Crew With {Y} Years of History', f'''
<p class="lead">We're always looking for roofers, foremen and apprentices who take pride in their work. At Southern Wisconsin Roofing, you'll learn from experienced crews and build a career with Madison's original roofing company.</p>
''' + check_list(['Steady commercial and residential work', 'Training and room to grow into leadership', 'A Madison company that has been here since 1937',
                  '<span class="todo">Client</span> List pay range, benefits, schedule and tools/vehicle policies']),
    'careers-crew', 'Construction workers in hard hats and safety vests on a job site')
body += section(head_block('Open positions', 'Current Openings', 'jobs-title', 'Don\'t see your role? Apply anyway. We\'re always glad to meet good people.<!-- TODO(client): confirm current openings, pay ranges and requirements. -->') + f'<div class="jobs">{job_cards}</div>',
                cls='services on-light', title_id='jobs-title')
body += apply_form
PAGES.append({
    'slug': '/careers/', 'title': 'Roofing Jobs Madison WI | Careers at Southern Wisconsin Roofing',
    'description': f'Roofing jobs in Madison, WI. Join Southern Wisconsin Roofing, a Madison company since 1937. Roofers, foremen and apprentices: apply today.',
    'h1': 'Roofing Careers in Madison, WI', 'eyebrow': 'Now hiring',
    'sub': f"Build a career in the trades with a Madison company that's been roofing Dane County for {Y} years.",
    'crumbs': crumbs, 'hero_points': ['Steady year-round work', 'Training provided', 'Room to grow', 'Madison-based'],
    'hero_cta': 'Apply Now', 'quick_form': False, 'quote': False, 'body': body, 'og_image': 'careers-crew',
    'hero_aside': f'''<div class="form-card on-light aside-card"><h2>Ready to Apply?</h2><p class="form-note">It takes about two minutes. No resume required to get started.</p><a class="btn btn-primary btn-block" href="#apply">Start Your Application {icon('arrow')}</a><p class="form-fine">Questions? Call <a href="tel:{TEL}">{PHONE}</a></p></div>''',
    'schema': [business_node(), breadcrumb_node(crumbs)],
})

# ================================================================ CONTACT
crumbs = [('/', 'Home'), ('/contact/', 'Contact')]
maps_dir = 'https://www.google.com/maps/dir/?api=1&amp;destination=3202+Kingsley+Way,+Madison,+WI+53713'
body = section(f'''<div class="contact-grid">
  <div class="contact-card">
    <h2 id="ct-title">Contact Southern Wisconsin Roofing</h2>
    <ul class="quote-contact on-light-list">
      <li>{icon('phone')}<div><a href="tel:{TEL}">{PHONE}</a><br><span>Call for repairs, quotes and questions</span></div></li>
      <li>{icon('clock')}<div><strong>{BUSINESS['hours']}</strong><br><span>Sat–Sun: Closed</span></div></li>
      <li>{icon('pin')}<div><strong>{BUSINESS['street']}</strong><br><span>{BUSINESS['city']}, {BUSINESS['region']} {BUSINESS['zip']}</span><br><a href="{maps_dir}" target="_blank" rel="noopener">Get directions →</a></div></li>
    </ul>
    <!-- TODO(client): add a public email address if desired -->
    <div class="btn-row" style="margin-top:24px"><a class="btn btn-primary" href="#quote">Request a Free Quote</a><a class="btn btn-outline" href="tel:{TEL}">{icon('phone')}Call Now</a></div>
  </div>
  <div>
    <!-- TODO(client): replace with Google Maps <iframe loading="lazy" title="Map to Southern Wisconsin Roofing"> -->
    <div class="map-ph map-ph-light"><svg aria-hidden="true"><use href="#i-pin"/></svg><span>Map embed placeholder</span><a href="{maps_dir}" target="_blank" rel="noopener">Open in Google Maps →</a></div>
  </div>
</div>''', title_id='ct-title')
body += section(head_block('What happens next', 'After You Reach Out', 'nx-title', center=True) + feature_grid([
    ('phone', '1. We Call You Back', 'An estimator contacts you, usually within one business day, to learn about your roof.'),
    ('clip', '2. Free Inspection', 'We inspect the roof, photograph conditions and answer your questions.'),
    ('report', '3. Written Proposal', 'You get an itemized proposal with clear options. No pressure.'),
]), cls='services on-light', title_id='nx-title')
PAGES.append({
    'slug': '/contact/', 'title': 'Contact Southern Wisconsin Roofing | Madison WI (608) 271-7171',
    'description': 'Contact Southern Wisconsin Roofing at 3202 Kingsley Way, Madison, WI. Call (608) 271-7171, Mon–Fri 7–5, or request a free roofing quote online.',
    'h1': 'Contact Us', 'eyebrow': 'Madison, WI · Since 1937',
    'sub': 'Call, visit or request a free quote online. Our Madison office is open Monday through Friday, 7:00 AM to 5:00 PM.',
    'crumbs': crumbs, 'hero_points': ['(608) 271-7171', '3202 Kingsley Way, Madison', 'Mon–Fri 7 AM – 5 PM', 'Free estimates'],
    'body': body, 'qf_title': 'Quick Callback',
    'schema': [business_node(full=True), {'@type': 'ContactPage', 'url': url('/contact/'), 'about': {'@id': url('/#business')}}, breadcrumb_node(crumbs)],
})

# ================================================================ PROJECTS
crumbs = [('/', 'Home'), ('/projects/', 'Projects')]
projects = [
    ('commercial', 'project-epdm-roof', 'Commercial Building', 'EPDM re-roof · Madison, WI', 'Commercial EPDM rubber flat roof after re-roofing'),
    ('commercial', 'project-new-construction', 'New Construction', 'Single-ply TPO · Middleton, WI', 'Workers on a commercial new construction project before roofing'),
    ('residential', 'project-brick-home', 'Single-Family Home', 'Shingle roof replacement · Fitchburg, WI', 'Brick single-family home with a new architectural shingle roof'),
    ('commercial', 'project-apartment-building', 'Multi-Family / HOA', 'Built-up roof restoration · Sun Prairie, WI', 'Multi-family apartment building with a low-slope commercial roof'),
    ('residential', 'project-lakeside-home', 'Two-Story Home', 'Storm damage repair · Monona, WI', 'Two-story home with a gray shingle roof and wraparound porch'),
    ('residential', 'project-suburban-home', 'Suburban Home', 'Full roof replacement · Verona, WI', 'Suburban brick home with a multi-gable shingle roof'),
    ('commercial', 'commercial-rooftop-equipment', 'Warehouse', 'Roof maintenance program · DeForest, WI', 'Warehouse flat roof with rooftop HVAC equipment'),
    ('commercial', 'flat-roof-gravel-vents', 'Office Building', 'Built-up roof repair · Stoughton, WI', 'Gravel built-up roof with vent stacks'),
    ('residential', 'roofer-shingle-roof', 'Ranch Home', 'Shingle roof replacement · Waunakee, WI', 'Roofer installing shingles on a residential roof'),
]
def pf_items(items):
    out = []
    for cat, im, h, meta, alt in items:
        res = ' res' if cat == 'residential' else ''
        out.append(f'''<li class="pf-item" data-cat="{cat}"><figure><div class="ph" data-label="Project photo">{img(im, alt, sizes='(min-width:1024px) 380px, (min-width:640px) 50vw, 100vw')}</div>
<figcaption><span class="pf-type{res}">{cat.title()}</span><h3>{h}</h3><p class="pf-meta">{meta}</p></figcaption></figure></li>''')
    return '\n'.join(out)
body = section(f'''<div class="pf-head">{head_block('Portfolio', 'Roofing Projects Across Dane County', 'pf-title')}
<div class="filters" role="group" aria-label="Filter projects">
<button class="filter-btn" type="button" aria-pressed="true" data-filter="all">All</button>
<button class="filter-btn" type="button" aria-pressed="false" data-filter="commercial">Commercial</button>
<button class="filter-btn" type="button" aria-pressed="false" data-filter="residential">Residential</button></div></div>
<!-- TODO(client): these are STOCK photos with sample captions. Replace with real projects and remove the "Sample photo" badge CSS. -->
<ul class="pf-grid" id="pf-grid" aria-live="polite">{pf_items(projects)}</ul>
<div class="pf-cta"><a class="btn btn-primary" href="#quote">Start Your Project</a><a class="btn btn-outline" href="tel:{TEL}">{icon('phone')}{PHONE}</a></div>''',
               title_id='pf-title', sid='projects')
body += steps_section()
PAGES.append({
    'slug': '/projects/', 'title': 'Roofing Projects Madison WI | Commercial & Residential Portfolio',
    'description': 'See commercial and residential roofing projects across Madison and Dane County: TPO, EPDM, built-up and shingle roofs. Start your project with a free quote.',
    'h1': 'Our Roofing Projects', 'eyebrow': 'Portfolio',
    'sub': 'Commercial flat roofs, re-roofs, repairs and home roof replacements across Madison and Dane County.',
    'crumbs': crumbs, 'hero_points': ['Commercial &amp; residential', 'TPO, EPDM &amp; built-up', 'Shingle roof replacement', 'Across Dane County'],
    'body': body, 'og_image': 'project-epdm-roof', 'schema': [business_node(), breadcrumb_node(crumbs)],
})

# ================================================================ PRIVACY
crumbs = [('/', 'Home'), ('/privacy-policy/', 'Privacy Policy')]
body = section(f'''<div class="legal">
<p class="note-todo"><strong>TODO(client):</strong> This is a starting template, not legal advice. Have it reviewed and updated to match the tools you actually use (form provider, analytics, advertising) before launch.</p>
<p><em>Last updated: [date]</em></p>
<h2 id="pp-title">Who we are</h2>
<p>{BUSINESS['name']} ("we," "us") operates this website. You can reach us at {BUSINESS['street']}, {BUSINESS['city']}, {BUSINESS['region']} {BUSINESS['zip']}, or {PHONE}.</p>
<h2>Information we collect</h2>
<ul><li><strong>Information you give us</strong> through quote, contact and job application forms: name, phone, email, property address, project details, and any resume or notes you choose to send.</li>
<li><strong>Technical information</strong> collected automatically, such as browser type, pages visited and referring site, through cookies and similar technologies used by analytics tools.</li></ul>
<h2>How we use information</h2>
<ul><li>To respond to your request, schedule inspections and prepare estimates.</li><li>To review job applications.</li><li>To operate, secure and improve this website.</li><li>To comply with legal obligations.</li></ul>
<p>We do not sell your personal information.</p>
<h2>How we share information</h2>
<p>We share information only with service providers who help us operate our business and this website (for example, form processing, email and analytics providers), when required by law, or to protect our rights.</p>
<h2>Cookies and analytics</h2>
<p>We may use analytics tools to understand how visitors use the site. You can control cookies through your browser settings.</p>
<h2>Data retention and security</h2>
<p>We keep information only as long as needed for the purposes above and use reasonable safeguards to protect it. No method of transmission over the internet is completely secure.</p>
<h2>Your choices</h2>
<p>You can ask us to access, correct or delete the personal information you have provided by calling {PHONE}.</p>
<h2>Children</h2>
<p>This website is not directed to children under 13, and we do not knowingly collect their information.</p>
<h2>Changes</h2>
<p>We may update this policy. The "last updated" date shows when it last changed.</p>
</div>''', title_id='pp-title')
PAGES.append({
    'slug': '/privacy-policy/', 'title': 'Privacy Policy | Southern Wisconsin Roofing',
    'description': 'Privacy policy for Southern Wisconsin Roofing Co., Inc.: what information we collect through this website, how we use it and your choices.',
    'h1': 'Privacy Policy', 'eyebrow': BUSINESS['name'], 'sub': 'How we collect, use and protect information submitted through this website.',
    'crumbs': crumbs, 'quick_form': False, 'quote': False, 'body': body, 'schema': [breadcrumb_node(crumbs)],
})

# ================================================================ 404
body = section(f'''<div class="section-head center"><p class="lead center">The page you're looking for may have moved. Here are some places to start:</p></div>
<div class="rel-grid">{''.join(f'<a class="rel-card" href="{s["url"]}"><span class="feat-ico">{icon(s["icon"])}</span><span><strong>{s["name"]}</strong><small>{s["short"]}</small></span>{icon("arrow", "rel-arrow")}</a>' for s in SERVICES)}</div>
<div class="pf-cta"><a class="btn btn-primary" href="/">Back to Home</a><a class="btn btn-outline" href="/contact/#quote">Get a Free Quote</a></div>''', label='Helpful links')
PAGES.append({
    'slug': '/404.html', 'title': 'Page Not Found | Southern Wisconsin Roofing', 'noindex': True,
    'description': 'The page you requested could not be found.', 'h1': 'Page Not Found', 'eyebrow': 'Error 404',
    'sub': f'Need a roofer? Call us at {PHONE}, Mon–Fri 7 AM – 5 PM.', 'crumbs': [('/', 'Home'), ('/404.html', 'Not found')],
    'quick_form': False, 'quote': False, 'body': body, 'schema': [], 'sitemap': False,
})

# ================================================================ HOME
HOME_FAQS = [
    ('How much does a commercial flat roof cost in Madison, WI?', '<p>Cost depends on roof size, the membrane system (TPO, EPDM or built-up), insulation requirements under the Wisconsin energy code, whether a full tear-off is needed, deck condition, drainage and rooftop penetrations, and site access. Because every building is different, we inspect the roof first and give you a free, itemized written proposal so you can compare options and budget with confidence.</p><p><a href="#quote">Request your free commercial roofing estimate →</a></p>'),
    ('TPO vs. EPDM: which flat roof is better for a Wisconsin building?', "<p>Both are proven single-ply membranes. TPO is typically white and heat-welded at the seams, which reflects sunlight and creates very strong seams. EPDM is a durable rubber membrane with a long track record in cold climates and excellent flexibility through freeze-thaw cycles. The right choice depends on your building's use, existing roof, budget and energy goals; we will walk you through the trade-offs during your inspection.</p><p><a href=\"/tpo-roofing/\">More on TPO roofing in Madison →</a></p>"),
    ('How long does a flat roof last in Wisconsin?', 'A properly installed commercial flat roof commonly lasts 20 to 30 years, depending on the system, installation quality, drainage and how well it is maintained. Wisconsin freeze-thaw cycles, snow load and ponding water are hard on roofs, which is why scheduled inspections and preventive maintenance are the most cost-effective way to reach the full service life.'),
    ('How do you handle ice dams and snow load on Madison roofs?', 'On homes, ice dams usually come from heat loss into the attic, so lasting fixes involve ventilation, insulation and ice-and-water shield at the eaves. On flat commercial roofs, the concerns are drifting snow, blocked drains and structural load. We inspect drains, scuppers and flashing before winter and can advise on safe snow removal and drainage improvements.'),
    ('Do you help with insurance and storm damage claims?', 'Yes. After hail or wind events we inspect the roof, document damage with photos and a written report, and can meet with your insurance adjuster on site. Your claim decision is made by your insurer, but clear documentation from an experienced roofing contractor helps the process go smoothly.'),
    ('What is included in a commercial roof maintenance plan?', '<p>Our preventive maintenance programs include scheduled inspections (typically spring and fall), debris and drain clearing, minor repairs to seams and flashing, and a written condition report with photos and budgeting recommendations, so property and facility managers can plan capital expenses and extend roof life.</p><p><a href="#quote" data-prefill="commercial" data-service="maintenance">Schedule a roof inspection →</a></p>'),
]


def home_page():
    p = {'slug': '/'}
    main = tpl('home.html')
    main = (main.replace('{{QUICK_FORM}}', quick_form({'slug': '/home', 'qf_title': 'Get a Free Quote'}))
                .replace('{{TRUST}}', trust_bar())
                .replace('{{FAQ}}', faq_section(HOME_FAQS, title='Madison Roofing Questions, Answered', slug='/'))
                .replace('{{QUOTE}}', quote_section()))
    svc = [
        service_node('Commercial Flat Roofing (TPO, EPDM & Built-Up)', '/commercial-roofing/', 'Single-ply TPO and EPDM membrane roofing and built-up roofing systems for commercial, industrial, institutional and multi-family buildings in Madison, WI.', 'Commercial roofing'),
        service_node('Roof Replacement, Re-Roofing & Tear-Offs', '/roof-replacement/', 'Complete tear-offs, re-roofing and roof replacement for commercial and residential buildings in Madison and Dane County.', 'Roof replacement'),
        service_node('Roof Repair & Leak Response', '/roof-repair/', 'Flat roof repair and leak response for commercial and residential roofs in Madison, WI.', 'Roof repair'),
        service_node('Preventive Roof Maintenance Programs', '/roof-maintenance/', 'Scheduled roof inspections, written condition reports and preventive maintenance to extend commercial roof life in Madison, WI.', 'Roof maintenance'),
        service_node('New Construction Roofing', '/new-construction-roofing/', 'Roofing installation for new commercial and residential construction, partnering with general contractors across Dane County.', 'New construction roofing'),
        service_node('Residential Roofing', '/residential-roofing/', 'Roof replacement and repair for Madison-area homeowners.', 'Residential roofing'),
    ]
    p.update({
        'title': 'Commercial & Residential Roofing Madison WI | Since 1937',
        'og_title': 'Madison Commercial & Residential Roofing Since 1937',
        'description': 'Roofing contractor in Madison, WI since 1937. Commercial flat roofing, TPO, roof repair, replacement & maintenance across Dane County. Get a free quote today.',
        'hero_html': main, 'body': '', 'quote': False, 'og_image': 'commercial-rooftop-equipment',
        'schema': [business_node(full=True)] + svc + [faq_node(HOME_FAQS, '/'),
                   {'@type': 'WebSite', '@id': url('/#website'), 'url': url('/'), 'name': BUSINESS['name'], 'publisher': {'@id': url('/#business')}}],
    })
    return p


PAGES.insert(0, home_page())
