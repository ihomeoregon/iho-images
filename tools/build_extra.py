import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from city_data import E, O
from build_city import h2, ul

HIDE = '<style>.site-interior-template-image-header{display:none !important;}.cms-int-content h1{display:none !important;}</style>'
WRAP_OPEN = '<div style="max-width: 820px; margin: 0 auto; padding: 0 16px 30px; line-height: 1.75; font-size: 17px; color: #333;">'

def hero(eyebrow, title, sub):
    return ('<div style="background: #1b2a44; border-radius: 12px; padding: 44px 24px 40px; text-align: center; margin: 0 0 26px;">'
            f'<p style="color: #FCB408; font-weight: bold; letter-spacing: 2px; font-size: 13px; margin: 0 0 10px;">{eyebrow}</p>'
            f'<h2 style="font-size: 36px; line-height: 1.2; margin: 0 0 12px;"><span style="color: #ffffff;">{title}</span></h2>'
            f'<p style="color: #e8ecf2; font-size: 18px; margin: 0;">{sub}</p></div>')

def box(label, inner, gold=True):
    return ('<div style="background: #f7f4ec; border-radius: 10px; padding: 18px 22px; margin: 18px 0; border-left: 4px solid #FCB408;">'
            f'<p style="color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 13px; margin: 0 0 8px;">{label}</p>{inner}</div>')

def tip(t):
    return box("MATTHEW'S TIP", f'<p style="margin: 0;">{t}</p>')

def h3(t):
    return f'<h3 style="font-size: 20px; margin: 22px 0 6px;"><span style="color: #1b2a44;">{t}</span></h3>'

def table(head, rows):
    th = ''.join(f'<th style="text-align: left; padding: 10px 12px; background: #1b2a44; color: #ffffff; font-size: 15px;">{h}</th>' for h in head)
    tr = ''.join('<tr>' + ''.join(f'<td style="padding: 10px 12px; border-bottom: 1px solid #e6e1d6; vertical-align: top; font-size: 15px;">{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div style="overflow-x: auto; margin: 14px 0 10px;"><table style="width: 100%; border-collapse: collapse;"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'

def cta(q):
    return ('<div style="background: #1b2a44; border-radius: 12px; padding: 26px 20px; margin: 34px 0 10px; text-align: center;">'
            f'<h2 style="font-size: 24px; margin: 0 0 8px;"><span style="color: #ffffff;">{q}</span></h2>'
            '<p style="color: #FCB408; font-weight: bold; letter-spacing: 1.5px; font-size: 14px; margin: 0 0 14px;">TEXTING IS THE FASTEST WAY TO REACH ME</p>'
            '<p style="margin: 0 0 10px;"><a href="sms:+19712852718" style="display: inline-block; background: #FCB408; color: #1b2a44; font-weight: bold; font-size: 18px; padding: 14px 32px; border-radius: 6px; text-decoration: none; margin: 6px;">Text Matthew</a> '
            '<a href="tel:+19712852718" style="display: inline-block; background: #1b2a44; color: #ffffff; font-weight: bold; font-size: 18px; padding: 12px 30px; border-radius: 6px; border: 2px solid #FCB408; text-decoration: none; margin: 6px;">Call 971-285-2718</a></p>'
            '<p style="color: #ffffff; font-style: italic; font-size: 15px; margin: 0;">Friendly answers, no pressure.</p></div>')

SIGN = ('<p style="text-align: center; font-size: 16px; margin: 18px 0 0;"><strong>Matthew McCarthy</strong> | &#128241; 971-285-2718<br />'
        'Principal Broker, I Home Oregon Real Estate<br /><span style="font-size: 14px;">* in association with Oregon First, Realtors</span><br />'
        'Broker, Washington First Properties<br /><span style="font-size: 14px; color: #666;">Certified Negotiation Expert (CNE), trained in advanced real estate negotiation &middot; Diamond Masters Circle Qualifier</span></p>')

def foot(*links):
    return '<p style="text-align: center; font-size: 15px; margin: 14px 0 0;">' + ' &nbsp;&middot;&nbsp; '.join(links) + '</p>'

def nb(name, known, homes, around, links=None):
    out = h3(name) + ul([f'<strong>Known for:</strong> {known}', f'<strong>Homes you\'ll find:</strong> {homes}', f'<strong>Getting around:</strong> {around}'])
    if links:
        out += f'<p style="margin: 0 0 10px; font-size: 15px;">Learn more: {" &middot; ".join(E(u, t) for t, u in links)}</p>'
    return out

FH_NOTE = ('<p style="font-size: 14px; color: #666; margin: 26px 0 0;"><em>Equal Housing Opportunity. I describe places, homes and amenities, never who lives in a neighborhood or who it is &ldquo;right&rdquo; for. '
           'Every client is welcome to see homes in any area, and the choice of where to live is always yours.</em></p>')

# ---------------------------------------------------------------- Neighborhoods
def band(title, sub):
    aid = {'North Portland':'north','Northeast Portland':'northeast','Southeast Portland':'southeast','Southwest Portland &amp; Downtown':'southwest','Northwest Portland':'northwest'}.get(title, '')
    return (f'<div id="{aid}" style="background: #1b2a44; border-radius: 12px; padding: 22px 24px; margin: 40px 0 18px; border-bottom: 5px solid #FCB408; scroll-margin-top: 90px;">'
            '<p style="color: #FCB408; font-weight: bold; letter-spacing: 2px; font-size: 12px; margin: 0 0 4px;">PORTLAND NEIGHBORHOODS</p>'
            f'<h2 style="font-size: 28px; margin: 0 0 6px;"><span style="color: #ffffff;">{title}</span></h2>'
            f'<p style="color: #e8ecf2; font-size: 16px; margin: 0;">{sub}</p></div>')

def nb2(name, vibe, eat, events, homes, around):
    return ('<div style="border: 1px solid #e6e1d6; border-left: 5px solid #FCB408; border-radius: 10px; padding: 16px 20px; margin: 0 0 18px;">'
            f'<h3 style="font-size: 21px; margin: 0 0 8px;"><span style="color: #1b2a44;">{name}</span></h3>'
            f'<p style="margin: 0 0 10px;">{vibe}</p>'
            + ul([f'<strong>Eat, drink &amp; shop:</strong> {eat}', f'<strong>Don\'t miss:</strong> {events}',
                  f'<strong>Homes you\'ll find:</strong> {homes}', f'<strong>Getting around:</strong> {around}']) + '</div>')

def neighborhoods():
    P = []
    P += [HIDE, hero('PORTLAND NEIGHBORHOOD GUIDE', 'Portland Neighborhoods: A Local\'s Guide', 'The main streets, food, music, art and annual traditions that give each neighborhood its character'), WRAP_OPEN]
    P.append('<p style="font-size: 19px; margin: 0 0 18px;">Where in Portland will you feel at home? The city has '
             + E('https://www.portland.gov/civic/myneighborhood/neighborhood-program', '94 city-recognized neighborhoods') +
             ', and the best way to understand them is through their main streets: the restaurant rows, record shops, old movie houses and summer street fairs that give each one its own personality. Here are 23 favorites, section by section, from someone who works in them every week.</p>')
    pill = lambda a, t: f'<a href="#{a}" style="display: inline-block; background: #f7f4ec; color: #1b2a44; font-weight: bold; font-size: 15px; padding: 8px 16px; border-radius: 20px; border: 1px solid #FCB408; text-decoration: none; margin: 4px;">{t}</a>'
    P.append('<div style="text-align: center; margin: 0 0 22px;"><p style="color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 13px; margin: 0 0 6px;">JUMP TO A SECTION</p>'
             + pill('north', 'North') + pill('northeast', 'Northeast') + pill('southeast', 'Southeast') + pill('southwest', 'Southwest &amp; Downtown') + pill('northwest', 'Northwest') + '</div>')
    P.append('<p>Portland\'s address system splits the city into North, Northeast, Southeast, Southwest, Northwest and South Portland. The Willamette River divides east from west, Burnside Street divides north from south, and N Williams Avenue divides North Portland from Northeast, so the section tells you a lot about an address, its commute and which bridges you\'ll use.</p>')
    P.append(box('HOW TO USE THIS GUIDE', ul([
        'Each neighborhood covers its <strong>feel</strong>, where to <strong>eat, drink and shop</strong>, the <strong>annual events</strong> worth marking on your calendar, the <strong>homes you\'ll find</strong> and how to <strong>get around</strong>.',
        '<strong>Take a drive.</strong> The best way to get a feel for a neighborhood is to drive, walk or bike its main streets, like Mississippi, Williams, Alberta, Hawthorne, Division, NW 23rd or Multnomah Village. Grab a coffee, browse a few shops and look at the homes on the side streets.',
        'Several school districts serve the city, and boundaries follow streets, not neighborhood names. Check any address with the district, such as the ' + E('https://www.pps.net/Page/21726', 'Portland Public Schools School Finder') + '.',
        'Ready to look? Browse ' + O('/Portland', 'current Portland listings') + ' or ' + O('/Request-a-Private-Showing', 'request a private showing') + '.'])))

    P.append(band('North Portland', 'A peninsula between two rivers, with historic main streets, big summer festivals and the MAX Yellow Line down its spine.'))
    P.append(nb2('St. Johns',
        'St. Johns feels like a small town tucked inside the city. Its downtown along N Lombard has a classic main-street rhythm, and the Gothic towers of the St. Johns Bridge rise over ' + E('https://www.portland.gov/parks/cathedral-park', 'Cathedral Park') + ' on the Willamette, one of the most photographed spots in Portland.',
        'Independent cafes, pubs and shops along Lombard and Philadelphia, plus the vintage St. Johns Twin Cinema.',
        'The St. Johns Bizarre in May, an art-and-craft street festival with a community parade, music, food and a beer garden, and the free ' + E('https://www.jazzoregon.org/', 'Cathedral Park Jazz Festival') + ' each July, billed as the longest-running jazz and blues festival west of the Mississippi.',
        'Early 1900s cottages and bungalows, mid-century homes and newer townhomes.',
        'Bus lines to downtown and the MAX Yellow Line a short ride east; about 20 to 25 minutes to downtown by car.'))
    P.append(nb2('Kenton',
        'Kenton has a friendly, old-Portland main street on N Denver Avenue, watched over by a 31-foot Paul Bunyan statue. It\'s close to the Columbia River, Delta Park and the Expo Center.',
        'A compact strip of neighborhood restaurants, bakeries, bars and shops along Denver.',
        'The Kenton Street Fair each August, with live music on multiple stages and dozens of local makers and food vendors.',
        'Craftsman bungalows, Old Portland four-squares and some newer infill.',
        'The MAX Yellow Line stops at Kenton/N Denver, with quick access to I-5.'))
    P.append(nb2('N Mississippi Avenue',
        'Mississippi is one of North Portland\'s liveliest streets, known for live music, restored storefronts and a creative, walkable energy day and night.',
        'Popular restaurants, breweries, bars and food carts, independent boutiques, and music venues such as Mississippi Studios.',
        'The Mississippi Street Fair each July, one of the city\'s biggest, with three music stages and crowds of 30,000-plus.',
        'Victorians and Craftsman homes alongside modern condos and townhomes.',
        'Very walkable and bikeable; the MAX Yellow Line and frequent buses are a few blocks away.'))
    P.append(nb2('N Williams Avenue',
        'Half a mile east of Mississippi, N Williams has grown into one of Portland\'s busiest dining and shopping corridors, with stylish shops, international cuisine and some of the city\'s most talked-about restaurants. It also carries one of the busiest bike lanes in Portland.',
        'A long run of restaurants, cafes, ice cream and dessert shops, bars and boutiques, plus everyday services and a ' + E('https://newseasonsmarket.com/our-stores/williams', 'New Seasons Market') + ' at N Williams and Fremont.',
        'Seasonal neighborhood events from the Williams business district, including Trick or Treat on Williams in October, and the Good in the Hood festival at nearby Lillis Albina Park each June.',
        'Newer condos and apartments along the avenue, with Victorians, Craftsman homes and townhomes on the side streets.',
        'Frequent TriMet buses, a major bike route, and quick access to I-5, the Rose Quarter and downtown.'))

    P.append(band('Northeast Portland', 'Historic districts, tree-lined streets and a string of lively commercial streets from Alberta to Broadway to Fremont.'))
    P.append(nb2('Alberta Arts District',
        'Alberta Street is Portland\'s colorful, artsy main street, lined with murals, galleries, studios and restaurants, with an easygoing, creative feel.',
        'Galleries, independent shops, restaurants, bars and dessert spots along NE Alberta, plus the Alberta Rose Theatre for concerts and shows.',
        'Last Thursday on Alberta, a monthly arts night with gallery openings and live music for nearly 30 years, and the Alberta Street Fair each summer.',
        'Bungalows, Old Portland homes and a growing number of backyard ADUs and newer townhomes.',
        'Frequent buses on Alberta and MLK; about 15 minutes to downtown by car.'))
    P.append(nb2('Irvington',
        'Irvington is one of Portland\'s grand old neighborhoods: a National Register historic district of stately homes, wide porches and mature street trees, close to the shops of NE Broadway.',
        'Cafes, restaurants and shops along NE Broadway and 15th, with the Lloyd District\'s larger stores nearby.',
        'Summer evenings at Irving Park, and easy access to Moda Center concerts and Blazers games in the Rose Quarter.',
        'Victorian, Colonial Revival and Craftsman homes, many from the early 1900s, plus vintage apartments.',
        'Close to the Lloyd District, MAX light rail and I-5/I-84.'))
    P.append(nb2('Hollywood &amp; Grant Park',
        'Named for its landmark 1926 movie palace, Hollywood is a convenient, transit-rich hub, while neighboring Grant Park has leafy streets and a park famous for its sculptures of Beverly Cleary\'s characters.',
        'Restaurants, coffee, a grocery hub and everyday shopping around NE Sandy and Broadway.',
        'Cult classics, festivals and special screenings at the nonprofit ' + E('https://hollywoodtheatre.org/', 'Hollywood Theatre') + '.',
        'Bungalows, English cottages and Tudors from the 1920s, plus condos near the transit center.',
        'MAX Red, Blue and Green lines at the Hollywood Transit Center; I-84 runs alongside.'))
    P.append(nb2('NE Fremont at 15th (Sabin, Irvington &amp; Alameda)',
        'Where Sabin, Irvington and Alameda meet, NE Fremont and 15th form a small, walkable neighborhood hub. It\'s an easy place to run errands, meet a friend for coffee or stroll to Irving Park, with the larger homes of Alameda Ridge just to the east.',
        'Caffe Destino at Fremont and 14th, a long-time favorite for coffee, house-made pastries and pie; a Whole Foods Market on the next block; plus the Irvington library branch and nearby cafes and restaurants.',
        'A coffee-and-pie stop at Caffe Destino followed by a walk to Irving Park, or a stroll east along NE Fremont to Beaumont Village and its August Fremont Fest.',
        'Craftsman bungalows and Old Portland homes in Sabin and Irvington, and larger 1910s and 1920s homes along Alameda Ridge.',
        'Frequent buses on NE 15th and Fremont; minutes to NE Broadway, the Lloyd District and I-5.'))
    P.append(nb2('Beaumont-Wilshire',
        'Beaumont-Wilshire has a village feel along NE Fremont Street, with curving streets running up to the views of Alameda Ridge.',
        'A walkable cluster of cafes, bakeries, restaurants and shops in Beaumont Village.',
        'Fremont Fest each August, with live local music, a kids\' fun zone and a beer garden.',
        '1920s and 1930s Tudors, cottages and bungalows on curving, tree-lined streets.',
        'Buses on Fremont and 42nd; about 15 to 20 minutes to downtown by car.'))
    P.append(nb2('Laurelhurst',
        'Laurelhurst is a classic Portland neighborhood of curving streets and early-1900s homes, centered on ' + E('https://www.portland.gov/parks/laurelhurst-park', 'Laurelhurst Park') + ', with its duck pond and towering firs, and the gilded Joan of Arc statue at Coe Circle.',
        'Shops and restaurants on E Burnside and nearby Belmont, plus the historic Laurelhurst Theater for movies with pizza and a pint.',
        'Picnics and summer evenings at Laurelhurst Park, listed on the National Register of Historic Places.',
        'Craftsman, Colonial and Tudor homes from the 1910s and 1920s in a historic district that straddles NE and SE.',
        'Close to I-84 and frequent buses on Burnside, Glisan and César E. Chávez Blvd.'))

    P.append(band('Southeast Portland', 'The city\'s largest section: famous food streets, front-porch homes, vintage shops and big parks from Mt. Tabor to the Springwater Corridor.'))
    P.append(nb2('Hawthorne &amp; Belmont',
        'SE Hawthorne is quintessential Portland: vintage clothing, bookshops, record stores and cafes, with the historic Bagdad Theater as its centerpiece. Belmont, a few blocks north, adds a cozy mix of restaurants and bars.',
        'Vintage and independent shops, Powell\'s Books on Hawthorne, food carts, and concerts at nearby Revolution Hall.',
        'The Hawthorne Street Fair, the longest-running in the city, and the Belmont Street Fair, which closes out street-fair season each September.',
        'Craftsman bungalows, Old Portland homes and vintage apartment buildings.',
        'Frequent buses on both streets; about 10 to 15 minutes to downtown.'))
    P.append(nb2('Division &amp; Clinton',
        'SE Division has become one of Portland\'s best-known restaurant rows, while Clinton Street keeps a slower-paced, old-school charm around the long-running Clinton Street Theater. The diagonal streets and rose gardens of Ladd\'s Addition are next door.',
        'A dense run of acclaimed restaurants, bakeries, ice cream shops and bars.',
        'The Clinton Street Fair each September, with local art, music and food.',
        'Bungalows and cottages alongside newer mixed-use buildings and townhomes.',
        'Frequent bus service on Division; very bikeable.'))
    P.append(nb2('Sellwood-Moreland',
        'Sellwood-Moreland has a small-town feel by the river, with antique shops, historic storefronts and plenty of green space, from ' + E('https://www.oakspark.com/', 'Oaks Amusement Park') + ' to the Oaks Bottom Wildlife Refuge.',
        'Antique and specialty shops along SE 13th and Milwaukie avenues, plus neighborhood cafes and restaurants.',
        'Rides and roller skating at Oaks Park, and the Multnomah County Fair held there each May.',
        'Victorians, cottages and bungalows, plus newer condos near the river.',
        'MAX Orange Line stations nearby, the Springwater Corridor trail, and the Sellwood Bridge to the west side.'))
    P.append(nb2('Mt. Tabor',
        E('https://www.portland.gov/parks/mt-tabor-park', 'Mt. Tabor Park') + ' sits on an extinct volcano, with forested trails, historic reservoirs and sunset views of downtown and Mt. Hood. The homes on its slopes share some of the best views on the east side.',
        'Quick access to the shops and restaurants of Hawthorne, Belmont, Division and Montavilla.',
        'The PDX Adult Soapbox Derby each August, when homemade racers roll down the volcano in front of thousands of spectators.',
        'Craftsman, Colonial and Tudor homes on the hillside, plus mid-century homes to the east.',
        'Buses on Belmont, Hawthorne and Division; about 15 to 20 minutes to downtown.'))
    P.append(nb2('Woodstock',
        'Woodstock has a relaxed, neighborly main street on SE Woodstock Boulevard, with Reed College\'s wooded campus nearby.',
        'Bakeries, pubs, restaurants and everyday shops along Woodstock Boulevard.',
        'The Sunday Woodstock Farmers Market, with 30-plus vendors of produce, baked goods and local crafts.',
        'Bungalows, cottages and mid-century ranches, often on larger lots.',
        'Bus lines to downtown and the MAX Orange Line a short drive west.'))
    P.append(nb2('Montavilla',
        'Montavilla\'s historic downtown on SE Stark Street has a cozy, old-fashioned feel, with an independent movie house, a growing food scene and Mt. Tabor just to the west.',
        'Restaurants, bars, coffee shops and the classic Academy Theater along SE Stark.',
        'The Montavilla Street Fair each July, with 120-plus vendors, live music and a kids\' stage, plus a seasonal farmers market.',
        'Bungalows, mid-century homes and newer townhomes.',
        'Close to I-84 and I-205, with frequent buses on Stark and Glisan.'))

    P.append(band('Southwest Portland &amp; Downtown', 'High-rise living downtown, and beyond it wooded hills, winding streets and village centers.'))
    P.append(nb2('Downtown &amp; Goose Hollow',
        'Downtown is Portland\'s cultural core, with theaters, museums, the riverfront and the South Park Blocks. Goose Hollow, just west, is home to Providence Park, where the Timbers and Thorns play.',
        'Restaurants, rooftop bars, food carts, department stores and the Portland Art Museum, plus symphony and Broadway shows at the Portland\'5 theaters.',
        'The Saturday ' + E('https://www.portlandfarmersmarket.org/', 'Portland Farmers Market') + ' at PSU, Portland Saturday Market, the Rose Festival on the waterfront each spring, and Pride each July.',
        'Condos, lofts and historic apartment buildings.',
        'MAX on several lines and the ' + E('https://portlandstreetcar.org/', 'Portland Streetcar') + '; many residents live car-light.'))
    P.append(nb2('South Waterfront',
        'South Waterfront is Portland\'s newest neighborhood: glassy towers along the Willamette, a riverfront greenway, and the ' + E('https://www.gobytram.com/', 'Portland Aerial Tram') + ' gliding up to OHSU.',
        'Cafes, restaurants and a grocery store at the base of the towers, with the Tilikum Crossing bridge leading to the east side.',
        'Riverside walks and bike rides along the greenway and across Tilikum Crossing.',
        'Condo and apartment towers with river and mountain views.',
        'Streetcar, MAX Orange Line and the tram; walkable to the riverfront trail.'))
    P.append(nb2('Hillsdale',
        'Hillsdale is a wooded, hilly neighborhood with a handy town center, close to OHSU and downtown.',
        'A neighborhood library branch, cafes, and the original McMenamins brewpub.',
        'The year-round Hillsdale Farmers Market, with 50-plus local farmers and food artisans.',
        'Mid-century ranches and daylight-basement homes on wooded, hilly lots.',
        'Buses to downtown and close to I-5 and Highway 26.'))
    P.append(nb2('Multnomah Village',
        'Multnomah Village is a storybook main street of shops and cafes along SW Capitol Highway, surrounded by tree-filled streets and Gabriel Park.',
        'Independent bookstores, gift shops, restaurants and pubs, plus classes at the Multnomah Arts Center.',
        'Multnomah Days each August, with a small-town parade, art fair and 150-plus booths, and free summer concerts in Village Park.',
        'Cottages, mid-century homes and newer construction on tree-filled streets.',
        'Bus lines to downtown and about 15 to 20 minutes by car.'))

    P.append(band('Northwest Portland', 'Urban living at its most walkable, with one of the largest urban forests in the country right at its edge.'))
    P.append(nb2('Pearl District',
        'The Pearl turned old warehouses and rail yards into lofts, galleries and restaurants. It\'s polished and walkable, with small parks like Jamison Square tucked between the buildings.',
        'Fine dining, galleries, design shops and ' + E('https://www.powells.com/', 'Powell\'s City of Books') + ' at its southern edge.',
        'First Thursday each month, when galleries open late and an outdoor street gallery of 150-plus artists fills NW 13th Avenue, plus Jazz in the Pearl at Jamison Square in summer.',
        'Condos, lofts and townhomes.',
        'The Portland Streetcar, Union Station nearby, and very walkable streets.'))
    P.append(nb2('Northwest District (Nob Hill)',
        'Nob Hill pairs tree-lined streets of Victorian homes with the boutiques and restaurants of NW 23rd and 21st avenues, and the art-house Cinema 21. Trailheads into ' + E('https://forestparkconservancy.org/', 'Forest Park') + ', with more than 80 miles of trails, are minutes away.',
        'Boutiques, restaurants, bakeries and cafes along NW 23rd and NW 21st.',
        'Hikes in Forest Park and visits to nearby Washington Park, home to the Portland Japanese Garden and the International Rose Test Garden.',
        'Victorians and early 1900s homes, plus vintage and newer apartments and condos.',
        'Streetcar and frequent buses; close to Highway 30 and Highway 26.'))

    P.append(h2('Choosing Your Neighborhood'))
    P.append(ul(['<strong>Visit at different times.</strong> A main street on a Saturday feels different from a Tuesday evening commute.',
                 '<strong>Test the commute.</strong> Drive or ride your actual route at rush hour before you write an offer.',
                 '<strong>Check the details by address.</strong> School boundaries, zoning and future projects are all address-specific. ' + E('https://www.portlandmaps.com/', 'PortlandMaps') + ' shows zoning, permits and property details for any address.']))
    P.append(tip('Pick two or three neighborhoods you love, then let me set up a saved search for each. You\'ll see new listings the moment they hit the market, and we can tour the best ones together.'))
    P.append(h2('Moving to Portland?'))
    P.append('<p>Start with my ' + O('/Moving-to-Portland-Metro', 'relocation guide') + ' and my ' + O('/Living-in-Portland', 'Living in Portland guide') + ' for events and things to do all year, explore the suburbs in my ' + O('/City-Guides', 'city guides') + ', and see ' + O('/Portland-Metro-vs-SW-Washington', 'how Portland Metro compares with SW Washington') + ' on taxes and commutes. When you\'re ready, I can connect you with ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' and walk you through ' + O('/The-Buying-Process', 'how buying works') + '.</p>')
    P.append(cta('Want a tour of a few neighborhoods?'))
    P.append(SIGN)
    P.append(FH_NOTE)
    P.append(foot(O('/Living-in-Portland', '&larr; Living in Portland'), O('/City-Guides', 'All city guides'), O('/Client-Reviews', 'Read client reviews')))
    P.append('</div>')
    return '\n'.join(P) + '\n'

# ---------------------------------------------------------------- OR vs WA
def or_vs_wa():
    P = [HIDE, hero('BUYING ON EITHER SIDE OF THE RIVER', 'Portland Metro vs SW Washington: Where Should You Buy?', 'Taxes, buying costs, commutes and lifestyle, compared side by side'), WRAP_OPEN]
    P.append('<p style="font-size: 19px; margin: 0 0 18px;">Should you live in Oregon and skip the sales tax, or in Washington and skip the income tax? It\'s one of the most common questions I hear, and the honest answer is: it depends on where you work, how you spend, and what kind of home and commute you want.</p>')
    P.append('<p>I\'m licensed on both sides of the Columbia River, as a Principal Broker in Oregon and a Broker in Washington, so I help buyers weigh this choice every week. Here is a plain-language comparison to start with.</p>')
    P.append(h2('The Short Answer'))
    P.append(table(['', 'Portland Metro (Oregon)', 'SW Washington'], [
        ['<strong>Income tax</strong>', 'Yes, 4.75% to 9.9%, plus regional taxes for higher earners in parts of the metro', 'No general income tax today; a new 9.9% tax on income over $1 million is set to begin in 2028'],
        ['<strong>Sales tax</strong>', 'None', 'Yes, about 9% in Vancouver'],
        ['<strong>Selling or transfer tax</strong>', 'None, except Washington County ($1 per $1,000)', 'Real estate excise tax, graduated, starting at 1.1% plus a local rate'],
        ['<strong>Property tax</strong>', 'Assessed value can only rise 3% a year', 'Assessed at market value each year'],
        ['<strong>Getting across the river</strong>', 'MAX, buses and freeways throughout the metro', 'I-5 and I-205 bridges; C-TRAN buses; tolls planned on the I-5 bridge'],
    ]))
    P.append('<p style="font-size: 14px; color: #666;">Rates as of late 2026 and subject to change. This is general information, not tax advice.</p>')

    P.append(h2('1. Income Tax: The Catch Most People Miss'))
    P.append('<p>Oregon\'s income tax runs from 4.75% to 9.9%. For 2026, the top rate starts above $125,000 of taxable income for single filers and $250,000 for joint filers. Higher earners in the Portland area may also owe regional taxes, including Metro\'s Supportive Housing Services tax and, in Multnomah County, the Preschool for All tax. The ' + E('https://www.portland.gov/revenue/personal-tax', 'City of Portland Revenue Division') + ' explains who owes what.</p>')
    P.append('<p>Washington has long had no general income tax. In March 2026 the state passed a 9.9% tax on household income above $1 million, set to start in 2028. It is already facing legal challenges, so watch for updates.</p>')
    P.append(tip('Living in Washington doesn\'t erase Oregon income tax if your paycheck comes from an Oregon job. Oregon taxes wages earned in Oregon, even for Washington residents. If you\'ll keep commuting to an Oregon employer, run the numbers with your tax professional before choosing a side.'))

    P.append(h2('2. Sales Tax and Everyday Spending'))
    P.append('<p>Oregon has no sales tax, which adds up on cars, furniture and appliances when you furnish a new home. In Washington, the combined rate in Vancouver is 8.9% and rises to 9.0% in January 2027, according to the ' + E('https://dor.wa.gov/taxes-rates/sales-use-tax-rates/local-sales-use-tax', 'Washington Department of Revenue') + '. Rates differ by city, so check the address.</p>')

    P.append(h2('3. Property Taxes'))
    P.append('<p>The two states work very differently. In Oregon, a home\'s taxable assessed value can generally rise only 3% a year, so it is often well below market value, and two similar homes on the same street can have very different tax bills. Washington assesses homes at market value each year, with limits on how much the total levies can grow.</p>')
    P.append('<p>The bill for any specific home depends on its local districts, so look it up before you buy: ' + E('https://www.portlandmaps.com/', 'PortlandMaps') + ' for Portland addresses, and the ' + E('https://clark.wa.gov/', 'Clark County') + ' property tools for Vancouver-area homes. I include the current tax figure with every home we look at.</p>')

    P.append(h2('4. Costs When You Buy or Sell'))
    P.append('<p>Washington charges a real estate excise tax when a home sells, usually paid by the seller. The state portion is graduated and starts at 1.1%, with a local rate added on top; the ' + E('https://dor.wa.gov/taxes-rates/other-taxes/real-estate-excise-tax', 'Department of Revenue') + ' lists current thresholds. Oregon has no statewide transfer tax, and Washington County charges $1 per $1,000 of the sale price.</p>')
    P.append('<p>If you may sell again in a few years, it\'s worth factoring the exit cost into your choice. See ' + O('/The-Selling-Process-Page', 'how I help sellers') + ' net more at closing.</p>')

    P.append(h2('5. Commute and Getting Around'))
    P.append('<p>Two freeway bridges, I-5 and I-205, connect Vancouver and Portland, and rush-hour backups are a fact of life on both. The ' + E('https://www.interstatebridge.org/', 'Interstate Bridge Replacement Program') + ' is building a new I-5 bridge, and tolls on the I-5 crossing are expected to begin in 2028.</p>')
    P.append('<p>In Portland Metro, ' + E('https://trimet.org/', 'TriMet') + ' runs MAX light rail and buses across all three counties. In Clark County, ' + E('https://www.c-tran.com/', 'C-TRAN') + ' runs local service and express buses into Portland. If you\'ll commute daily, test your route at rush hour before you buy.</p>')

    P.append(h2('6. Homes and Lifestyle'))
    P.append(ul(['<strong>Portland Metro</strong> offers historic city neighborhoods, walkable main streets and light rail, plus suburbs like ' + O('/Living-in-Lake-Oswego', 'Lake Oswego') + ', ' + O('/Living-in-Beaverton', 'Beaverton') + ', ' + O('/Living-in-Happy-Valley', 'Happy Valley') + ' and ' + O('/Living-in-Gresham', 'Gresham') + '.',
                 '<strong>SW Washington</strong> offers a revitalized downtown Vancouver waterfront, many newer neighborhoods, and small cities like ' + O('/Living-in-Camas', 'Camas') + ', ' + O('/Living-in-Ridgefield', 'Ridgefield') + ', ' + O('/Living-in-Battle-Ground', 'Battle Ground') + ' and ' + O('/Living-in-Washougal', 'Washougal') + ', plus acreage in ' + O('/Living-in-Brush-Prairie', 'Brush Prairie') + ' and ' + O('/Living-in-La-Center', 'La Center') + '.',
                 '<strong>Both sides</strong> put the Columbia River Gorge, Mt. Hood and the coast within easy reach.']))
    P.append('<p>For schools, every district publishes official results: see the ' + E('https://www.oregon.gov/ode/schools-and-districts/reportcards/reportcards/Pages/default.aspx', 'Oregon At-A-Glance profiles') + ' and the ' + E('https://washingtonstatereportcard.ospi.k12.wa.us/', 'Washington State Report Card') + ', and confirm boundaries by address with the district.</p>')

    P.append(h2('So, Which Side Is Right for You?'))
    P.append(ul(['<strong>Work in Oregon?</strong> You\'ll owe Oregon income tax either way, so focus on sales tax, commute and the home itself.',
                 '<strong>Work in Washington or remotely for a Washington employer?</strong> Living in Washington can mean little or no state income tax.',
                 '<strong>Big purchases ahead?</strong> Oregon\'s lack of sales tax can matter more than you think.',
                 '<strong>Retired or living on investments?</strong> Talk with a tax professional; the answer depends heavily on your income sources.']))
    P.append('<p>Moving from out of state? Start with my ' + O('/Moving-to-Portland-Metro', 'relocation guide') + '. Wherever you land, I can show you homes on both sides, compare the full cost of ownership for each one, and connect you with ' + O('/Trusted-Lender-Referrals', 'lenders licensed in both states') + '. Browse ' + O('/Oregon-Listings', 'Oregon listings') + ' or ' + O('/Washington-Listings', 'SW Washington listings') + ', or explore ' + O('/Portland-Neighborhoods', 'Portland\'s neighborhoods') + '.</p>')
    P.append('<p style="font-size: 14px; color: #666;"><em>This page is general information, not tax or legal advice. Tax rules change; please confirm details with a qualified tax professional.</em></p>')
    P.append(cta('Weighing Oregon vs Washington?'))
    P.append(SIGN)
    P.append(FH_NOTE)
    P.append(foot(O('/City-Guides', '&larr; All city guides'), O('/The-Buying-Process', 'The buying process'), O('/Client-Reviews', 'Read client reviews')))
    P.append('</div>')
    return '\n'.join(P) + '\n'

# ---------------------------------------------------------------- LGBTQ+ guide
def lgbtq():
    P = [HIDE, hero('PORTLAND METRO &amp; SW WASHINGTON', 'An LGBTQ+ Homebuyer\'s Guide', 'Your rights, practical tips and local community resources for buying a home'), WRAP_OPEN]
    P.append('<p style="font-size: 19px; margin: 0 0 18px;">Will I be treated fairly, start to finish? For many LGBTQ+ buyers, that question comes before price, bedrooms or neighborhood. Here\'s what the law says in Oregon and Washington, what to know about buying with a partner, and where to find community once you arrive.</p>')
    P.append('<p>I\'m a Principal Broker in Oregon and a Broker in Washington, a member of the National Association of Gay &amp; Lesbian Real Estate Professionals (NAGLREP), and I\'ve helped LGBTQ+ buyers and sellers across Portland Metro and SW Washington for years.</p>')

    P.append(h2('1. Your Rights, in Brief'))
    P.append(ul(['<strong>Oregon</strong> state law prohibits housing discrimination because of sexual orientation or gender identity, in sales, rentals, lending and advertising.',
                 '<strong>City of Portland</strong> code adds its own protections, including for family or relationship structure.',
                 '<strong>Washington</strong> state law protects sexual orientation and gender identity or expression in housing, including in Vancouver and all of Clark County.',
                 '<strong>Federal</strong> protection is less certain right now, which makes these state laws your strongest protection here.']))
    P.append('<p>For the details, exceptions and how to file a complaint, read my full article, ' + O('/LGBTQ-Fair-Housing-Rights', 'Your Fair Housing Rights as an LGBTQ+ Buyer, Seller or Renter') + '.</p>')

    P.append(h2('2. How I Work With You'))
    P.append(ul(['<strong>Every home, every area.</strong> I\'ll show you any home in any neighborhood you want to see, and I\'ll never steer you toward or away from an area.',
                 '<strong>Your names, your pronouns, your family.</strong> I won\'t assume anything about your relationship or household, and I\'ll make sure the people we work with get it right too.',
                 '<strong>Professionals I trust.</strong> I\'ll introduce you to ' + O('/Trusted-Lender-Referrals', 'lenders') + ' and ' + O('/Trusted-Home-Service-Pros', 'home pros') + ' who treat every client with respect, and you\'re always free to choose your own.',
                 '<strong>A strong advocate.</strong> As a Certified Negotiation Expert (CNE), trained in advanced real estate negotiation, I work to get you the best terms on the home you choose.']))

    P.append(h2('3. Buying With a Partner, Spouse or Co-Buyers'))
    P.append('<p>How you hold title affects what happens if one owner dies, if you separate, or if you sell. The options differ for married couples, registered domestic partners, unmarried partners and friends or multiple partners buying together.</p>')
    P.append(ul(['<strong>Decide how you\'ll take title</strong> before closing, and ask the title company to explain your choices.',
                 '<strong>Put it in writing.</strong> If you\'re not married, a co-ownership agreement can spell out who paid what and what happens if plans change. An attorney can draft one.',
                 '<strong>Update your estate plan.</strong> Wills, beneficiary designations and powers of attorney matter even more for unmarried owners.',
                 '<strong>Keep names consistent.</strong> The names on your loan and title should match your legal ID. If a legal name change is in progress, tell your lender early so documents line up at closing.']))
    P.append(tip('Bring up title and estate planning early, not at the closing table. I\'ll make sure you have time to talk with the title officer and an attorney before you sign anything.'))

    P.append(h2('4. Choosing Where to Live'))
    P.append('<p>You may wonder which neighborhoods I\'d suggest. Fair housing law doesn\'t let agents point buyers toward or away from areas based on who lives there, and I think that protects you too: the choice is always yours. What I can do is help you research every area you\'re curious about:</p>')
    P.append(ul(['Explore my ' + O('/City-Guides', 'city guides') + ' and the ' + O('/Portland-Neighborhoods', 'Portland neighborhood guide') + ' for main streets, parks, events and commutes.',
                 'Visit at different times of day and week, and talk with local businesses and neighbors.',
                 'Look at community calendars, local organizations and city policies, such as the resources below.',
                 'Compare ' + O('/Portland-Metro-vs-SW-Washington', 'Portland Metro and SW Washington') + ' on taxes and commutes.']))

    P.append(h2('5. Community Resources'))
    P.append(ul([E('https://www.pdxqcenter.org/', 'Q Center') + ', Portland\'s LGBTQ+ community center, with peer groups, events and resources.',
                 E('https://www.pridenw.org/', 'Pride Northwest') + ' hosts the Portland Pride Waterfront Festival and Parade each July and lists Pride events across Oregon and SW Washington.',
                 E('https://swwapa.org/', 'Southwest Washington Pride Alliance') + ' presents Saturday in the Park Pride at Esther Short Park in downtown Vancouver each July.',
                 E('https://lgbtq.wa.gov/', 'Washington State LGBTQ Commission') + ' for statewide resources and events.',
                 E('https://www.basicrights.org/', 'Basic Rights Oregon') + ' for advocacy and know-your-rights information in Oregon.',
                 E('https://thegsba.org/', 'GSBA') + ', Washington\'s LGBTQ+ and allied chamber of commerce, and its business directory.',
                 E('https://fhco.org/', 'Fair Housing Council of Oregon') + ' and the ' + E('https://fhcwashington.org/', 'Fair Housing Center of Washington') + ' if you ever need help with a housing concern.']))

    P.append(h2('Ready to Start?'))
    P.append('<p>Moving from out of town? See my ' + O('/Moving-to-Portland-Metro', 'relocation guide') + '. Begin with ' + O('/The-Buying-Process', 'how buying works') + ', browse ' + O('/Oregon-Listings', 'Oregon') + ' or ' + O('/Washington-Listings', 'SW Washington') + ' listings, or ' + O('/Request-a-Private-Showing', 'request a private showing') + '. Selling first? Get a ' + O('/Your-Home-Value', 'free home value estimate') + '.</p>')
    P.append('<p style="font-size: 14px; color: #666;"><em>General information, not legal or tax advice. For title and estate questions, please consult a licensed attorney.</em></p>')
    P.append(cta('Questions about buying? Let\'s talk.'))
    P.append(SIGN)
    P.append(FH_NOTE)
    P.append(foot(O('/LGBTQ-Fair-Housing-Rights', 'LGBTQ+ fair housing rights'), O('/City-Guides', 'City guides'), O('/Client-Reviews', 'Read client reviews')))
    P.append('</div>')
    return '\n'.join(P) + '\n'


# ---------------------------------------------------------------- Relocation
def relocation():
    P = [HIDE, hero('RELOCATION GUIDE', 'Moving to Portland Metro &amp; SW Washington', 'Everything to know before you move, from choosing a side of the river to your first 30 days'), WRAP_OPEN]
    P.append('<p style="font-size: 19px; margin: 0 0 18px;">Thinking about a move to Portland Metro or SW Washington, but not sure where to start? You\'re not alone. People come here for the forests, rivers and mountains, the food and arts scene, and a pace of life that leaves room for all of it. This guide walks you through the big decisions and the practical to-dos, with links to everything you\'ll need.</p>')
    P.append('<p>I\'m a Principal Broker in Oregon and a Broker in Washington, so I help buyers relocate to both sides of the Columbia River. Use this page as your starting point, and reach out any time you want a local\'s take.</p>')
    P.append('<div style="background: #1b2a44; border-radius: 12px; padding: 24px 24px; margin: 22px 0; border-left: 6px solid #FCB408;">'
             '<p style="color: #FCB408; font-weight: bold; letter-spacing: 1.5px; font-size: 13px; margin: 0 0 8px;">BUYING FROM OUT OF TOWN? SEE EVERYTHING, WITHOUT THE FLIGHT</p>'
             '<p style="color: #ffffff; font-size: 17px; margin: 0 0 10px;">I\'ve helped multiple clients buy their home without ever walking through it in person, thanks to my thorough live video tours. I don\'t just show the highlights. I take you into every room, closet and corner, open the cabinets, check the yard and the systems, and walk you down the street so you see the surroundings, too.</p>'
             '<p style="color: #e8ecf2; font-size: 17px; margin: 0;">Along the way, I give you my honest take: anything I notice about the home\'s condition, layout, noise or traffic, with your plans for the home in mind. You make the decision; I make sure you have the full picture.</p></div>')
    P.append(box('IN THIS GUIDE', ul(['<a href="#lay-of-the-land" style="color: #1b2a44; font-weight: bold;">1. The lay of the land</a>',
        '<a href="#oregon-or-washington" style="color: #1b2a44; font-weight: bold;">2. Oregon or Washington?</a>',
        '<a href="#weather" style="color: #1b2a44; font-weight: bold;">3. The weather, honestly</a>',
        '<a href="#getting-around" style="color: #1b2a44; font-weight: bold;">4. Getting around</a>',
        '<a href="#buying-from-afar" style="color: #1b2a44; font-weight: bold;">5. Buying a home from out of town</a>',
        '<a href="#first-30-days" style="color: #1b2a44; font-weight: bold;">6. Your first 30 days checklist</a>',
        '<a href="#weekends" style="color: #1b2a44; font-weight: bold;">7. What you\'ll do on weekends</a>'])))

    def sec(aid, t):
        return f'<h2 id="{aid}" style="font-size: 25px; margin: 34px 0 10px; scroll-margin-top: 90px;"><span style="color: #1b2a44;">{t}</span></h2>'

    P.append(sec('lay-of-the-land', '1. The Lay of the Land'))
    P.append('<p>The region spreads out from the city of Portland in every direction, and each area has its own feel:</p>')
    P.append(ul(['<strong>The city of Portland</strong> is a city of distinct neighborhoods, each with its own main street. Start with my ' + O('/Portland-Neighborhoods', 'Portland neighborhood guide') + '.',
                 '<strong>West of Portland</strong> (Washington County): ' + O('/Living-in-Beaverton', 'Beaverton') + ', ' + O('/Living-in-Hillsboro', 'Hillsboro') + ' and ' + O('/Living-in-Tigard', 'Tigard') + ', home to much of the region\'s tech industry and connected by MAX light rail.',
                 '<strong>South of Portland</strong> (Clackamas County): ' + O('/Living-in-Lake-Oswego', 'Lake Oswego') + ', ' + O('/Living-in-West-Linn', 'West Linn') + ', ' + O('/Living-in-Happy-Valley', 'Happy Valley') + ', ' + O('/Living-in-Oregon-City', 'Oregon City') + ', ' + O('/Living-in-Milwaukie', 'Milwaukie') + ' and ' + O('/Living-in-Clackamas', 'Clackamas') + '.',
                 '<strong>East County</strong>: ' + O('/Living-in-Gresham', 'Gresham') + ', ' + O('/Living-in-Troutdale', 'Troutdale') + ' and ' + O('/Living-in-Corbett', 'Corbett') + ', the gateway to the Columbia River Gorge.',
                 '<strong>North along the Columbia</strong>: ' + O('/Living-in-Scappoose', 'Scappoose') + ' and ' + O('/Living-in-St-Helens', 'St. Helens') + ' in Oregon.',
                 '<strong>SW Washington</strong> (Clark and Cowlitz counties): ' + O('/Living-in-Vancouver', 'Vancouver') + ', ' + O('/Living-in-Camas', 'Camas') + ', ' + O('/Living-in-Washougal', 'Washougal') + ', ' + O('/Living-in-Ridgefield', 'Ridgefield') + ', ' + O('/Living-in-Battle-Ground', 'Battle Ground') + ', ' + O('/Living-in-Hazel-Dell', 'Hazel Dell') + ', ' + O('/Living-in-Brush-Prairie', 'Brush Prairie') + ', ' + O('/Living-in-La-Center', 'La Center') + ' and ' + O('/Living-in-Longview', 'Longview') + '.']))
    P.append('<p>Every community has its own guide with annual events, parks and local links. See them all on my ' + O('/City-Guides', 'City Guides page') + '.</p>')

    P.append(sec('oregon-or-washington', '2. Oregon or Washington?'))
    P.append('<p>It\'s the first big decision most people make. Oregon has no sales tax but does have a state income tax. Washington has no general income tax today but does have sales tax. Where you work matters too: Oregon taxes wages earned in Oregon even if you live in Washington.</p>')
    P.append('<p>Read my full side-by-side comparison of taxes, buying costs and commutes: ' + O('/Portland-Metro-vs-SW-Washington', 'Portland Metro vs SW Washington: Where Should You Buy?') + '</p>')

    P.append(sec('weather', '3. The Weather, Honestly'))
    P.append('<p>The Pacific Northwest has a reputation for rain, and it\'s earned, mostly from fall through spring. Winters are generally mild and gray, with steady drizzle more often than downpours, and snow in the city is usually occasional rather than an all-season affair. The rainy season isn\'t nonstop, either: dry spells and crisp, sunny days break through all winter, and locals make the most of them with a walk in the park or a drive to the Gorge. The payoff is spring, when the region turns green and flowering, and summer, which is typically warm, dry and sunny, with long evenings outdoors.</p>')
    P.append(tip('A good rain jacket, a favorite neighborhood coffee shop and a winter weekend trip to the mountains make the first gray season easy. Plan your house hunt for any season: homes show their drainage, roofs and gutters best in the rain.'))

    P.append(sec('getting-around', '4. Getting Around'))
    P.append(ul(['<strong>Transit:</strong> ' + E('https://trimet.org/', 'TriMet') + ' runs MAX light rail, buses and WES commuter rail in the Oregon metro area, along with the ' + E('https://portlandstreetcar.org/', 'Portland Streetcar') + ' in the city. ' + E('https://www.c-tran.com/', 'C-TRAN') + ' serves Clark County, including express buses into Portland.',
                 '<strong>Driving:</strong> I-5 and I-205 are the main north-south routes, with bridges over the Columbia between Vancouver and Portland. Test your commute at rush hour before you choose a neighborhood.',
                 '<strong>Biking and walking:</strong> Portland is known for its bike lanes and neighborhood greenways, and many close-in neighborhoods are very walkable.',
                 '<strong>Flying:</strong> ' + E('https://www.flypdx.com/', 'Portland International Airport (PDX)') + ' serves the whole region and opened its new main terminal, with its signature wood roof, in August 2024. The MAX Red Line runs straight there.']))

    P.append(sec('buying-from-afar', '5. Buying a Home From Out of Town'))
    P.append('<p>Buying from another state is very doable with the right plan. Here\'s how I help relocating buyers:</p>')
    P.append(ul(['<strong>A strategy call first.</strong> We talk through your budget, commute, must-haves and timeline, and I suggest areas to explore based on what you tell me you want.',
                 '<strong>Smart saved searches.</strong> I set up listing alerts for the areas you choose, so you see new homes the moment they hit the market.',
                 '<strong>Thorough live video tours.</strong> I walk you through every room and corner, the yard and the street, and share honest notes on anything I see. Multiple clients have bought this way without visiting first.',
                 '<strong>A focused visit.</strong> When you come to town, we plan a tour day around the homes and areas that best fit your list.',
                 '<strong>Local financing.</strong> I\'ll introduce you to ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' who know both states, so your pre-approval is ready before you tour.',
                 '<strong>Skilled negotiation.</strong> As a Certified Negotiation Expert (CNE), trained in advanced real estate negotiation, I work to get you the best terms, even when you\'re buying from afar.']))
    P.append('<p>Selling a home where you live now? I can also connect you with a trusted agent there through my ' + O('/Relocation-Agent-Referrals', 'relocation agent referrals') + '. And see ' + O('/The-Buying-Process', 'how the buying process works') + ' here.</p>')

    P.append(sec('first-30-days', '6. Your First 30 Days Checklist'))
    P.append('<p>Both states give new residents 30 days to switch over the basics:</p>')
    P.append(table(['', 'Oregon', 'Washington'], [
        ['<strong>Driver license</strong>', 'Within 30 days at an ' + E('https://www.oregon.gov/odot/dmv/pages/new2or/moving.aspx', 'Oregon DMV') + ' office', 'Within 30 days at a ' + E('https://dol.wa.gov/node/471', 'Washington DOL') + ' office'],
        ['<strong>Vehicle title and registration</strong>', 'Within 30 days', 'Within 30 days; you\'ll need your WA license first'],
        ['<strong>Electricity</strong>', E('https://portlandgeneral.com/', 'PGE') + ' or ' + E('https://www.pacificpower.net/', 'Pacific Power') + ', depending on the address', E('https://www.clarkpublicutilities.com/', 'Clark Public Utilities') + ' in Clark County'],
        ['<strong>Natural gas</strong>', E('https://www.nwnatural.com/', 'NW Natural'), E('https://www.nwnatural.com/', 'NW Natural') + ' in much of Clark County'],
        ['<strong>Register to vote</strong>', E('https://sos.oregon.gov/voting', 'Oregon voter registration') + ' (vote by mail)', E('https://www.sos.wa.gov/elections', 'Washington voter registration') + ' (vote by mail)'],
    ]))
    P.append(ul(['<strong>Water, sewer and garbage</strong> are set up through your city or a local hauler; I\'ll share the right contacts for your new address.',
                 '<strong>Get a library card</strong> at ' + E('https://multcolib.org/', 'Multnomah County Library') + ', your county library, or ' + E('https://www.fvrl.org/', 'Fort Vancouver Regional Library') + ' in SW Washington.',
                 '<strong>Need home services?</strong> See ' + O('/Trusted-Home-Service-Pros', 'my trusted home pros') + ' for movers, cleaners, contractors and more.']))
    P.append('<p style="font-size: 14px; color: #666;"><em>Requirements can change; confirm details with each agency before your move.</em></p>')

    P.append(sec('weekends', '7. What You\'ll Do on Weekends'))
    P.append(ul(['<strong>The Columbia River Gorge</strong>, with waterfalls and trails less than an hour east of Portland.',
                 '<strong>Mt. Hood</strong> for skiing, snowshoeing and summer hikes, about an hour and a half from the city.',
                 '<strong>The Oregon Coast</strong>, with beach towns about an hour and a half to two hours west.',
                 '<strong>Willamette Valley wine country</strong>, just southwest of the metro.',
                 '<strong>Close to home:</strong> street fairs, farmers markets, food carts, live music and festivals all year. Each of my ' + O('/City-Guides', 'city guides') + ' lists its favorite annual events by season.']))

    P.append(h2('Ready to Start Planning Your Move?'))
    P.append('<p>Text me your timeline, the areas you\'re curious about and what matters most in your next home. I\'ll send back a few suggestions and set up your listing alerts so you can start browsing right away. You can also start with ' + O('/Oregon-Listings', 'Oregon listings') + ' or ' + O('/Washington-Listings', 'SW Washington listings') + '.</p>')
    P.append(cta('Moving to Portland Metro or SW Washington?'))
    P.append(SIGN)
    P.append(FH_NOTE)
    P.append(foot(O('/City-Guides', '&larr; All city guides'), O('/Portland-Neighborhoods', 'Portland neighborhoods'), O('/Client-Reviews', 'Read client reviews')))
    P.append('</div>')
    return '\n'.join(P) + '\n'

PAGES = {
    'Portland-Neighborhoods': dict(fn=neighborhoods, name='Portland Neighborhoods', header='Portland Neighborhoods: A Local\'s Guide',
        title='Portland Neighborhoods Guide | Homes, Parks & Main Streets',
        desc='A local Realtor\'s guide to 23 Portland neighborhoods: food, music, art, street fairs, home styles and commutes, from St. Johns to Sellwood.',
        kw='Portland neighborhoods, best Portland neighborhoods guide, living in Portland Oregon, Portland homes for sale, Sellwood, Alberta Arts District, Pearl District',
        og='Portland Neighborhoods: A Local\'s Guide', ogd='Food, music, art, street fairs and home styles in 23 Portland neighborhoods.'),
    'Portland-Metro-vs-SW-Washington': dict(fn=or_vs_wa, name='Portland Metro vs SW Washington', header='Portland Metro vs SW Washington: Where Should You Buy?',
        title='Portland Metro vs SW Washington: Where to Buy a Home',
        desc='Oregon or Washington? Compare income and sales tax, property tax, buying costs, commutes and lifestyle with a Realtor licensed in both states.',
        kw='Oregon vs Washington taxes, live in Vancouver work in Portland, Portland vs Vancouver WA, buy a home Oregon or Washington, Clark County vs Portland',
        og='Portland Metro vs SW Washington: Where Should You Buy?', ogd='Taxes, buying costs, commutes and lifestyle, compared side by side.'),
    'Moving-to-Portland-Metro': dict(fn=relocation, name='Moving to Portland Metro', header='Moving to Portland Metro & SW Washington: Your Relocation Guide',
        title='Moving to Portland Metro & SW Washington | Relocation Guide',
        desc='Relocating to Portland Metro or SW Washington? Where to live, Oregon vs Washington, weather, getting around and your first-30-days checklist.',
        kw='moving to Portland Oregon, relocating to Portland, moving to Vancouver WA, Portland relocation guide, new to Oregon checklist, Portland Metro realtor',
        og='Moving to Portland Metro & SW Washington: Your Relocation Guide', ogd='Where to live, Oregon vs Washington, weather, commutes and your first-30-days checklist.'),
    'LGBTQ-Homebuyer-Guide': dict(fn=lgbtq, name='LGBTQ+ Homebuyer Guide', header='An LGBTQ+ Homebuyer\'s Guide to Portland Metro & SW Washington',
        title='LGBTQ+ Homebuyer Guide | Portland Metro & SW Washington',
        desc='Buying a home as an LGBTQ+ buyer in Oregon or Washington: your fair housing rights, buying with a partner, and local community resources.',
        kw='LGBTQ homebuyer guide, gay realtor Portland, LGBTQ real estate agent Portland Metro, buying a home with a partner Oregon, LGBTQ fair housing Washington',
        og='An LGBTQ+ Homebuyer\'s Guide to Portland Metro & SW Washington', ogd='Your rights, practical tips and community resources for buying a home.'),
}

if __name__ == '__main__':
    import json
    os.makedirs('pages/extra', exist_ok=True)
    meta = {}
    for slug, p in PAGES.items():
        open(f'pages/extra/{slug}.html', 'w').write(p['fn']())
        meta[slug] = {k: v for k, v in p.items() if k != 'fn'}
    json.dump(meta, open('pages/extra/meta.json', 'w'), indent=1)
    print('built', list(PAGES))
