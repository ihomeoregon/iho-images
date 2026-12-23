import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from social_content import POSTS
C = '6482630'
SIGN = "Matthew McCarthy | 📱 971-285-2718\nPrincipal Broker, I Home Oregon Real Estate\n* in association with Oregon First, Realtors\nBroker, Washington First Properties"
NUM = ['1️⃣','2️⃣','3️⃣','4️⃣','5️⃣']

CAP = {
 '2027-02': dict(hook="Remodeling with your partner? Here's how to come out the other side with a beautiful home and your relationship intact. 🛠️❤️",
   save="Save this before you pick your first paint chip, and send it to your favorite remodel partner.", q="Who has the final say on design in your house? 👇",
   tags="#PortlandMetro #SWWashington #HomeRemodel #RenovationTips #CouplesGoals #KitchenRemodel #PNWHomes #IHomeOregon",
   tt="How to remodel together without the fights 🛠️❤️ 5 rules for couples. Full guide on my blog (link in bio).", ttags="#HomeRemodel #CouplesGoals #PortlandMetro #RenovationTips",
   gbp="Planning a remodel with your partner? My new guide shares 5 ways couples in Portland Metro & SW Washington can keep the budget, the decisions and the relationship on track, plus how to check contractor licenses and permits. Read it here: "),
 '2027-03': dict(hook="The strongest offer isn't always the highest price. Here's how to write one sellers say yes to this spring. 🏡✍️",
   save="Save this for when you find \"the one,\" and share it with a friend who's house hunting.", q="Buyers, what's been the hardest part of your search so far? 👇",
   tags="#PortlandMetro #SWWashington #HomeBuyingTips #FirstTimeHomeBuyer #RealEstateTips #VancouverWA #PortlandRealEstate #IHomeOregon",
   tt="How to write a winning offer this spring 🏡 5 steps that make sellers say yes. Full playbook on my blog (link in bio).", ttags="#HomeBuyingTips #PortlandMetro #RealEstateTips #FirstTimeHomeBuyer",
   gbp="Buying this spring? My new guide explains how to write a winning offer in Portland Metro & SW Washington: pre-approval, pricing, smart terms, inspections and what to know about your buyer agreement. Read it here: "),
 '2027-04': dict(hook="Our wet winter leaves its mark. Here's your Pacific Northwest spring home refresh, one easy step at a time. 🌷🏡",
   save="Save this for your next free weekend, and share it with a neighbor.", q="What's first on your spring to-do list? 👇",
   tags="#PortlandMetro #SWWashington #SpringCleaning #HomeMaintenance #PNWLiving #HomeownerTips #ClarkCounty #IHomeOregon",
   tt="Your PNW spring home refresh checklist 🌷 5 steps after a wet winter. Full checklist with free local resources on my blog (link in bio).", ttags="#SpringCleaning #HomeMaintenance #PortlandMetro #PNWLiving",
   gbp="Spring is here! My new Pacific Northwest home refresh checklist covers roof and moss care, crawl space checks, decluttering and free hazardous waste disposal in Portland Metro and Clark County. Read it here: "),
 '2027-05': dict(hook="Ready for your next home but not sure whether to buy or sell first? Here's how to move up without the stress. 📦🏡",
   save="Save this while you plan, and share it with a friend thinking about moving up.", q="Would you rather sell first or buy first? 👇",
   tags="#PortlandMetro #SWWashington #MoveUpBuyer #SellingYourHome #HomeBuyingTips #RealEstateTips #VancouverWA #IHomeOregon",
   tt="Buy first or sell first? 📦🏡 Your options for moving up, explained. Full guide on my blog (link in bio).", ttags="#MoveUpBuyer #RealEstateTips #PortlandMetro #SellingYourHome",
   gbp="Thinking about moving up? My new guide compares selling first, buying first and contingent offers, with the questions to ask before you decide, for homeowners in Portland Metro & SW Washington. Read it here: "),
 '2027-06': dict(hook="Happy Pride Month! 🏳️‍🌈 Do you know your housing rights? Here's where LGBTQ+ protections stand in Oregon and Washington right now.",
   save="Save this and share it with someone who should know their rights.", q="Questions about buying, selling or renting? My door is always open. 👇",
   tags="#PrideMonth #LGBTQ #FairHousing #PortlandMetro #SWWashington #KnowYourRights #LGBTQHomebuyer #IHomeOregon",
   tt="Happy Pride! 🏳️‍🌈 Your LGBTQ+ fair housing rights in Oregon & Washington, explained. Full guide on my blog (link in bio).", ttags="#PrideMonth #FairHousing #LGBTQ #PortlandMetro",
   gbp=None),
 '2027-07': dict(hook="Buyers fall in love from the very first photo. Here's how to stage your home yourself, without a big budget. ✨🛋️",
   save="Save this for listing prep, and share it with a friend getting ready to sell.", q="What's the hardest room in your house to stage? 👇",
   tags="#PortlandMetro #SWWashington #HomeStaging #SellingYourHome #DIYStaging #CurbAppeal #RealEstateTips #IHomeOregon",
   tt="DIY home staging that helps buyers fall in love ✨ 5 steps, small budget. Full guide on my blog (link in bio).", ttags="#HomeStaging #SellingYourHome #PortlandMetro #DIYStaging",
   gbp="Getting ready to sell? My new DIY home staging guide shows how to declutter, light, arrange and refresh your home so buyers fall in love from the first photo. Read it here: "),
 '2027-08': dict(hook="Not every repair is worth it before you sell. Here's where to spend, and where to save. 🔧🏡",
   save="Save this before you call a contractor, and share it with a friend getting ready to list.", q="What repair are you wondering about? Ask me below 👇",
   tags="#PortlandMetro #SWWashington #SellingYourHome #HomeRepairs #RealEstateTips #HomeInspection #VancouverWA #IHomeOregon",
   tt="Which repairs actually matter before you sell? 🔧 Spend smart, skip the rest. Full guide on my blog (link in bio).", ttags="#SellingYourHome #HomeRepairs #PortlandMetro #RealEstateTips",
   gbp="Selling soon? My new guide covers which repairs matter most before you list in Portland Metro & SW Washington, from safety items and sewer lines to low-cost cosmetic fixes and disclosures. Read it here: "),
 '2027-09': dict(hook="Thinking about your first home? These 7 things will save you money, stress and a few surprises. 🔑🏡",
   save="Save this for your home search, and share it with a friend who's ready to stop renting.", q="First-time buyers, what's your biggest question? 👇",
   tags="#PortlandMetro #SWWashington #FirstTimeHomeBuyer #HomeBuyingTips #DownPaymentAssistance #VancouverWA #RealEstateTips #IHomeOregon",
   tt="7 things every first-time homebuyer should know 🔑 Including down payment help in OR & WA. Full guide on my blog (link in bio).", ttags="#FirstTimeHomeBuyer #HomeBuyingTips #PortlandMetro #DownPaymentAssistance",
   gbp="Buying your first home? My new guide covers budgets, low down payment options, down payment help in Oregon and Washington, Oregon's first-time buyer savings accounts and more. Read it here: "),
 '2027-10': dict(hook="Fall is the coziest season in the Pacific Northwest. 🍁 Here are my favorite outings, plus a quick checklist to get your home ready for the rain.",
   save="Save this for your next fall weekend, and tag who you're going with.", q="Where's your favorite fall spot? 👇",
   tags="#PortlandMetro #SWWashington #FallInThePNW #PNWLiving #HoodRiverFruitLoop #FallColors #HomeownerTips #IHomeOregon",
   tt="Fall in the PNW 🍁 Cozy outings + a quick home checklist before the rain. Full guide on my blog (link in bio).", ttags="#FallInThePNW #PNWLiving #PortlandMetro #FallColors", gbp=None),
 '2027-11': dict(hook="Thanksgiving at home, Pacific Northwest style. 🦃🍂 Traditions old and new, plus tips to make hosting easier.",
   save="Save this for your Thanksgiving prep, and share it with this year's host.", q="What's one tradition your family can't skip? 👇",
   tags="#PortlandMetro #SWWashington #Thanksgiving #ThanksgivingTraditions #PNWLiving #Hosting #GiveBack #IHomeOregon",
   tt="Thanksgiving at home, PNW style 🦃 Traditions old and new + easy hosting tips. Full post on my blog (link in bio).", ttags="#Thanksgiving #PNWLiving #PortlandMetro #ThanksgivingTraditions", gbp=None),
 '2027-12': dict(hook="This season, let's take care of each other. ❤️ Here are local ways to give back across Portland Metro & SW Washington.",
   save="Save this and share it with someone looking for a way to help.", q="How does your family give back this time of year? 👇",
   tags="#PortlandMetro #SWWashington #GivingBack #Volunteer #Community #HolidaySeason #ShopLocal #IHomeOregon",
   tt="Local ways to give back this season ❤️ Portland Metro & SW Washington. Full post with links on my blog (link in bio).", ttags="#GivingBack #Volunteer #PortlandMetro #Community", gbp=None),
}

def media(slug, n=7): return [f'https://cdn.jsdelivr.net/gh/ihomeoregon/iho-images@{C}/blog/{slug}/carousel-{i:02d}.jpg' for i in range(1, n + 1)]

out = []
for p in POSTS:
    c = CAP[p['month']]; d = p['date']
    lst = '\n'.join(f"{NUM[i]} {s[0]}" for i, s in enumerate(p['slides']))
    body = f"{c['hook']}\n\n{lst}\n\n{c['save']}"
    ig = f"{body} The full guide with every link is on my blog (link in bio).\n\n{c['q']}\n\n{SIGN}\n\n{c['tags']}"
    fb = f"{body} The full guide with every link is on my blog:\n{p['url']}\n\n{c['q']}\n\n{SIGN}"
    tt = f"{c['tt']}\n\n{c['ttags']}"
    base = lambda: dict(autoPublish=True, descendants=[], draft=False, firstCommentText='', hasNotReadNotes=False, mediaAltText=[], shortener=False, smartLinkData=None)
    pd = lambda t: {"dateTime": f"{d}T{t}", "timezone": "America/Los_Angeles"}
    items = []
    a = base(); a.update(text=ig, media=media(p['slug']), providers=[{"network": "instagram"}], publicationDate=pd('10:00:00'), instagramData={"type": "POST"}); items.append(('ig', '10:00', a))
    a = base(); a.update(text=fb, media=media(p['slug']), providers=[{"network": "facebook"}], publicationDate=pd('10:00:00'), facebookData={"type": "POST"}); items.append(('fb', '10:00', a))
    a = base(); a.update(text=tt, media=media(p['slug']), providers=[{"network": "tiktok"}], publicationDate=pd('10:00:00'), tiktokData={"privacyOption": "PUBLIC_TO_EVERYONE", "title": p['title'][:90], "autoAddMusic": True, "photoCoverIndex": 0, "commercialContentOwnBrand": False}); items.append(('tt', '10:00', a))
    if c['gbp']:
        a = base(); a.update(text=c['gbp'] + p['url'], media=[f'https://cdn.jsdelivr.net/gh/ihomeoregon/iho-images@{C}/blog/{p["slug"]}/header.jpg'], providers=[{"network": "gmb"}], publicationDate=pd('10:00:00'), gmbData={"type": "publication"}); items.append(('gmb', '10:00', a))
    st = [f'https://cdn.jsdelivr.net/gh/ihomeoregon/iho-images@{C}/blog/{p["slug"]}/story.jpg']
    a = base(); a.update(autoPublish=False, text='', media=st, providers=[{"network": "instagram"}], publicationDate=pd('10:15:00'), instagramData={"type": "STORY"}); items.append(('igs', '10:15', a))
    a = base(); a.update(autoPublish=False, text='', media=st, providers=[{"network": "facebook"}], publicationDate=pd('10:15:00'), facebookData={"type": "STORY"}); items.append(('fbs', '10:15', a))
    for k, t, a in items:
        for key in [x for x, v in a.items() if v is None]: del a[key]
        out.append(dict(key=f"{p['month']}-{k}", date=f"{d}T{t}:00-08:00" if p['month'] not in ('2027-04','2027-05','2027-06','2027-07','2027-08','2027-09','2027-10','2027-11') else f"{d}T{t}:00-07:00", info=json.dumps(a, ensure_ascii=False)))
json.dump(out, open('/home/claude/mc_payloads.json', 'w'), ensure_ascii=False)
print(len(out))
for o in out[:1]: print(o['date'], o['info'][:900])
