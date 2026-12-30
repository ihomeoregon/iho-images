import sys, os, json, re
sys.path.insert(0, os.path.dirname(__file__))
from city_data import E, O
from build_city import h2, ul
from build_extra import box, cta, SIGN, foot, WRAP_OPEN

SLUG = 'About-Matthew-McCarthy'
PHOTO = 'https://content.mediastg.net/dynamic/RealEstate/company/640/account/590427/590427_01132022181728.png'
META = {
    'name': 'About Matthew McCarthy',
    'header': 'Matthew McCarthy, Realtor',
    'title': 'Matthew McCarthy, Realtor | Portland Metro & SW Washington',
    'desc': 'Meet Matthew McCarthy, Principal Broker of I Home Oregon Real Estate: CNE negotiator, agent mentor and Realtor licensed in Oregon and Washington.',
    'kw': 'Matthew McCarthy realtor, Matthew McCarthy real estate, Matthew McCarthy Oregon, Matthew McCarthy broker, I Home Oregon Real Estate, Portland Metro realtor, Vancouver WA realtor',
    'og': 'Meet Matthew McCarthy, Realtor',
    'ogd': 'Principal Broker of I Home Oregon Real Estate, serving Portland Metro and SW Washington.',
}
HIDE = '<style>.site-interior-template-image-header{display:none !important;}.cms-int-content h1{display:none !important;}</style>'

def quote(t, who):
    return ('<div style="border-left: 4px solid #FCB408; padding: 4px 0 4px 20px; margin: 18px 0;">'
            f'<p style="font-style: italic; margin: 0 0 6px;">&ldquo;{t}&rdquo;</p><p style="font-size: 15px; color: #666; margin: 0;">{who}</p></div>')

def about():
    P = [HIDE]
    P.append('<div style="background: #1b2a44; border-radius: 12px; padding: 40px 24px 36px; text-align: center; margin: 0 0 26px;">'
        f'<img src="{PHOTO}" alt="Matthew McCarthy, Realtor and Principal Broker of I Home Oregon Real Estate" width="170" height="170" style="width: 170px; height: 170px; object-fit: cover; object-position: top; border-radius: 50%; border: 4px solid #FCB408; background: #ffffff; margin: 0 auto 18px; display: block;" />'
        '<p style="color: #FCB408; font-weight: bold; letter-spacing: 2px; font-size: 13px; margin: 0 0 10px;">PORTLAND METRO &amp; SW WASHINGTON REALTOR</p>'
        '<h1 style="display: block !important; font-size: 38px; line-height: 1.2; margin: 0 0 12px;"><span style="color: #ffffff;">Matthew McCarthy</span></h1>'
        '<p style="color: #e8ecf2; font-size: 18px; margin: 0;">Principal Broker, I Home Oregon Real Estate</p></div>')
    P.append(WRAP_OPEN)
    P.append('<p style="font-size: 19px; margin: 0 0 18px;">Who will actually be there when the inspection turns up a surprise, or a second offer lands an hour before yours is due? When you hire me, the answer is me. I\'m Matthew McCarthy, a Realtor licensed in both Oregon and Washington, and I work with my clients directly from the first conversation to the day you get the keys, and long after.</p>')
    P.append(box('AT A GLANCE', ul([
        '<strong>Oregon:</strong> Principal Broker, I Home Oregon Real Estate, in association with Oregon First, Realtors',
        '<strong>Washington:</strong> Broker, Washington First Properties',
        '<strong>Negotiation:</strong> Certified Negotiation Expert (CNE)',
        '<strong>Recognition:</strong> Diamond Masters Circle Qualifier',
        '<strong>Experience:</strong> more than 100 homes in ' + O('/sold-and-purchased', 'my sales record'),
        '<strong>Mentor</strong> to other real estate agents',
        '<strong>Member</strong> of the National Association of Gay &amp; Lesbian Real Estate Professionals (NAGLREP) since 2018'])))
    P.append(h2('What It\'s Like to Work With Me'))
    P.append('<p>I lay out every option with its pros and cons, tell you what I\'d want to know in your place, and then leave the decision where it belongs: with you. If a house has a problem, I\'ll point it out, even when it\'s the one you love. If waiting is the smarter move, I\'ll say that too.</p>')
    P.append('<p>I\'m easy to reach, and texting is the fastest way. You\'ll get friendly, straight answers, and I\'ll never hound you.</p>')
    P.append(quote('Over the past 28 years I have bought and sold 7 homes. Hands down, Matthew McCarthy has been the BEST realtor I have ever worked with.', 'Satisfied Client'))
    P.append(h2('Negotiation Is the Job'))
    P.append('<p>Price is only one line of an offer. Repairs, credits, timelines and contingencies can matter just as much, and they\'re where preparation pays off. I earned the Certified Negotiation Expert designation through formal real estate negotiation training, and I bring that same skill to the agents I mentor and to every client I represent.</p>')
    P.append(quote('I told my wife last night that Matthew is the kind of agent I would want if I was selling or buying. He doesn\'t miss a thing!', 'Agent Representing Opposing Party'))
    P.append(h2('Two States, One Realtor'))
    P.append('<p>Plenty of people start their search on one side of the Columbia River and end up on the other. Because I\'m licensed in both states, you don\'t have to change agents if your plans change. If you\'re still deciding, start with my comparison of ' + O('/Portland-Metro-vs-SW-Washington', 'Portland Metro and SW Washington') + ', or explore the communities I serve in my ' + O('/City-Guides', 'city guides') + '.</p>')
    P.append('<p>Moving from farther away? Multiple clients have bought homes with me without ever walking through them first, thanks to thorough live video tours. My ' + O('/Moving-to-Portland-Metro', 'relocation guide') + ' explains how that works.</p>')
    P.append(h2('Everyone Is Welcome Here'))
    P.append('<p>Buying or selling a home is personal, and you should feel respected at every step. I\'m a proud NAGLREP member, and I bring the same commitment to every client. You can read more in my ' + O('/LGBTQ-Homebuyer-Guide', 'LGBTQ+ Homebuyer\'s Guide') + ' and my article on ' + O('/LGBTQ-Fair-Housing-Rights', 'fair housing rights') + ' in Oregon and Washington.</p>')
    P.append(h2('How I Can Help'))
    P.append(ul([
        '<strong>Selling?</strong> See ' + O('/The-Selling-Process-Page', 'how I sell homes') + ' or ask ' + O('/Your-Home-Value', 'what your home is worth') + '.',
        '<strong>Buying?</strong> Walk through ' + O('/The-Buying-Process', 'the buying process') + ' or ' + O('/Request-a-Private-Showing', 'request a private showing') + '.',
        '<strong>Just curious?</strong> My ' + O('/Courtesy-Services', 'courtesy services') + ' are free, with no obligation.',
        '<strong>Want to know how I think?</strong> Read ' + O('/Aim-Aspire-Achieve', 'my approach') + ', ' + O('/Client-Reviews', 'client reviews') + ' or ' + O('/Blog', 'my blog') + '.']))
    P.append(cta('What Can I Help You With?'))
    P.append(SIGN)
    P.append(foot(O('/Client-Reviews', 'Client Reviews'), O('/sold-and-purchased', 'My Sales Record'), O('/Contact-Me', 'Contact Me')))
    P.append('<p style="text-align: center; font-size: 14px; color: #666; margin: 16px 0 0;">Equal Housing Opportunity</p></div>')
    return '\n'.join(P)

if __name__ == '__main__':
    os.makedirs('pages/extra', exist_ok=True)
    body = about()
    open(f'pages/extra/{SLUG}.html', 'w').write(body)
    mp = 'pages/extra/meta.json'; m = json.load(open(mp)); m[SLUG] = META; json.dump(m, open(mp, 'w'), indent=1)
    # structured data: ProfilePage on the About page; blog author points to it
    B = 'https://www.ihomeoregon.com'
    ag = open('tools/schema_agent.html').read()
    j = json.loads(re.search(r'<script[^>]*>(.*)</script>', ag, re.S).group(1))
    person = {'@type': 'Person', '@id': B + '/#matthew', 'name': 'Matthew McCarthy', 'jobTitle': 'Principal Broker', 'telephone': '+1-971-285-2718',
              'url': f'{B}/{SLUG}', 'image': PHOTO, 'worksFor': {'@id': B + '/#agent'},
              'hasCredential': {'@type': 'EducationalOccupationalCredential', 'name': 'Certified Negotiation Expert (CNE)'}, 'sameAs': j['sameAs']}
    j['employee'] = person
    open('tools/schema_agent.html', 'w').write('<script type="application/ld+json">' + json.dumps(j, separators=(',', ':'), ensure_ascii=False) + '</script>\n')
    s = open('tools/schema_pages.html').read()
    old = 'url":B+"/bio/matthewmccarthy"'
    if old in s:
        assert s.count(old) == 1
        s = s.replace(old, f'@id":B+"/#matthew","url":B+"/{SLUG}"')
        guard = 'if(!isPost&&!isGuide)return;'
        assert s.count(guard) == 1 and s.count('function add(o)') == 1
        s = s.replace(guard, f'if(L==="/{SLUG.lower()}"){{var ps=document.createElement("script");ps.type="application/ld+json";ps.text=JSON.stringify({{"@context":"https://schema.org","@type":"ProfilePage","@id":B+"/{SLUG}","url":B+"/{SLUG}","name":"About Matthew McCarthy","mainEntity":{{"@type":"Person","@id":B+"/#matthew","name":"Matthew McCarthy","jobTitle":"Principal Broker","url":B+"/{SLUG}","image":"{PHOTO}","description":"Principal Broker of I Home Oregon Real Estate, serving Portland Metro and SW Washington","worksFor":{{"@id":B+"/#agent"}}}}}});document.head.appendChild(ps);return;}}' + guard)
        open('tools/schema_pages.html', 'w').write(s)
    esc = lambda t: t.replace('&', '&amp;')
    prev = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Preview: About Matthew McCarthy</title>'
        '<style>body{font-family:Georgia,"Times New Roman",serif;margin:0;padding:20px 10px;background:#fff}.bar{max-width:820px;margin:0 auto 14px;font:14px Arial;color:#666;border:1px dashed #ccc;padding:8px 12px;border-radius:8px}</style></head><body>'
        f'<div class="bar"><b>Preview</b> &middot; ihomeoregon.com/{SLUG}<br>Google title: {esc(META["title"])}<br>Description: {META["desc"]}</div>' + body + '</body></html>')
    d = '/mnt/project-files/about-page/'; os.makedirs(d, exist_ok=True)
    open(d + 'Preview About Matthew McCarthy.html', 'w').write(prev)
    print(len(META['title']), len(META['desc']), len(re.sub('<[^>]+>', ' ', body).split()))
