import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from city_data import CITIES, E, O, LS

ST = {'OR': 'Oregon', 'WA': 'Washington'}
SEASON_ICON = {'Spring': '&#127799;', 'Summer': '&#9728;&#65039;', 'Fall': '&#127810;', 'Winter': '&#10052;&#65039;'}

def h2(t): return f'<h2 style="font-size: 25px; margin: 34px 0 10px;"><span style="color: #1b2a44;">{t}</span></h2>'
def ul(items): return '<ul style="margin: 0 0 10px;">' + ''.join(f'<li style="margin: 0 0 6px;">{i}</li>' for i in items) + '</ul>'

def slug(c): return 'Living-in-' + c['name'].replace(' & ', '-and-').replace('.', '').replace(' ', '-')
def page_name(c): return 'Living in ' + c['name'].replace(' & ', ' and ')
def title(c): return f"Living in {c['name']}, {ST[c['state']]}: A Local Guide"

def build(c):
    st = ST[c['state']]
    nm = c['name']
    schools = ', '.join(E(u, n) for n, u in c['schools'])
    seasons = ''.join(
        f'<div style="background: #f7f4ec; border-radius: 10px; padding: 16px 20px; margin: 0 0 14px; border-left: 4px solid #FCB408;">'
        f'<p style="margin: 0 0 6px; color: #1b2a44; font-weight: bold; font-size: 18px;">{SEASON_ICON[s]} {s}</p>{ul(items)}</div>'
        for s, items in c['seasons'].items())
    faq = [
        (f'Which school district serves {nm}?', f'{nm} is served by {schools}. Boundaries can vary by street, so check the district\'s boundary tool for any address you are considering.'),
        (f'How far is {nm} from downtown Portland?', c['drive'] + '.'),
        (f'What kinds of homes are in {nm}?', c['feel'] + ' I\'m happy to walk you through recent sales and what your budget buys here.'),
    ]
    faq_html = ''.join(f'<p style="margin: 14px 0 4px;"><strong style="color: #1b2a44;">{q}</strong></p><p style="margin: 0;">{a}</p>' for q, a in faq)
    links = ul([E(u, n) for n, u in c['links']] + [E(u, n) for n, u in c['schools']])
    parts = [
        '<style>.site-interior-template-image-header{display:none !important;}.cms-int-content h1{display:none !important;}</style>',
        '<div style="background: #1b2a44; border-radius: 12px; padding: 44px 24px 40px; text-align: center; margin: 0 0 26px;">'
        f'<p style="color: #FCB408; font-weight: bold; letter-spacing: 2px; font-size: 13px; margin: 0 0 10px;">CITY GUIDE &middot; {c["county"].upper()}, {st.upper()}</p>'
        f'<h2 style="font-size: 38px; line-height: 1.2; margin: 0 0 12px;"><span style="color: #ffffff;">Living in {nm}, {st}</span></h2>'
        '<p style="color: #e8ecf2; font-size: 18px; margin: 0;">What it\'s like to live here, and how to enjoy it all year</p></div>',
        '<div style="max-width: 820px; margin: 0 auto; padding: 0 16px 30px; line-height: 1.75; font-size: 17px; color: #333;">',
        f'<p style="font-size: 19px; margin: 0 0 22px;">{c["intro"]}</p>',
        '<div style="border: 1px solid #e6e1d6; border-radius: 10px; padding: 18px 22px; margin: 0 0 10px;">'
        '<p style="color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 13px; margin: 0 0 8px;">AT A GLANCE</p>'
        + ul([f'<strong>County:</strong> {c["county"]}', f'<strong>Schools:</strong> {schools}', f'<strong>Getting to Portland:</strong> {c["drive"]}',
              f'<strong>Homes for sale:</strong> {O(c["listings"], "See current " + nm + " listings")}']) + '</div>',
        h2(f'Neighborhoods &amp; Feel'), f'<p>{c["feel"]}</p>' + (f'<p>{c["extra"]}</p>' if c.get('extra') else '') + (f'<p>{NB_LINK[c["name"]]}</p>' if c['name'] in NB_LINK else ''),
        h2(f'Enjoy {nm} All Year'),
        '<p>Favorite annual events and seasonal happenings. Dates change each year, so check the organizer\'s site before you go.</p>',
        seasons,
        h2('Parks &amp; the Outdoors'), ul(c['outdoors']),
        h2('Eat, Shop &amp; Gather'), f'<p>{c["gather"]}</p>',
        (c.get('stay') or ''),
        h2('Helpful Local Links'), links,
        h2(f'Thinking About a Move to {nm}?'),
        f'<p>Whether you\'re buying your first home, moving up or selling, I can help you understand the {nm} market street by street. '
        f'Start with {O(c["listings"], "current " + nm + " listings")}, get a {O("/Your-Home-Value", "free home value estimate")}, '
        f'or read about {O("/The-Buying-Process", "how buying works")} and {O("/The-Selling-Process-Page", "how I help sellers")}. '
        f'When you\'re ready, I can connect you with {O("/Trusted-Lender-Referrals", "trusted local lenders")}.</p>',
        h2('Frequently Asked Questions'), faq_html,
        '<div style="background: #1b2a44; border-radius: 12px; padding: 26px 20px; margin: 34px 0 10px; text-align: center;">'
        f'<h2 style="font-size: 24px; margin: 0 0 8px;"><span style="color: #ffffff;">Curious about homes in {nm}?</span></h2>'
        '<p style="color: #FCB408; font-weight: bold; letter-spacing: 1.5px; font-size: 14px; margin: 0 0 14px;">TEXTING IS THE FASTEST WAY TO REACH ME</p>'
        '<p style="margin: 0 0 10px;"><a href="sms:+19712852718" style="display: inline-block; background: #FCB408; color: #1b2a44; font-weight: bold; font-size: 18px; padding: 14px 32px; border-radius: 6px; text-decoration: none; margin: 6px;">Text Matthew</a> '
        '<a href="tel:+19712852718" style="display: inline-block; background: #1b2a44; color: #ffffff; font-weight: bold; font-size: 18px; padding: 12px 30px; border-radius: 6px; border: 2px solid #FCB408; text-decoration: none; margin: 6px;">Call 971-285-2718</a></p>'
        '<p style="color: #ffffff; font-style: italic; font-size: 15px; margin: 0;">Friendly answers, no pressure.</p></div>',
        '<p style="text-align: center; font-size: 16px; margin: 18px 0 0;"><strong>Matthew McCarthy</strong><br /><strong>Oregon:</strong> Principal Broker | <strong>Washington:</strong> Broker<br /><span style="font-size: 14px; color: #666;">Certified Negotiation Expert (CNE) &middot; Diamond Masters Circle Qualifier</span></p>',
        f'<p style="text-align: center; font-size: 15px; margin: 14px 0 0;">{O("/City-Guides", "&larr; All city guides")} &nbsp;&middot;&nbsp; {O("/Client-Reviews", "Read client reviews")} &nbsp;&middot;&nbsp; {O("/Blog", "Visit the blog")}</p>',
        '</div>',
    ]
    return '\n'.join(parts) + '\n'

def hub():
    def card(c):
        return (f'<a href="https://www.ihomeoregon.com/{slug(c)}" style="display: block; text-decoration: none; color: inherit; background: #f7f4ec; border-radius: 12px; padding: 20px 22px; border-top: 4px solid #FCB408;">'
                f'<span style="display: block; color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 12px;">{c["county"].upper()}</span>'
                f'<span style="display: block; color: #1b2a44; font-size: 21px; font-weight: bold; margin: 4px 0 6px;">{c["name"]}</span>'
                f'<span style="display: block; font-size: 15px;">{c["intro"].split(". ")[0]}.</span></a>')
    grid = lambda cs: '<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 20px; margin: 0 0 40px;">' + '\n'.join(card(c) for c in cs) + '</div>'
    orc = [c for c in CITIES if c['state'] == 'OR']; wa = [c for c in CITIES if c['state'] == 'WA']
    return '\n'.join([
        '<style>.site-interior-template-image-header{display:none !important;}.cms-int-content h1{display:none !important;}</style>',
        '<div style="background: #1b2a44; border-radius: 12px; padding: 44px 24px 40px; text-align: center; margin: 0 0 26px;">'
        '<p style="color: #FCB408; font-weight: bold; letter-spacing: 2px; font-size: 13px; margin: 0 0 10px;">PORTLAND METRO &amp; SW WASHINGTON</p>'
        '<h2 style="font-size: 38px; line-height: 1.2; margin: 0 0 12px;"><span style="color: #ffffff;">City Guides</span></h2>'
        '<p style="color: #e8ecf2; font-size: 18px; margin: 0;">Get to know each community, from neighborhoods and schools to favorite events all year long</p></div>',
        '<div style="max-width: 1000px; margin: 0 auto; padding: 0 16px 30px; line-height: 1.7; font-size: 17px; color: #333;">',
        '<p style="font-size: 19px; text-align: center; margin: 0 0 30px;">Choosing where to live is as important as choosing the home. These guides share what each city is like, how to enjoy it through every season, and helpful local links.</p>',
        h2('Oregon'), grid(orc), h2('Southwest Washington'), grid(wa),
        h2('More Guides for Your Move'),
        '<div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 20px; margin: 0 0 40px;">' + ''.join(
            f'<a href="https://www.ihomeoregon.com/{u}" style="display: block; text-decoration: none; color: inherit; background: #f7f4ec; border-radius: 12px; padding: 20px 22px; border-top: 4px solid #FCB408;">'
            f'<span style="display: block; color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 12px;">{e}</span>'
            f'<span style="display: block; color: #1b2a44; font-size: 21px; font-weight: bold; margin: 4px 0 6px;">{t}</span>'
            f'<span style="display: block; font-size: 15px;">{d}</span></a>'
            for u, e, t, d in [
                ('Portland-Neighborhoods', 'PORTLAND', 'Portland Neighborhoods', 'Main streets, food, music, art and annual events in 23 neighborhoods.'),
                ('Vancouver-Neighborhoods', 'VANCOUVER, WA', 'Vancouver Neighborhoods', 'Downtown, the waterfront, Felida, Salmon Creek and East Vancouver.'),
                ('Camas-Neighborhoods', 'CAMAS, WA', 'Camas Neighborhoods', 'Downtown, Prune Hill, Lacamas Lake and the North Shore.'),
                ('Beaverton-Hillsboro-Neighborhoods', 'WEST SIDE', 'Beaverton &amp; Hillsboro', 'Old Town, Bethany, Orenco Station and Main Street Hillsboro.'),
                ('Lake-Oswego-Neighborhoods', 'LAKE OSWEGO', 'Lake Oswego Neighborhoods', 'Downtown, Lake Grove, Palisades and how lake access works.'),
                ('Gresham-Neighborhoods', 'GRESHAM', 'Gresham Neighborhoods', 'Historic Downtown, the buttes, Pleasant Valley and more.'),
                ('Tigard-Neighborhoods', 'TIGARD', 'Tigard Neighborhoods', 'Main Street, Bull Mountain, Summerlake and Cook Park.'),
                ('West-Linn-Neighborhoods', 'WEST LINN', 'West Linn Neighborhoods', 'Historic Willamette, the riverfront and the hills.'),
                ('Happy-Valley-Neighborhoods', 'HAPPY VALLEY', 'Happy Valley Neighborhoods', 'Nature parks, Mount Hood views and newer neighborhoods.'),
                ('Oregon-City-Neighborhoods', 'OREGON CITY', 'Oregon City Neighborhoods', 'Main Street, the McLoughlin bluff and Canemah.'),
                ('Milwaukie-Neighborhoods', 'MILWAUKIE', 'Milwaukie Neighborhoods', 'A riverfront downtown, light rail and trails.'),
                ('Portland-Metro-vs-SW-Washington', 'OREGON VS WASHINGTON', 'Where Should You Buy?', 'Taxes, buying costs, commutes and lifestyle, side by side.'),
                ('Moving-to-Portland-Metro', 'RELOCATION', 'Moving to Portland Metro', 'Where to live, weather, getting around and your first-30-days checklist.'),
                ('LGBTQ-Homebuyer-Guide', 'BUYER GUIDE', 'LGBTQ+ Homebuyer Guide', 'Your rights, buying with a partner and local community resources.'),
            ]) + '</div>',
        '<div style="background: #1b2a44; border-radius: 12px; padding: 26px 20px; text-align: center;"><p style="color: #ffffff; font-size: 21px; font-weight: bold; margin: 0 0 6px;">Not sure which community fits you best?</p><p style="color: #FCB408; font-weight: bold; letter-spacing: 1.5px; font-size: 13px; margin: 0 0 14px;">TEXTING IS THE FASTEST WAY TO REACH ME</p><p style="margin: 0;"><a href="sms:+19712852718" style="display: inline-block; background: #FCB408; color: #1b2a44; font-weight: bold; font-size: 17px; padding: 12px 28px; border-radius: 6px; text-decoration: none; margin: 5px;">Text Matthew</a> <a href="tel:+19712852718" style="display: inline-block; background: #1b2a44; color: #ffffff; font-weight: bold; font-size: 17px; padding: 10px 26px; border-radius: 6px; border: 2px solid #FCB408; text-decoration: none; margin: 5px;">Call 971-285-2718</a></p></div>',
        '</div>'
    ]) + '\n'

_nl = lambda u, t: f'<a href="https://www.ihomeoregon.com/{u}" style="color: #1b2a44; font-weight: bold;">{t}</a>'
NB_LINK = {
    'Vancouver': 'Want a closer look? My ' + _nl('Vancouver-Neighborhoods', 'Vancouver neighborhood guide') + ' covers downtown, the waterfront, Uptown Village, Felida, Salmon Creek and East Vancouver, with their food, events and home styles.',
    'Camas': 'Want a closer look? My ' + _nl('Camas-Neighborhoods', 'Camas neighborhood guide') + ' covers Downtown Camas, Prune Hill, Lacamas Lake, Grass Valley and the North Shore.',
    'Beaverton': 'Want a closer look? My ' + _nl('Beaverton-Hillsboro-Neighborhoods', 'Beaverton &amp; Hillsboro neighborhood guide') + ' covers Old Town Beaverton, Murrayhill, Bethany, Orenco Station and more.',
    'Hillsboro': 'Want a closer look? My ' + _nl('Beaverton-Hillsboro-Neighborhoods', 'Beaverton &amp; Hillsboro neighborhood guide') + ' covers Orenco Station, AmberGlen &amp; Tanasbourne, Downtown Hillsboro and more.',
    'Lake Oswego': 'Want a closer look? My ' + _nl('Lake-Oswego-Neighborhoods', 'Lake Oswego neighborhood guide') + ' covers downtown and First Addition, Old Town, Lake Grove, Palisades and Westlake, plus how lake access works.',
    'Gresham': 'Want a closer look? My ' + _nl('Gresham-Neighborhoods', 'Gresham neighborhood guide') + ' covers Historic Downtown, the Civic Neighborhood, Gresham Butte, Pleasant Valley and Northeast Gresham.',
    'Tigard': 'Want a closer look? My ' + _nl('Tigard-Neighborhoods', 'Tigard neighborhood guide') + ' covers Downtown Tigard, Bull Mountain, Summerlake, Metzger and Cook Park.',
    'West Linn': 'Want a closer look? My ' + _nl('West-Linn-Neighborhoods', 'West Linn neighborhood guide') + ' covers Historic Willamette, Bolton and Robinwood, Rosemont Summit and Pete\'s Mountain.',
    'Happy Valley': 'Want a closer look? My ' + _nl('Happy-Valley-Neighborhoods', 'Happy Valley neighborhood guide') + ' covers central Happy Valley, Scouters Mountain, Rock Creek and Sunnyside.',
    'Oregon City': 'Want a closer look? My ' + _nl('Oregon-City-Neighborhoods', 'Oregon City neighborhood guide') + ' covers downtown and Main Street, the McLoughlin District, Canemah and Park Place.',
    'Milwaukie': 'Want a closer look? My ' + _nl('Milwaukie-Neighborhoods', 'Milwaukie neighborhood guide') + ' covers Historic Milwaukie, Island Station, Ardenwald and Lake Road.',
}

if __name__ == '__main__':
    os.makedirs('pages/city', exist_ok=True)
    meta = {}
    for c in CITIES:
        html = build(c)
        open(f'pages/city/{slug(c)}.html', 'w').write(html)
        meta[slug(c)] = dict(name=page_name(c), title=title(c), listings=c['listings'], city=c['name'], state=c['state'])
    open('pages/city/City-Guides.html', 'w').write(hub())
    json.dump(meta, open('pages/city/meta.json', 'w'), indent=1)
    print(len(CITIES), 'built')
