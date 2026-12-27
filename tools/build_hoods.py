"""City neighborhood guides (Vancouver, Camas, Beaverton & Hillsboro, Lake Oswego, Gresham).
Same look as Portland-Neighborhoods. Run from repo root."""
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from city_data import E, O
from build_city import h2, ul
from build_extra import HIDE, WRAP_OPEN, hero, box, tip, cta, SIGN, FH_NOTE, foot, nb2

SIGN_WA = ('<p style="text-align: center; font-size: 16px; margin: 18px 0 0;"><strong>Matthew McCarthy</strong> | &#128241; 971-285-2718<br />'
           'Broker, Washington First Properties<br />'
           'Principal Broker, I Home Oregon Real Estate<br /><span style="font-size: 14px;">* in association with Oregon First, Realtors</span><br />'
           '<span style="font-size: 14px; color: #666;">Certified Negotiation Expert (CNE), trained in advanced real estate negotiation &middot; Diamond Masters Circle Qualifier</span></p>')

def band(eyebrow, title, sub, aid=''):
    a = f' id="{aid}"' if aid else ''
    return (f'<div{a} style="background: #1b2a44; border-radius: 12px; padding: 22px 24px; margin: 40px 0 18px; border-bottom: 5px solid #FCB408; scroll-margin-top: 90px;">'
            f'<p style="color: #FCB408; font-weight: bold; letter-spacing: 2px; font-size: 12px; margin: 0 0 4px;">{eyebrow}</p>'
            f'<h2 style="font-size: 28px; margin: 0 0 6px;"><span style="color: #ffffff;">{title}</span></h2>'
            f'<p style="color: #e8ecf2; font-size: 16px; margin: 0;">{sub}</p></div>')

def pills(items):
    pill = lambda a, t: f'<a href="#{a}" style="display: inline-block; background: #f7f4ec; color: #1b2a44; font-weight: bold; font-size: 15px; padding: 8px 16px; border-radius: 20px; border: 1px solid #FCB408; text-decoration: none; margin: 4px;">{t}</a>'
    return ('<div style="text-align: center; margin: 0 0 22px;"><p style="color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 13px; margin: 0 0 6px;">JUMP TO A SECTION</p>'
            + ''.join(pill(a, t) for a, t in items) + '</div>')

def page(*, eyebrow, title, sub, intro, orient, drive, listings, sections, choosing, tipt, more, ctaq, wa, back):
    P = [HIDE, hero(eyebrow, title, sub), WRAP_OPEN,
         f'<p style="font-size: 19px; margin: 0 0 18px;">{intro}</p>']
    if len(sections) > 1:
        P.append(pills([(s['id'], s['pill']) for s in sections]))
    P.append(f'<p>{orient}</p>')
    P.append(box('HOW TO USE THIS GUIDE', ul([
        'Each neighborhood covers its <strong>feel</strong>, where to <strong>eat, drink and shop</strong>, what <strong>not to miss</strong>, the <strong>homes you\'ll find</strong> and how to <strong>get around</strong>.',
        f'<strong>Take a drive.</strong> {drive}',
        'School boundaries follow streets, not neighborhood names, so check any address directly with the school district.',
        f'Ready to look? Browse {listings} or {O("/Request-a-Private-Showing", "request a private showing")}.'])))
    for s in sections:
        P.append(band(s['eyebrow'], s['title'], s['sub'], s['id'] if len(sections) > 1 else ''))
        P.extend(nb2(*n) for n in s['hoods'])
    P.append(h2('Choosing Your Neighborhood'))
    P.append(ul(choosing))
    P.append(tip(tipt))
    P.append(h2('More Guides for Your Move'))
    P.append(f'<p>{more}</p>')
    P.append(cta(ctaq))
    P.append(SIGN_WA if wa else SIGN)
    P.append(FH_NOTE)
    P.append(foot(*back))
    P.append('</div>')
    return '\n'.join(P) + '\n'

VISIT = '<strong>Visit at different times.</strong> A main street on a Saturday morning feels different from a weekday at 5 p.m.'
COMMUTE = '<strong>Test the commute.</strong> Drive or ride your real route at rush hour, bridges included, before you write an offer.'
MOVE_LINKS = (O('/Moving-to-Portland-Metro', 'relocation guide') + ', ' + O('/Portland-Neighborhoods', 'Portland neighborhoods guide') + ', '
              + O('/Portland-Metro-vs-SW-Washington', 'Oregon vs Washington comparison') + ' and ' + O('/City-Guides', 'all of my city guides'))

# ---------------------------------------------------------------- Vancouver
def vancouver():
    return page(
        eyebrow='VANCOUVER NEIGHBORHOOD GUIDE', title='Vancouver, WA Neighborhoods: A Local\'s Guide',
        sub='Waterfront dining, historic main streets, lakes and trails, neighborhood by neighborhood',
        intro='Which part of Vancouver fits the way you want to live? Washington\'s fourth-largest city stretches from a busy Columbia River waterfront to lakes, wetlands and tech-campus suburbs, and each area has its own rhythm. Here are the neighborhoods I show most often, with the food, events and home styles that set them apart.',
        orient='Vancouver sits right across the Columbia River from Portland Metro. Fourth Plain and Mill Plain boulevards run east to west across the city, I-5 and I-205 carry most trips south over the river, and the farther east or north you go, the newer and more suburban the neighborhoods tend to feel.',
        drive='Spend an afternoon on Main Street from Esther Short Park up through Uptown Village, walk the waterfront to the Grant Street Pier, then drive out to Vancouver Lake and east along Mill Plain to Columbia Tech Center. Grab a coffee and look at the homes on the side streets.',
        listings=O('/Vancouver', 'current Vancouver listings'),
        sections=[
            dict(id='central', pill='Downtown &amp; Waterfront', eyebrow='VANCOUVER NEIGHBORHOODS', title='Downtown, Waterfront &amp; Uptown',
                 sub='Walkable streets, river views and a growing restaurant scene, minutes from the I-5 Bridge.',
                 hoods=[
                    ('Downtown &amp; Esther Short',
                     'Downtown Vancouver centers on Esther Short Park, one of the oldest public squares on the West Coast, with a bell tower, a splash fountain and a playground. Main Street has been recognized among the best main streets in the West, and history is all around: '
                     + E('https://www.nps.gov/fova/', 'Fort Vancouver National Historic Site') + ', the Victorian homes of Officers Row and Pearson Field, the oldest continuously operating airfield west of the Mississippi.',
                     'Restaurants, wine bars, breweries and coffee along Main and Broadway, plus classic and indie films at the historic single-screen Kiggins Theatre.',
                     'The ' + E('https://www.vancouverfarmersmarket.com/', 'Vancouver Farmers Market') + ' on weekends from spring through fall, and summer festivals in Esther Short Park, including the Vancouver Wine &amp; Jazz Festival and the free Vancouver USA Arts &amp; Music Festival each August.',
                     'Condos and apartments downtown, with Victorians, early 1900s homes and Craftsman bungalows in the surrounding blocks.',
                     'Minutes to the I-5 Bridge; C-TRAN buses and The Vine bus rapid transit connect downtown with the rest of the city.'),
                    ('The Waterfront',
                     'Vancouver\'s waterfront turned old industrial land into a polished riverfront district. Its 7.3-acre Waterfront Park and the cable-stayed Grant Street Pier reach out over the Columbia with views toward Mount Hood.',
                     'Riverfront restaurants, winery tasting rooms, rooftop dining and cafes, all within a short walk.',
                     'Sunset strolls on the pier and the Columbia River Renaissance Trail, a 5-mile riverside path that runs east toward Wintler Park.',
                     'Mostly newer condos and apartments with river views.',
                     'Very walkable to downtown, with quick access to I-5 and SR-14.'),
                    ('Uptown Village',
                     'Just north of downtown, Uptown Village is a walkable stretch of Main Street with an independent, neighborhood feel, surrounded by the historic Arnada, Hough and Shumway neighborhoods and John Ball Park.',
                     'Breweries, boutiques, vintage and antique shops, galleries and neighborhood restaurants along Main Street.',
                     'An easy walk downtown to the farmers market and Esther Short Park events.',
                     'Pre-WWII bungalows, Craftsman homes, Victorians and some newer infill.',
                     'Frequent buses and The Vine on Fourth Plain; about 5 minutes to the I-5 Bridge.')]),
            dict(id='north', pill='North &amp; West', eyebrow='VANCOUVER NEIGHBORHOODS', title='North &amp; West Vancouver',
                 sub='Lakes, wildlife areas and greenway trails, with fast access to I-5.',
                 hoods=[
                    ('Felida &amp; Lake Shore',
                     'Felida and Lake Shore sit on Vancouver\'s northwest edge near Vancouver Lake, where open water, farmland and wetlands give the area a wide-open, natural setting while staying close to the city.',
                     'Neighborhood coffee, restaurants and everyday shopping along NW 36th Avenue and NE 99th Street, with more options in nearby Hazel Dell.',
                     'Paddling, birding and picnics at Vancouver Lake Regional Park, the beach at Frenchman\'s Bar along the Columbia, and walks on the Salmon Creek Greenway.',
                     'Split-levels and ranch homes, newer subdivisions, and larger lots and acreage on the edges.',
                     'About 10 minutes to I-5, with a straight shot south to the I-5 Bridge.'),
                    ('Salmon Creek',
                     'Salmon Creek is a convenient, established area in north Vancouver anchored by Washington State University Vancouver and Legacy Salmon Creek Medical Center, with a green belt running through its center.',
                     'Shopping centers, restaurants and coffee near NE 134th Street and the I-5/I-205 junction.',
                     'Swimming and fishing at Klineline Pond in Salmon Creek Regional Park, the Salmon Creek Greenway Trail, and summer concerts at the amphitheater and the Clark County Fair each August, a short drive north.',
                     'Ranch and split-level homes, two-story homes from the 1990s and 2000s, and townhomes.',
                     'Right at the junction of I-5 and I-205, about 20 to 30 minutes to downtown Portland off-peak.')]),
            dict(id='east', pill='East Vancouver', eyebrow='VANCOUVER NEIGHBORHOODS', title='East Vancouver',
                 sub='Planned neighborhoods, parks and big shopping centers near the I-205 bridge and the airport.',
                 hoods=[
                    ('Cascade Park &amp; Fishers Landing',
                     'East Vancouver\'s Cascade Park and Fishers Landing neighborhoods offer tree-lined streets, parks and some of the city\'s most convenient shopping, with the Columbia River along their southern edge.',
                     'Restaurants, coffee, grocery stores including a New Seasons Market at SE 164th, and the shops of Columbia Tech Center.',
                     'Summer evenings at Columbia Tech Center Park, with a Thursday farmers market and the Sunday Sounds concert series, plus trails at Fisher Basin Community Park.',
                     'Single-family homes from the 1980s through today, townhomes, and a few riverfront properties.',
                     'Close to SR-14 and the I-205 Glenn Jackson Bridge, about 15 minutes to PDX; The Vine runs along Mill Plain.')])],
        choosing=[VISIT, COMMUTE,
                  '<strong>Check the details by address.</strong> City limits, school districts and utilities vary across Vancouver and unincorporated Clark County, so I verify them for every home we consider.',
                  '<strong>Look just beyond the city.</strong> ' + O('/Living-in-Hazel-Dell', 'Hazel Dell') + ', ' + O('/Living-in-Brush-Prairie', 'Brush Prairie') + ', ' + O('/Living-in-Camas', 'Camas') + ' and ' + O('/Living-in-Ridgefield', 'Ridgefield') + ' are all part of the same daily orbit and worth a look.'],
        tipt='If you commute into Oregon, compare a few addresses side by side on both bridges at your real drive times. Two homes 10 minutes apart on a map can be 25 minutes apart at 7:30 a.m.',
        more='See my ' + O('/Living-in-Vancouver', 'Living in Vancouver guide') + ' for things to do all year, plus my ' + MOVE_LINKS + '. When you\'re ready, I can connect you with ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' and walk you through ' + O('/The-Buying-Process', 'how buying works') + '.',
        ctaq='Want a tour of a few Vancouver neighborhoods?', wa=True,
        back=(O('/Living-in-Vancouver', '&larr; Living in Vancouver'), O('/City-Guides', 'All city guides'), O('/Client-Reviews', 'Read client reviews')))

# ---------------------------------------------------------------- Camas
def camas():
    return page(
        eyebrow='CAMAS NEIGHBORHOOD GUIDE', title='Camas, WA Neighborhoods: A Local\'s Guide',
        sub='A storybook downtown, lake trails and hillside views, neighborhood by neighborhood',
        intro='What does living in Camas really look like, block by block? This small city on the Columbia packs a tree-lined historic downtown, two lakes, waterfalls and view-filled hillsides into a few square miles. Here\'s how its main areas differ, from someone who shows homes here often.',
        orient='Camas sits about 20 minutes east of downtown Vancouver along SR-14. Downtown and the old mill are down by the Washougal and Columbia rivers, Prune Hill rises to the west, Lacamas Lake stretches north of town, and Grass Valley and the North Shore hold most of the newer neighborhoods.',
        drive='Park downtown and stroll NE 4th Avenue, then drive Lake Road along Lacamas Lake, wind up Prune Hill for the views and loop back through Grass Valley. Stop for a coffee and look at the homes on the side streets.',
        listings=O('/CAMAS', 'current Camas listings'),
        sections=[dict(id='', pill='', eyebrow='CAMAS NEIGHBORHOODS', title='Camas, Area by Area',
                       sub='From the historic downtown core to lakefront trails and newer planned neighborhoods.',
                       hoods=[
            ('Downtown Camas',
             'Downtown Camas is the city\'s heart: a few walkable blocks of NE 4th Avenue lined with trees, flower baskets in summer, bronze sculptures and brick storefronts, with the paper mill\'s history all around.',
             'Boutiques, antiques, bookstores, galleries, wine tasting rooms, cafes and restaurants, plus films and events at the historic Liberty Theatre.',
             E('https://downtowncamas.com/', 'Downtown Camas') + '\'s First Fridays, with gallery receptions, live music and late shopping each month; the Camas Car Show; and Camas Days each July, with a parade, music, vendors and a wine and microbrew street.',
             'Early 1900s homes, cottages and bungalows close to downtown, with some newer infill and townhomes.',
             'Walkable within downtown; SR-14 is minutes away for trips west to Vancouver and the I-205 bridge.'),
            ('Prune Hill',
             'Prune Hill rises on the west side of Camas, an extinct volcanic vent that gives many homes elevated views of the Columbia River, the Portland Metro skyline and Mount Hood. Its streets are leafy and established, and the hills make for a good walk.',
             'Everyday shopping and dining along NW 38th Avenue and nearby Grass Valley, with downtown a short drive away.',
             'Games and practices at Prune Hill Sports Park, and sunset views from the hillside streets.',
             'Established and newer two-story homes, larger custom homes and some view lots.',
             'Quick access to SR-14 and the I-205 bridge, about 25 minutes to downtown Portland off-peak.'),
            ('Lacamas Lake &amp; Lacamas Shores',
             'The neighborhoods around Lacamas Lake trade city streets for water, forest and trails. Lacamas Shores and the homes along Lake Road sit close to some of the best outdoor recreation in Clark County.',
             'Downtown Camas is a few minutes south for dining and shopping.',
             'The 3.5-mile Lacamas Heritage Trail along the lake, and ' + E('https://clark.wa.gov/public-works/lacamas-regional-park', 'Lacamas Regional Park') + ', with Round Lake, the Pothole and Woodburn falls and meadows of blue camas lilies each spring. Kayaking and paddleboarding on the lake in summer.',
             'Custom homes, lakefront and lake-view homes, and established subdivisions.',
             'Lake Road and SR-500 connect to SR-14 and Vancouver.'),
            ('Grass Valley &amp; West Camas',
             'Grass Valley and West Camas balance newer neighborhoods with parks, trails and easy access to shopping in Camas and East Vancouver.',
             'Restaurants, coffee and big-box shopping in Grass Valley and nearby Columbia Tech Center.',
             'Grass Valley Park\'s fields, courts and walking trail.',
             'Newer two-story homes, townhomes and planned subdivisions from the 1990s onward.',
             'Close to SR-14 and the I-205 Glenn Jackson Bridge, about 15 minutes to PDX.'),
            ('North Shore &amp; Fern Prairie',
             'North of Lacamas Lake, the North Shore is Camas\'s newest growth area, with planned neighborhoods and trails, while Fern Prairie to the east opens up into rolling, semi-rural land with larger lots and the small Grove Field airport.',
             'Shopping and dining in downtown Camas and Washougal, a short drive south.',
             'Easy access to the lake trails and the drive east into the Columbia River Gorge.',
             'Newer construction on the North Shore; ranches, custom homes and acreage in Fern Prairie.',
             'A longer drive to SR-14 than other parts of Camas, so test your commute.')])],
        choosing=[VISIT, COMMUTE,
                  '<strong>Check the details by address.</strong> Camas city limits, unincorporated Clark County and nearby Washougal meet in this area, so I confirm the jurisdiction, school district and utilities for every home.',
                  '<strong>Look next door, too.</strong> ' + O('/Living-in-Washougal', 'Washougal') + ' shares the riverfront and the Gorge views, and East ' + O('/Living-in-Vancouver', 'Vancouver') + ' is just west.'],
        tipt='Views on Prune Hill and around the lake vary a lot from one lot to the next. I\'ll check what you\'ll actually see from the main rooms, in every season, before you fall in love with a listing photo.',
        more='See my ' + O('/Living-in-Camas', 'Living in Camas guide') + ' for things to do all year, plus my ' + MOVE_LINKS + '. When you\'re ready, I can connect you with ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' and walk you through ' + O('/The-Buying-Process', 'how buying works') + '.',
        ctaq='Want a tour of Camas neighborhoods?', wa=True,
        back=(O('/Living-in-Camas', '&larr; Living in Camas'), O('/City-Guides', 'All city guides'), O('/Client-Reviews', 'Read client reviews')))

# ---------------------------------------------------------------- Beaverton & Hillsboro
def bvhb():
    return page(
        eyebrow='WASHINGTON COUNTY NEIGHBORHOOD GUIDE', title='Beaverton &amp; Hillsboro Neighborhoods: A Local\'s Guide',
        sub='Restaurant rows, a new arts center, MAX-connected villages and summer street markets',
        intro='Where on Portland Metro\'s west side should you live? Beaverton and Hillsboro have grown into destinations of their own, with a fast-growing restaurant scene, a world-class arts center, walkable villages built around light rail and some of the region\'s busiest summer markets. Here are the neighborhoods I show most, and what makes each one different.',
        orient='Beaverton sits just over the West Hills from downtown Portland, with Hillsboro about 10 miles farther west. Highway 26 (the Sunset Highway) runs along the north, Highway 217 runs through Beaverton, and the MAX Blue Line ties both downtowns together.',
        drive='Start in Old Town Beaverton for lunch, swing by The Round and the Reser, then head to Bethany Village, Orenco Station and Main Street in downtown Hillsboro. Look at the homes on the side streets along the way.',
        listings=O('/Beaverton', 'current Beaverton listings') + ', ' + O('/Hillsboro', 'Hillsboro listings'),
        sections=[
            dict(id='beaverton', pill='Beaverton', eyebrow='WASHINGTON COUNTY NEIGHBORHOODS', title='Beaverton',
                 sub='A downtown food scene, a landmark arts center and hillside neighborhoods with nature parks.',
                 hoods=[
                    ('Downtown &amp; Old Town Beaverton',
                     'Downtown Beaverton has become one of the west side\'s favorite places to eat, with ' + E('https://downtownbeaverton.org/restaurants', 'dozens of restaurants') + ' within walking distance of the Beaverton Central MAX station and an easy mix of old storefronts, murals and new buildings.',
                     'Korean, Vietnamese, Chinese, Burmese and Japanese spots, breweries, bottle shops, bakeries, tea houses and food carts, plus specialty shops in Old Town.',
                     'Shows at the 550-seat ' + E('https://www.thereser.org/', 'Patricia Reser Center for the Arts') + ', and the Beaverton Farmers Market on Saturdays, one of the largest all-agricultural markets in the region.',
                     'Condos and apartments near The Round, with mid-century ranches and older homes on nearby streets.',
                     'MAX Blue and Red lines, the Beaverton Transit Center and quick access to Highway 217.'),
                    ('Murrayhill &amp; Sexton Mountain',
                     'In south Beaverton, Murrayhill and Sexton Mountain wrap around rolling hills with walking paths, greenways and views, close to everyday shopping.',
                     'Restaurants, coffee and grocery stores at Murrayhill Marketplace and along Scholls Ferry Road.',
                     'Trails and oak woodland at Cooper Mountain Nature Park, plus neighborhood parks throughout.',
                     'Two-story homes from the 1980s and 1990s, hillside homes with views and newer construction toward Cooper Mountain.',
                     'Scholls Ferry and Murray Boulevard connect to Highway 217; about 25 to 30 minutes to downtown Portland off-peak.'),
                    ('Bethany',
                     'Bethany, on the north side of Highway 26, is an unincorporated community with tree-lined streets, greenways and newer neighborhoods. Its hub, Bethany Village, has a central fountain and a small amphitheater.',
                     'Restaurants, bakeries, boutiques and a grocery store at Bethany Village Centre, with more dining near PCC Rock Creek.',
                     'Summer evenings around the Bethany Village fountain and walks on the neighborhood trail network.',
                     'Two-story homes from the 1990s onward, townhomes and new construction in North Bethany.',
                     'Quick access to Highway 26; about 20 minutes to downtown Portland off-peak.')]),
            dict(id='hillsboro', pill='Hillsboro', eyebrow='WASHINGTON COUNTY NEIGHBORHOODS', title='Hillsboro',
                 sub='A historic Main Street, award-winning transit villages and easy access to wine country.',
                 hoods=[
                    ('Orenco Station',
                     E('https://www.hillsboro-oregon.gov/our-city/departments/economic-development/development-areas/orenco', 'Orenco Station') + ' is an award-winning, walkable neighborhood built around its MAX stop, with brick townhomes, a central plaza and parks. It takes its name from the Oregon Nursery Company, and a handful of the nursery\'s original cottages still stand near the tracks.',
                     'Restaurants, coffee, a New Seasons Market and shops along Orenco Station Parkway and Cornell Road.',
                     'The Orenco farmers market on Sundays from spring through fall, and community events on the plaza.',
                     'Townhomes, rowhouses, Craftsman-style single-family homes, condos and a few historic cottages.',
                     'MAX Blue and Red lines at Orenco station, with Highway 26 close by.'),
                    ('AmberGlen &amp; Tanasbourne',
                     'AmberGlen and Tanasbourne form Hillsboro\'s busy northeast hub, near major tech campuses, with parks and walking paths tucked between the shopping and offices.',
                     'The Streets of Tanasbourne and nearby centers for dining, shopping and movies.',
                     'Walks and picnics at AmberGlen Park and Orchard Park.',
                     'Condos, apartments, townhomes and newer single-family homes.',
                     'MAX Blue Line nearby and quick access to Highway 26.'),
                    ('Downtown Hillsboro',
                     'Downtown Hillsboro has a classic Main Street with a historic courthouse, local shops and a busy calendar, plus easy drives out to farms and Tualatin Valley wineries.',
                     'Local restaurants, cafes, breweries and shops along Main Street and its side avenues, and live shows at the Venetian Theatre.',
                     'The ' + E('https://www.tuesdaymarketplace.org/', 'Hillsboro Tuesday Night Market') + ' each summer, when Main Street turns into a pedestrian plaza of live music, local vendors and food, and the Saturday ' + E('https://www.hillsboromarkets.org/', 'Hillsboro Farmers Market') + '.',
                     'Early 1900s homes, bungalows and mid-century houses, with new apartments downtown.',
                     'MAX Blue Line to Beaverton and downtown Portland; about 35 to 45 minutes by car to downtown Portland.')])],
        choosing=[VISIT, COMMUTE,
                  '<strong>Check the details by address.</strong> City limits, unincorporated Washington County and school district boundaries overlap here, so I confirm them, plus any special district taxes, for every home.',
                  '<strong>Look next door, too.</strong> ' + O('/Living-in-Tigard', 'Tigard') + ' and ' + O('/Living-in-Lake-Oswego', 'Lake Oswego') + ' are close by on the south side.'],
        tipt='Being near a MAX station can save you a lot of driving on the west side. If transit matters to you, I\'ll map the walk from each home to the nearest stop, not just the straight-line distance.',
        more='See my ' + O('/Living-in-Beaverton', 'Living in Beaverton') + ' and ' + O('/Living-in-Hillsboro', 'Living in Hillsboro') + ' guides for things to do all year, plus my ' + MOVE_LINKS + '. When you\'re ready, I can connect you with ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' and walk you through ' + O('/The-Buying-Process', 'how buying works') + '.',
        ctaq='Want a tour of the west side?', wa=False,
        back=(O('/Living-in-Beaverton', '&larr; Living in Beaverton'), O('/Living-in-Hillsboro', 'Living in Hillsboro'), O('/City-Guides', 'All city guides')))

# ---------------------------------------------------------------- Lake Oswego
def lake_oswego():
    return page(
        eyebrow='LAKE OSWEGO NEIGHBORHOOD GUIDE', title='Lake Oswego Neighborhoods: A Local\'s Guide',
        sub='Lakefront parks, a walkable downtown and wooded hillside streets, neighborhood by neighborhood',
        intro='What sets one Lake Oswego neighborhood apart from the next? The city wraps around Oswego Lake between the Willamette River and Kruse Way, and its neighborhoods range from historic cottages a block from downtown to wooded hillside streets and lakefront estates. Here\'s a closer look at the areas I show most.',
        orient='Lake Oswego is about 15 to 20 minutes south of downtown Portland. Highway 43 runs along the Willamette on the east side, Boones Ferry Road and Kruse Way connect the west side to I-5 and I-205, and Oswego Lake sits in the middle.',
        drive='Start with coffee on A Avenue, walk Millennium Plaza Park to the lake, drive down State Street to George Rogers Park, then head west on Country Club Road to Lake Grove and Boones Ferry Road. Look at the homes on the side streets along the way.',
        listings=O('/Lake-Oswego', 'current Lake Oswego listings'),
        sections=[dict(id='', pill='', eyebrow='LAKE OSWEGO NEIGHBORHOODS', title='Lake Oswego, Area by Area',
                       sub='From the walkable downtown core to the Lake Grove village and wooded west-side streets.',
                       hoods=[
            ('Downtown &amp; First Addition',
             'Downtown Lake Oswego is a walkable town center along A Avenue and State Street, anchored by Millennium Plaza Park on the lake. Next door, First Addition is one of the city\'s oldest neighborhoods, platted in 1888, and was named one of America\'s Great Neighborhoods by the American Planning Association.',
             'Coffee shops, restaurants, wine bars and boutiques along A Avenue, First Street and State Street.',
             'The Lake Oswego Farmers Market at Millennium Plaza Park on Saturdays from late spring into fall, and free Sunday concerts on the plaza stage in summer.',
             'Early 1900s cottages and bungalows, mid-century homes and newer custom builds, plus condos near downtown.',
             'Walkable within downtown; TriMet buses from the Lake Oswego Transit Center and Highway 43 north to Portland.'),
            ('Old Town &amp; George Rogers Park',
             'Just south of downtown, Old Town sits along the Willamette near George Rogers Park, where the remains of the 1866 Oswego Iron Furnace stand beside a riverside beach and sports fields.',
             'Downtown\'s restaurants and shops are a short walk north.',
             'The ' + E('https://lakewood-center.org/', 'Lake Oswego Festival of the Arts') + ' each June at the Lakewood Center for the Arts and George Rogers Park, plus plays year-round at Lakewood Theatre Company and walks on the Oswego Iron Heritage Trail.',
             'Historic cottages, mid-century homes and condos, some with river views.',
             'Highway 43 north to Portland; walkable to downtown.'),
            ('Lake Grove',
             'Lake Grove is Lake Oswego\'s second village center, strung along Boones Ferry Road near the west end of the lake, with an easy, convenient feel.',
             'Lake Grove Village\'s European-style shopping court, a French bakery, a specialty grocer, tap houses and a growing collection of restaurants, including the newer Mercato Grove near Kruse Way.',
             'Summer days at the Lake Grove Swim Park, and quick trips to Bridgeport Village for more shopping.',
             'Mid-century ranches, daylight basements and newer homes on larger, tree-filled lots, some with lake easements.',
             'Quick access to Kruse Way and I-5; about 15 to 20 minutes to downtown Portland off-peak.'),
            ('Palisades',
             'Palisades rises along the south side of the lake with wooded, hilly streets, glimpses of the water and a relaxed, upscale feel.',
             'Downtown and Lake Grove are each a few minutes away.',
             'Wooded neighborhood parks and walking paths, and time on the lake for homes with lake rights.',
             'Custom homes on wooded lots, mid-century and contemporary homes, and lakefront properties.',
             'Country Club Road and Boones Ferry Road connect to I-5 and downtown.'),
            ('Westlake',
             'Westlake, on the city\'s west side, has a more relaxed pace with leafy streets, a community park and a short drive to Kruse Way\'s offices and shopping.',
             'Restaurants and shopping along Boones Ferry Road and Kruse Way, plus nearby Bridgeport Village.',
             'Sports fields, playgrounds and trails at Westlake Park.',
             'Two-story homes from the 1970s through the 1990s and some newer construction.',
             'Very close to I-5 and Highway 217 via Kruse Way.')])],
        choosing=[VISIT, COMMUTE,
                  '<strong>Understand lake access.</strong> Oswego Lake is privately managed, and access comes with lakefront ownership or an easement tied to specific properties. I verify the lake rights, and any dues, for every home we consider.',
                  '<strong>Look next door, too.</strong> ' + O('/Living-in-West-Linn', 'West Linn') + ' and ' + O('/Living-in-Tigard', 'Tigard') + ' are close by and worth a look.'],
        tipt='In Lake Oswego, the lot can matter as much as the house. Slope, trees, drainage and the view from the main rooms are all worth a close look, and I\'ll walk the whole property with you, not just the rooms.',
        more='See my ' + O('/Living-in-Lake-Oswego', 'Living in Lake Oswego guide') + ' for things to do all year, plus my ' + MOVE_LINKS + '. When you\'re ready, I can connect you with ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' and walk you through ' + O('/The-Buying-Process', 'how buying works') + '.',
        ctaq='Want a tour of Lake Oswego neighborhoods?', wa=False,
        back=(O('/Living-in-Lake-Oswego', '&larr; Living in Lake Oswego'), O('/City-Guides', 'All city guides'), O('/Client-Reviews', 'Read client reviews')))

# ---------------------------------------------------------------- Gresham
def gresham():
    return page(
        eyebrow='GRESHAM NEIGHBORHOOD GUIDE', title='Gresham Neighborhoods: A Local\'s Guide',
        sub='A historic Main Avenue, forested buttes and trails, and the gateway to Mount Hood',
        intro='Where in Gresham will you feel most at home? Portland Metro\'s eastern hub has a historic downtown with a busy event calendar, forested buttes with sweeping views and some of the region\'s best trail access, all on the way to Mount Hood and the Columbia River Gorge. Here are the neighborhoods I show most, and what sets each apart.',
        orient='Gresham sits about 25 minutes east of downtown Portland. The MAX Blue Line ends in downtown Gresham, I-84 runs along the north, Burnside and Division carry traffic east and west, and the Springwater Corridor trail runs through the city\'s south side.',
        drive='Start on Main Avenue in Historic Downtown, walk Main City Park, then drive up to the buttes around Persimmon, over to Pleasant Valley and north to the Civic Neighborhood. Grab a coffee and look at the homes on the side streets.',
        listings=O('/Gresham', 'current Gresham listings'),
        sections=[dict(id='', pill='', eyebrow='GRESHAM NEIGHBORHOODS', title='Gresham, Area by Area',
                       sub='From the historic downtown core to hillside view homes and newer planned neighborhoods.',
                       hoods=[
            ('Historic Downtown',
             'Historic Downtown Gresham is an old-fashioned main street along Main Avenue, with more than 150 local shops, eateries and services, larger-than-life bronze sculptures and a lively Arts Plaza with an interactive splash fountain.',
             'Locally owned restaurants, coffee shops, antique stores and boutiques, plus the Gresham History Museum on Main Avenue.',
             'The Gresham Farmers Market on Saturdays from May through October, running since 1986; the Festival of Arts each July; Third Thursday evenings; and the beloved Teddy Bear Parade each September. Main City Park, a 21-acre park with the Gresham Japanese Garden, sits at the south end of Main.',
             'Early 1900s homes and bungalows, mid-century houses, and newer condos and townhomes near the MAX.',
             'MAX Blue Line at Gresham Central, and the ' + E('https://www.greshamoregon.gov/Trails', 'Springwater Corridor') + ' runs right through Main City Park on its way to Portland.'),
            ('Civic Neighborhood',
             'Just north of downtown, the Civic Neighborhood is Gresham\'s newer town center, with shopping, City Hall and housing built around its own MAX station.',
             'Restaurants and shopping at Gresham Station and nearby centers.',
             'An easy walk or ride to downtown\'s farmers market and events.',
             'Condos, apartments, townhomes and newer single-family homes.',
             'MAX Blue Line at Civic Drive; quick access to Burnside and I-84.'),
            ('Gresham Butte &amp; Persimmon',
             'On Gresham\'s southern edge, the Gresham Butte area spreads across forested volcanic buttes with views of Mount Hood and the city below. Persimmon Country Club sits on its southeast side.',
             'Downtown Gresham is a short drive north.',
             'The Gresham Butte Saddle Trail, the Gabbert Butte natural area and Shane T. Bemis Nature Park on Hogan Butte, plus golf at Persimmon.',
             'Hillside homes with views, custom homes, and newer subdivisions around Persimmon.',
             'Hogan Road connects to downtown, Highway 26 and the Springwater Corridor.'),
            ('Pleasant Valley',
             'Pleasant Valley, in southwest Gresham along the Portland border, is a newer planned area with open space, parks and trails, plus views of nearby buttes.',
             'Shopping and dining toward downtown Gresham and Happy Valley.',
             'Trail walks and the forested buttes nearby, including Powell Butte Nature Park just west.',
             'Newer single-family homes and townhomes, with some larger lots.',
             '190th Avenue and Highway 26 connect north to Powell Boulevard and downtown Gresham.'),
            ('Northeast Gresham',
             'Northeast Gresham has established, tree-lined streets near some of the city\'s biggest community resources, including Mt. Hood Community College, Legacy Mount Hood Medical Center and the Gresham Golf Course.',
             'Restaurants and shopping along Stark, Burnside and Division.',
             'Golf, college performances and events at Mt. Hood Community College, and quick drives to the Gorge.',
             'Ranch homes, split-levels and two-story homes from the 1960s onward.',
             'Close to I-84 and Burnside; about 25 to 30 minutes to downtown Portland off-peak.')])],
        choosing=[VISIT, COMMUTE,
                  '<strong>Check the details by address.</strong> School districts and city boundaries in east Multnomah County follow streets, not neighborhood names, so I confirm them for every home we consider.',
                  '<strong>Look next door, too.</strong> ' + O('/Living-in-Troutdale', 'Troutdale') + ', ' + O('/Living-in-Corbett', 'Corbett') + ' and ' + O('/Living-in-Happy-Valley', 'Happy Valley') + ' are close by, each with its own feel.'],
        tipt='If Mount Hood or the Gorge is part of why you\'re looking east, compare how long it takes to reach Highway 26 or I-84 from each home. A few blocks can make your weekend drive noticeably easier.',
        more='See my ' + O('/Living-in-Gresham', 'Living in Gresham guide') + ' for things to do all year, plus my ' + MOVE_LINKS + '. When you\'re ready, I can connect you with ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' and walk you through ' + O('/The-Buying-Process', 'how buying works') + '.',
        ctaq='Want a tour of Gresham neighborhoods?', wa=False,
        back=(O('/Living-in-Gresham', '&larr; Living in Gresham'), O('/City-Guides', 'All city guides'), O('/Client-Reviews', 'Read client reviews')))


def std(city, slug_listing, living, eyebrow, title, sub, intro, orient, drive, hoods, choosing_extra, tipt, ctaq):
    return page(eyebrow=eyebrow, title=title, sub=sub, intro=intro, orient=orient, drive=drive,
        listings=O(slug_listing, f'current {city} listings'),
        sections=[dict(id='', pill='', eyebrow=f'{city.upper()} NEIGHBORHOODS', title=f'{city}, Area by Area',
                       sub='Main streets, parks and home styles, neighborhood by neighborhood.', hoods=hoods)],
        choosing=[VISIT, COMMUTE] + choosing_extra, tipt=tipt,
        more=f'See my {O(living, f"Living in {city} guide")} for things to do all year, plus my ' + MOVE_LINKS + '. When you\'re ready, I can connect you with ' + O('/Trusted-Lender-Referrals', 'trusted local lenders') + ' and walk you through ' + O('/The-Buying-Process', 'how buying works') + '.',
        ctaq=ctaq, wa=False,
        back=(O(living, f'&larr; Living in {city}'), O('/City-Guides', 'All city guides'), O('/Client-Reviews', 'Read client reviews')))

ADDR = '<strong>Check the details by address.</strong> City limits, unincorporated county areas and school district boundaries follow streets, not neighborhood names, so I confirm them for every home we consider.'

def tigard():
    return std('Tigard', '/Tigard', '/Living-in-Tigard', 'TIGARD NEIGHBORHOOD GUIDE', 'Tigard Neighborhoods: A Local\'s Guide',
        'A revived Main Street, hillside views, lakes and a riverfront park, neighborhood by neighborhood',
        'Which part of Tigard fits the way you want to live? This west-side city mixes a walkable, revived Main Street with hillside views on Bull Mountain, lakeside parks in Summerlake and one of Oregon\'s largest shopping centers. Here\'s how its main areas compare.',
        'Tigard sits about 15 to 20 minutes southwest of downtown Portland. Highway 217 runs along its east side, I-5 its southeast corner, and Pacific Highway (99W) cuts through the middle past downtown. Bull Mountain rises on the west edge of the city.',
        'Start on Main Street in Downtown Tigard, walk a stretch of the Fanno Creek Trail, drive up Bull Mountain Road for the views, then loop through Summerlake and down to Cook Park on the Tualatin River. Look at the homes on the side streets along the way.',
        [
         ('Downtown Tigard',
          'Downtown Tigard grew up around Main Street, the heart of the old Tigardville railroad stop. Today its renovated street has independent shops, bars and restaurants, flower-petal gateway sculptures at each end and the Fanno Creek Trail running right through it.',
          'Breweries, taprooms, Mexican and other local restaurants, cafes and shops along Main Street, plus food carts at Universal Plaza.',
          'The ' + E('https://www.tigardfarmersmarket.org/', 'Tigard Farmers Market') + ' at Universal Plaza on Sundays from May through October, plus the spring Art Walk, the Downtown Tigard Wine Walk and the street fair.',
          'Mid-century ranches, newer traditional homes and new mixed-use apartments and townhomes near Main Street.',
          'WES commuter rail and TriMet buses at the Tigard Transit Center, with Pacific Highway and Highway 217 close by.'),
         ('Bull Mountain',
          'Bull Mountain rises to about 700 feet on Tigard\'s western edge, and many hillside homes look out over the valley toward the Cascades. Its streets wind through newer neighborhoods and wooded parks.',
          'Shopping, restaurants and a grocery store at Progress Ridge TownSquare and along Pacific Highway.',
          'The wooded trails and play areas of 10-acre Bull Mountain Park, and a quick drive to Willamette Valley wine country.',
          'Newer traditional and contemporary two-story homes, many with views, and some larger lots.',
          'Bull Mountain Road connects to Pacific Highway; about 25 to 30 minutes to downtown Portland off-peak.'),
         ('Summerlake &amp; Scholls',
          'Summerlake and the Scholls area, on Tigard\'s northwest side, are known for their two lakes: one in Summerlake Park and one behind Progress Ridge TownSquare, with walking paths around both.',
          'Restaurants, coffee and shops at Progress Ridge TownSquare, plus Murrayhill shopping just north.',
          'Loops around the lake at Summerlake Park, with its fields, playground and trails.',
          'Two-story homes from the 1980s through today, plus townhomes.',
          'Scholls Ferry Road connects to Highway 217 and Beaverton.'),
         ('Metzger &amp; Washington Square',
          'On Tigard\'s north side, Metzger has tall pines and maples shading its streets, with Washington Square, one of the largest shopping centers in Oregon, just to the west.',
          'Washington Square\'s stores and restaurants, plus everyday shopping along Greenburg Road and Hall Boulevard.',
          'Metzger Park, and musicals from the Broadway Rose Theatre Company in Tigard.',
          'Mid-century ranches, Craftsman-style homes and newer infill, plus condos and townhomes near the mall.',
          'WES commuter rail at Washington Square, quick access to Highway 217 and I-5, and about 15 to 20 minutes to downtown Portland off-peak.'),
         ('Cook Park &amp; South Tigard',
          'South Tigard stretches down to the Tualatin River and Cook Park, one of the area\'s favorite riverfront parks, with Bridgeport Village a short drive east.',
          'Restaurants and shopping along Durham Road and at Bridgeport Village.',
          'Riverside trails, sports fields and picnic shelters at Cook Park on the Tualatin River.',
          'Ranches and two-story homes from the 1970s through the 1990s, and some newer subdivisions.',
          'Close to I-5 and Highway 217 via Durham Road and 72nd Avenue.')],
        [ADDR, '<strong>Look next door, too.</strong> ' + O('/Living-in-Beaverton', 'Beaverton') + ', ' + O('/Living-in-Lake-Oswego', 'Lake Oswego') + ' and ' + O('/Beaverton-Hillsboro-Neighborhoods', 'the Beaverton &amp; Hillsboro neighborhoods') + ' are all close by.'],
        'On Bull Mountain, the view can change a lot from one street to the next, and so can the slope of the lot. I\'ll check both, plus the drive down the hill at rush hour, before we write an offer.',
        'Want a tour of Tigard neighborhoods?')

def west_linn():
    return std('West Linn', '/WEST-LINN', '/Living-in-West-Linn', 'WEST LINN NEIGHBORHOOD GUIDE', 'West Linn Neighborhoods: A Local\'s Guide',
        'A historic main street, two rivers and wooded hillsides, neighborhood by neighborhood',
        'What is each part of West Linn really like? Set between the Willamette and Tualatin rivers, the city is known for its hills, trees and river views, with a historic main street at its heart. Here\'s how its main areas differ.',
        'West Linn sits about 20 minutes south of downtown Portland, across the Willamette from Oregon City. Highway 43 (Willamette Drive) runs along the river on the east side, I-205 crosses the south side, and the neighborhoods climb the hills in between.',
        'Park in Historic Willamette and stroll Willamette Falls Drive, walk down to Willamette Park where the two rivers meet, then drive Highway 43 north through Bolton and Robinwood and loop back up through Rosemont. Look at the homes on the side streets along the way.',
        [
         ('Historic Willamette',
          'Historic Willamette is West Linn\'s old town, with a lively main street along Willamette Falls Drive and a National Register residential historic district of early 1900s homes just behind it. A self-guided walking tour passes dozens of historic houses.',
          'Restaurants, cafes, boutiques, antiques and gift shops along Willamette Falls Drive.',
          'The West Linn ' + E('https://westlinnoregon.gov/oldtimefair', 'Old Time Fair') + ' each July, a three-day festival at Willamette Park with a parade, rides, a classic car and boat show and live music, plus summer days where the Tualatin meets the Willamette.',
          'Craftsman bungalows and early 1900s homes in the historic district, mid-century homes and newer construction nearby.',
          'Quick access to I-205; about 20 to 25 minutes to downtown Portland off-peak.'),
         ('Bolton &amp; Robinwood',
          'Bolton and Robinwood line the Willamette along Highway 43 on West Linn\'s north and east side, with river views, mature trees and easy access to Lake Oswego and Portland.',
          'Neighborhood restaurants and shops along Willamette Drive, with downtown Lake Oswego a short drive north.',
          'Trails down to the river at Mary S. Young Park, plus Robinwood Park and the riverfront boat ramp at Cedaroak.',
          'Bungalows and mid-century ranches, river-view homes and some newer custom builds.',
          'Highway 43 north to Lake Oswego and Portland, and TriMet buses along Willamette Drive.'),
         ('Rosemont Summit, Hidden Springs &amp; Marylhurst',
          'The hilltop neighborhoods along Rosemont Road and Hidden Springs Road have forested streets, parks and trails, and some homes enjoy mountain views.',
          'Shopping and dining in Historic Willamette, Lake Oswego and along Highway 43.',
          'Neighborhood parks and trails, including Sahallie Illahie Park.',
          'Two-story homes from the 1970s through the 2000s, and newer homes with views.',
          'Rosemont Road and Highway 43 connect north to Lake Oswego and Portland; I-205 is a short drive south.'),
         ('Pete\'s Mountain &amp; Stafford Edge',
          'South of the Tualatin River, Pete\'s Mountain and the Stafford area open up into rolling hills, larger lots and acreage, with West Linn addresses and a more rural setting.',
          'Shopping and dining in West Linn, Tualatin and Lake Oswego.',
          'Country drives past farms and vineyards, and nearby golf.',
          'Custom homes on larger lots, acreage and some equestrian properties.',
          'Stafford Road and I-205 connect to I-5; a longer drive than other parts of West Linn, so test your commute.')],
        [ADDR + ' Much of Pete\'s Mountain is in unincorporated Clackamas County.', '<strong>Look next door, too.</strong> ' + O('/Lake-Oswego-Neighborhoods', 'Lake Oswego') + ' and ' + O('/Living-in-Oregon-City', 'Oregon City') + ' are just across the line or the river.'],
        'West Linn\'s hills are part of its beauty, and they also mean slopes, drainage and views vary from lot to lot. I\'ll walk the whole property with you, not just the rooms.',
        'Want a tour of West Linn neighborhoods?')

def happy_valley():
    return std('Happy Valley', '/Happy-Valley', '/Living-in-Happy-Valley', 'HAPPY VALLEY NEIGHBORHOOD GUIDE', 'Happy Valley Neighborhoods: A Local\'s Guide',
        'Nature parks, Mount Hood views and newer neighborhoods, area by area',
        'Where in Happy Valley should you look? One of Portland Metro\'s fastest-growing cities sits among forested buttes on the southeast side, with nature parks, views of Mount Hood and mostly newer neighborhoods. Here\'s how its main areas compare.',
        'Happy Valley sits about 20 to 25 minutes southeast of downtown Portland, just east of I-205 and Clackamas Town Center. Mount Scott and Scouters Mountain rise on its north side, and Highway 212/224 runs along its south.',
        'Start at Happy Valley Park and the Village Green, drive up to Scouters Mountain for the Mount Hood view, head east through Pleasant Valley and Rock Creek, and finish near Clackamas Town Center and Mount Talbert. Look at the homes on the side streets along the way.',
        [
         ('Central Happy Valley &amp; Happy Valley Park',
          'Central Happy Valley centers on Happy Valley Park, the library and the Village Green, the city\'s main gathering places.',
          'Restaurants, coffee and shopping in the Happy Valley Town Center area along Sunnyside Road.',
          'Happy Valley Park\'s wetland boardwalk, all-abilities playground, skatepark and splash pad, free summer concerts in the park, and library concerts at Village Green Park.',
          'Two-story homes from the 1990s onward, plus newer townhomes.',
          'Sunnyside Road connects to I-205 and Clackamas Town Center.'),
         ('Scouters Mountain &amp; Eagle Landing',
          'Scouters Mountain is a forested hill on the city\'s north side, with newer neighborhoods and some of the area\'s best views of Mount Hood.',
          'Shopping and dining along Sunnyside Road and in the Town Center area.',
          E('https://www.oregonmetro.gov/parks/scouters-mountain-nature-park', 'Scouters Mountain Nature Park') + ' for the Mount Hood view, and Eagle Landing\'s 27-hole par-3 golf course and 36-hole mini golf.',
          'Newer construction, including two-story homes and townhomes, many with views.',
          'Winding roads down to Sunnyside Road and I-205.'),
         ('Rock Creek &amp; Pleasant Valley',
          'On Happy Valley\'s east side, Rock Creek and Pleasant Valley are newer planned areas with parks, trails and open space.',
          'Everyday shopping and restaurants along Sunnyside Road and Highway 212.',
          'Hidden Falls Nature Park and Hood View Park, and the Pickathon music festival each summer at Pendarvis Farm.',
          'Newer single-family homes and townhomes.',
          'Highway 212/224 and 172nd Avenue connect to I-205.'),
         ('Sunnyside &amp; Clackamas Town Center',
          'The west side of Happy Valley borders Clackamas Town Center, one of the region\'s biggest shopping centers, with light rail and nature right next door.',
          'Clackamas Town Center\'s stores, restaurants and movie theater, and the shops along Sunnyside Road.',
          'The four-mile trail network at 224-acre ' + E('https://www.oregonmetro.gov/parks/mount-talbert-nature-park', 'Mount Talbert Nature Park') + '.',
          'Ranches and two-story homes from the 1970s onward, condos and townhomes.',
          'MAX Green Line at Clackamas Town Center and quick access to I-205.')],
        [ADDR, '<strong>Look next door, too.</strong> ' + O('/Living-in-Clackamas', 'Clackamas') + ', ' + O('/Gresham-Neighborhoods', 'Gresham') + ' and ' + O('/Living-in-Milwaukie', 'Milwaukie') + ' are all close by.'],
        'Much of Happy Valley is newer construction, and some neighborhoods have HOAs with their own rules and dues. I\'ll pull those documents early so there are no surprises.',
        'Want a tour of Happy Valley neighborhoods?')

def oregon_city():
    return std('Oregon City', '/Oregon-City', '/Living-in-Oregon-City', 'OREGON CITY NEIGHBORHOOD GUIDE', 'Oregon City Neighborhoods: A Local\'s Guide',
        'Oregon\'s first Main Street, historic bluffs and Willamette Falls, neighborhood by neighborhood',
        'What is it like to live in Oregon\'s oldest city? Oregon City was the first incorporated city west of the Rockies and the end of the Oregon Trail, and its neighborhoods step up from a revived Main Street on the river to historic bluffs and newer neighborhoods above. Here\'s how its main areas compare.',
        'Oregon City sits about 25 minutes south of downtown Portland where the Clackamas River meets the Willamette. It\'s built on terraces: downtown sits along the river, the historic McLoughlin district is on the bluff above, and newer neighborhoods spread across the hills to the east and south. I-205 and Highway 213 carry most commutes.',
        'Start on Main Street, ride the Municipal Elevator up to the McLoughlin Promenade, walk a few blocks of historic homes, then drive out to Canemah and up to Park Place. Look at the homes on the side streets along the way.',
        [
         ('Downtown &amp; Main Street',
          'Oregon City\'s Main Street is Oregon\'s very first, tucked between the Willamette River and basalt bluffs, and it has come back to life with restaurants, shops and a compact, walkable layout.',
          'Sit-down restaurants, a brewery with world-cuisine food carts, vintage and specialty shops along Main Street.',
          'The free ride up the 130-foot Municipal Elevator, one of only a handful of municipal elevators in the world, plus the historic Arch Bridge, the End of the Oregon Trail Interpretive Center and the Oregon City Farmers Market.',
          'Historic homes and condos near downtown, with apartments in newer buildings.',
          'I-205 and Highway 99E are minutes away; about 25 minutes to downtown Portland off-peak.'),
         ('McLoughlin District',
          'The McLoughlin neighborhood sits on the bluff above downtown, about 100 feet up, with the McLoughlin Promenade running along its edge and sweeping views of the river.',
          'An easy elevator ride down to Main Street\'s restaurants and shops, plus cafes along Seventh Street.',
          'The McLoughlin House, built in 1846 for the city\'s founder, the 1845 Ermatinger House, and walks along the Promenade.',
          'Some of Oregon\'s oldest homes, plus Victorians, Craftsman bungalows and mid-century homes.',
          'The elevator to downtown, and quick access to Highway 213 and I-205.'),
         ('Canemah',
          'Canemah, just south of downtown along the river, is one of Oregon City\'s historic districts, with older homes on winding streets above the Willamette.',
          'Downtown\'s restaurants and shops are a short drive north.',
          'Spring wildflowers, including camas and white larkspur, and river views at Canemah Bluff Nature Park.',
          'Historic homes from the late 1800s and early 1900s, plus some newer homes with river views.',
          'Highway 99E north to downtown and I-205.'),
         ('Park Place, Hilltop &amp; South End',
          'The upper neighborhoods of Oregon City spread across the hills east and south of downtown, with newer subdivisions, parks and Clackamas Community College.',
          'Shopping centers and restaurants along Highway 213, Molalla Avenue and Beavercreek Road.',
          'Sports and events at Clackamas Community College, and Clackamette Park, where the Clackamas meets the Willamette, a short drive away.',
          'Mid-century homes, two-story homes from the 1990s onward and new construction.',
          'Highway 213 and I-205; a longer drive to Portland than downtown, so test your commute.')],
        [ADDR, '<strong>Look next door, too.</strong> ' + O('/West-Linn-Neighborhoods', 'West Linn') + ' is just across the river, and ' + O('/Living-in-Happy-Valley', 'Happy Valley') + ' and ' + O('/Living-in-Clackamas', 'Clackamas') + ' are a short drive north.'],
        'Oregon City has some of the oldest homes in the state. They\'re full of character, and I\'ll make sure we have the right inspectors look at each one so you know exactly what you\'re buying.',
        'Want a tour of Oregon City neighborhoods?')

def milwaukie():
    return std('Milwaukie', '/Milwaukie', '/Living-in-Milwaukie', 'MILWAUKIE NEIGHBORHOOD GUIDE', 'Milwaukie Neighborhoods: A Local\'s Guide',
        'A riverfront downtown, light rail and trails, neighborhood by neighborhood',
        'Which part of Milwaukie fits you best? Just south of Portland on the Willamette, Milwaukie pairs a riverfront downtown and a beloved Sunday market with light rail, trails and established neighborhoods. Here\'s how its main areas compare.',
        'Milwaukie sits right on Portland\'s southern border, about 15 minutes from downtown Portland. McLoughlin Boulevard (99E) runs along the river, Highway 224 crosses the city toward I-205, and the MAX Orange Line connects downtown Milwaukie to Portland.',
        'Start on Main Street in downtown Milwaukie, walk down to Milwaukie Bay Park, then drive through Island Station, up to Ardenwald along Johnson Creek and out along Lake Road. Look at the homes on the side streets along the way.',
        [
         ('Historic Milwaukie &amp; Downtown',
          'Downtown Milwaukie centers on Main Street alongside the Willamette, with City Hall, the library and a growing mix of restaurants and shops, and a riverfront park right across the boulevard.',
          'Cafes, a tea house, a chocolate shop, restaurants and the Milwaukie Station food cart pod.',
          'The ' + E('https://www.milwaukiefarmersmarket.com/', 'Milwaukie Farmers Market') + ' on Sundays from May through October with 75-plus vendors, First Friday on Main Street, and the Winter Solstice and Christmas Ships gathering at Milwaukie Bay Park each December.',
          'Early 1900s homes, bungalows and mid-century houses, plus new apartments downtown.',
          'MAX Orange Line at Milwaukie/Main Street; about 15 minutes to downtown Portland by car or train.'),
         ('Island Station',
          'Island Station sits right between Kellogg Lake and the Willamette, just south of downtown, with water on two sides and easy access to trails and transit.',
          'Downtown Milwaukie is a short walk north.',
          'Elk Rock Island, a natural area in the Willamette, and walks along the Trolley Trail.',
          'Mid-century ranches, older bungalows and some river-view homes.',
          'Close to McLoughlin Boulevard, the MAX Orange Line and the Trolley Trail.'),
         ('Ardenwald &amp; Johnson Creek',
          'Ardenwald, on Milwaukie\'s north side along Johnson Creek, has tree-lined streets and sits right next to Portland\'s Sellwood and Westmoreland neighborhoods.',
          'Shopping and dining in Sellwood and Westmoreland, a few minutes north.',
          'Ardenwald Park and quick access to the Springwater Corridor trail.',
          'Bungalows, Cape Cods and mid-century homes.',
          'Close to the MAX Orange Line at SE Tacoma/Johnson Creek and McLoughlin Boulevard.'),
         ('Lake Road, Lewelling &amp; Hector Campbell',
          'Milwaukie\'s central and east-side neighborhoods are established, convenient areas between downtown and I-205, with parks and trails close by.',
          'Everyday shopping and restaurants along King Road, Harmony Road and Highway 224.',
          'North Clackamas Park and the Trolley Trail, a multi-use path running south toward Gladstone.',
          'Mid-century ranches and split-levels, and some newer infill.',
          'Highway 224 to I-205 and McLoughlin Boulevard.')],
        [ADDR, '<strong>Look next door, too.</strong> ' + O('/Portland-Neighborhoods', 'Sellwood and Westmoreland') + ' are just north, and ' + O('/Oregon-City-Neighborhoods', 'Oregon City') + ' is a short drive south.'],
        'Being near the MAX Orange Line or the Trolley Trail can make daily life a lot easier in Milwaukie. If that matters to you, I\'ll map the walk from each home, not just the straight-line distance.',
        'Want a tour of Milwaukie neighborhoods?')

PAGES = {
    'Vancouver-Neighborhoods': dict(fn=vancouver, name='Vancouver Neighborhoods', header='Vancouver, WA Neighborhoods: A Local\'s Guide',
        title='Vancouver, WA Neighborhoods Guide | Homes, Parks & Dining',
        desc='A local Realtor\'s guide to Vancouver, WA neighborhoods: downtown, the waterfront, Uptown Village, Felida, Salmon Creek and East Vancouver.',
        kw='Vancouver WA neighborhoods, best neighborhoods Vancouver Washington, living in Vancouver WA, Vancouver WA homes for sale, Felida, Salmon Creek, Fishers Landing',
        og='Vancouver, WA Neighborhoods: A Local\'s Guide', ogd='Food, events, home styles and commutes in Vancouver\'s favorite neighborhoods.'),
    'Camas-Neighborhoods': dict(fn=camas, name='Camas Neighborhoods', header='Camas, WA Neighborhoods: A Local\'s Guide',
        title='Camas, WA Neighborhoods Guide | Homes, Lakes & Downtown',
        desc='A local Realtor\'s guide to Camas, WA neighborhoods: Downtown Camas, Prune Hill, Lacamas Lake, Grass Valley, the North Shore and Fern Prairie.',
        kw='Camas WA neighborhoods, living in Camas Washington, Camas homes for sale, Prune Hill, Lacamas Shores, Grass Valley Camas, Downtown Camas',
        og='Camas, WA Neighborhoods: A Local\'s Guide', ogd='Downtown, lake trails, hillside views and home styles across Camas.'),
    'Beaverton-Hillsboro-Neighborhoods': dict(fn=bvhb, name='Beaverton Hillsboro Neighborhoods', header='Beaverton & Hillsboro Neighborhoods: A Local\'s Guide',
        title='Beaverton & Hillsboro Neighborhoods Guide | Homes & Dining',
        desc='A local Realtor\'s guide to Beaverton and Hillsboro neighborhoods: Old Town Beaverton, Murrayhill, Bethany, Orenco Station, Tanasbourne and downtown Hillsboro.',
        kw='Beaverton neighborhoods, Hillsboro neighborhoods, living in Beaverton Oregon, Orenco Station homes, Bethany Oregon, Hillsboro homes for sale',
        og='Beaverton & Hillsboro Neighborhoods: A Local\'s Guide', ogd='Restaurant rows, the Reser, MAX villages and summer markets on the west side.'),
    'Lake-Oswego-Neighborhoods': dict(fn=lake_oswego, name='Lake Oswego Neighborhoods', header='Lake Oswego Neighborhoods: A Local\'s Guide',
        title='Lake Oswego Neighborhoods Guide | Homes, Lake & Downtown',
        desc='A local Realtor\'s guide to Lake Oswego neighborhoods: downtown and First Addition, Old Town, Lake Grove, Palisades and Westlake, plus lake access.',
        kw='Lake Oswego neighborhoods, living in Lake Oswego, Lake Oswego homes for sale, First Addition, Lake Grove, Palisades Lake Oswego, lake easement',
        og='Lake Oswego Neighborhoods: A Local\'s Guide', ogd='Lakefront parks, a walkable downtown and wooded hillside streets.'),
    'Gresham-Neighborhoods': dict(fn=gresham, name='Gresham Neighborhoods', header='Gresham Neighborhoods: A Local\'s Guide',
        title='Gresham Neighborhoods Guide | Homes, Trails & Downtown',
        desc='A local Realtor\'s guide to Gresham neighborhoods: Historic Downtown, the Civic Neighborhood, Gresham Butte, Pleasant Valley and Northeast Gresham.',
        kw='Gresham neighborhoods, living in Gresham Oregon, Gresham homes for sale, Historic Downtown Gresham, Persimmon, Pleasant Valley Gresham',
        og='Gresham Neighborhoods: A Local\'s Guide', ogd='A historic Main Avenue, forested buttes, trails and the gateway to Mount Hood.'),
    'Tigard-Neighborhoods': dict(fn=tigard, name='Tigard Neighborhoods', header='Tigard Neighborhoods: A Local\'s Guide',
        title='Tigard Neighborhoods Guide | Homes, Parks & Main Street',
        desc='A local Realtor\'s guide to Tigard neighborhoods: Downtown Tigard, Bull Mountain, Summerlake, Metzger and Washington Square, and Cook Park.',
        kw='Tigard neighborhoods, living in Tigard Oregon, Tigard homes for sale, Bull Mountain homes, Summerlake, Metzger, Downtown Tigard',
        og='Tigard Neighborhoods: A Local\'s Guide', ogd='Main Street, Bull Mountain views, lakes and a riverfront park across Tigard.'),
    'West-Linn-Neighborhoods': dict(fn=west_linn, name='West Linn Neighborhoods', header='West Linn Neighborhoods: A Local\'s Guide',
        title='West Linn Neighborhoods Guide | Homes, Rivers & Main Street',
        desc='A local Realtor\'s guide to West Linn neighborhoods: Historic Willamette, Bolton and Robinwood, Rosemont Summit, Hidden Springs and Pete\'s Mountain.',
        kw='West Linn neighborhoods, living in West Linn Oregon, West Linn homes for sale, Historic Willamette, Robinwood, Rosemont Summit, Pete\'s Mountain',
        og='West Linn Neighborhoods: A Local\'s Guide', ogd='A historic main street, two rivers and wooded hillsides across West Linn.'),
    'Happy-Valley-Neighborhoods': dict(fn=happy_valley, name='Happy Valley Neighborhoods', header='Happy Valley Neighborhoods: A Local\'s Guide',
        title='Happy Valley Neighborhoods Guide | Homes, Parks & Views',
        desc='A local Realtor\'s guide to Happy Valley, OR neighborhoods: central Happy Valley, Scouters Mountain, Rock Creek, Pleasant Valley and Sunnyside.',
        kw='Happy Valley neighborhoods, living in Happy Valley Oregon, Happy Valley homes for sale, Scouters Mountain, Rock Creek Happy Valley, Pleasant Valley',
        og='Happy Valley Neighborhoods: A Local\'s Guide', ogd='Nature parks, Mount Hood views and newer neighborhoods across Happy Valley.'),
    'Oregon-City-Neighborhoods': dict(fn=oregon_city, name='Oregon City Neighborhoods', header='Oregon City Neighborhoods: A Local\'s Guide',
        title='Oregon City Neighborhoods Guide | Historic Homes & Main St',
        desc='A local Realtor\'s guide to Oregon City neighborhoods: downtown and Main Street, the McLoughlin District, Canemah and Park Place.',
        kw='Oregon City neighborhoods, living in Oregon City, Oregon City homes for sale, McLoughlin district, Canemah, historic homes Oregon City',
        og='Oregon City Neighborhoods: A Local\'s Guide', ogd='Oregon\'s first Main Street, historic bluffs and Willamette Falls.'),
    'Milwaukie-Neighborhoods': dict(fn=milwaukie, name='Milwaukie Neighborhoods', header='Milwaukie Neighborhoods: A Local\'s Guide',
        title='Milwaukie Neighborhoods Guide | Homes, Trails & Downtown',
        desc='A local Realtor\'s guide to Milwaukie, OR neighborhoods: Historic Milwaukie and downtown, Island Station, Ardenwald and Lake Road.',
        kw='Milwaukie neighborhoods, living in Milwaukie Oregon, Milwaukie homes for sale, Historic Milwaukie, Island Station, Ardenwald',
        og='Milwaukie Neighborhoods: A Local\'s Guide', ogd='A riverfront downtown, light rail and trails across Milwaukie.'),
}

if __name__ == '__main__':
    os.makedirs('pages/extra', exist_ok=True)
    mp = 'pages/extra/meta.json'
    meta = json.load(open(mp)) if os.path.exists(mp) else {}
    for slug, p in PAGES.items():
        open(f'pages/extra/{slug}.html', 'w').write(p['fn']())
        meta[slug] = {k: v for k, v in p.items() if k != 'fn'}
    json.dump(meta, open(mp, 'w'), indent=1)
    print('built', list(PAGES))
