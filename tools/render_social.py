import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from social_content import POSTS

F = '/home/claude/fonts/'
NAVY = (27, 42, 68); GOLD = (252, 180, 8); WHITE = (255, 255, 255); SOFT = (220, 226, 236); MUTED = (190, 198, 212)
ROOT = os.path.join(os.path.dirname(__file__), '..', 'blog')

def pf(size, w=700):
    f = ImageFont.truetype(F + 'PlayfairDisplay%5Bwght%5D.ttf', size)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def lato(size, bold=False):
    return ImageFont.truetype(F + ('Lato-Bold.ttf' if bold else 'Lato-Regular.ttf'), size)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def bwrap(d, text, font, maxw):
    base = wrap(d, text, font, maxw); n = len(base)
    if n < 2 or len(base[-1].split()) > 1: return base
    w = maxw
    while w > maxw * 0.55:
        w -= 30; t = wrap(d, text, font, w)
        if len(t) > n: break
        if len(t[-1].split()) > 1: return t
    return base

def spaced(d, xy, text, font, fill, spacing=4, anchor_center=False):
    x, y = xy
    if anchor_center:
        total = sum(d.textlength(c, font=font) + spacing for c in text) - spacing
        x = x - total / 2
    for c in text:
        d.text((x, y), c, font=font, fill=fill); x += d.textlength(c, font=font) + spacing

def eyebrow(d, y, text):
    spaced(d, (96, y), text, lato(27, True), GOLD, 4)
    d.rectangle([96, y + 50, 246, y + 53], fill=GOLD)

def footer(d, swipe=True):
    d.line([96, 1210, 984, 1210], fill=(70, 86, 112), width=2)
    spaced(d, (96, 1238), 'MATTHEW MCCARTHY  ·  I HOME OREGON REAL ESTATE', lato(20), MUTED, 2.5)
    if swipe:
        f = lato(21, True); t = 'SWIPE →'
        spaced(d, (984 - d.textlength(t, font=f) - 14, 1238), t, f, GOLD, 2)

def cover(p, hdr):
    W, H = 1080, 1350
    bg = hdr.copy(); r = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * r) + 1, int(bg.height * r) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    img = Image.blend(bg.convert('RGB'), Image.new('RGB', (W, H), NAVY), 0.72)
    d = ImageDraw.Draw(img)
    eyebrow(d, 150, 'PORTLAND METRO & SW WASHINGTON')
    size = 104
    while True:
        f = pf(size); lines = bwrap(d, p['title'], f, 880)
        if len(lines) <= 5 or size < 70: break
        size -= 6
    lh = int(size * 1.04); y = 790 - len(lines) * lh // 2
    for l in lines: d.text((96, y), l, font=f, fill=WHITE); y += lh
    d.text((96, 1172), 'Save this for later →', font=lato(30), fill=WHITE)
    return img

def tip(p, i, s):
    img = Image.new('RGB', (1080, 1350), NAVY); d = ImageDraw.Draw(img)
    eyebrow(d, 120, f"{p['label']} {i} OF {len(p['slides'])}")
    f = pf(84); lines = bwrap(d, s[0], f, 880)
    if len(lines) > 4: f = pf(72); lines = bwrap(d, s[0], f, 880)
    y = 280
    for l in lines: d.text((96, y), l, font=f, fill=WHITE); y += int(f.size * 1.08)
    y = max(y + 90, 620); fb = lato(37)
    for l in wrap(d, s[1], fb, 860): d.text((96, y), l, font=fb, fill=SOFT); y += 58
    y += 60; d.rectangle([96, y, 246, y + 3], fill=GOLD); y += 38
    ft = lato(32, True)
    for l in wrap(d, s[2], ft, 860): d.text((96, y), l, font=ft, fill=GOLD); y += 46
    footer(d); return img

def closing(p):
    img = Image.new('RGB', (1080, 1350), NAVY); d = ImageDraw.Draw(img)
    eyebrow(d, 150, 'THANK YOU FOR READING')
    f = pf(104); y = 320
    lines = bwrap(d, p['close'], f, 880)
    if len(lines) > 3: f = pf(88); lines = bwrap(d, p['close'], f, 880)
    for l in lines: d.text((96, y), l, font=f, fill=WHITE); y += int(f.size * 1.12)
    y += 70
    d.text((96, y), p['guide'], font=lato(33), fill=SOFT); y += 50
    d.text((96, y), 'ihomeoregon.com/blog', font=pf(56), fill=GOLD); y += 120
    d.text((96, y), 'Questions? Text Matthew', font=lato(33), fill=SOFT); y += 50
    d.text((96, y), '971-285-2718', font=pf(50), fill=WHITE)
    d.line([96, 1210, 984, 1210], fill=(70, 86, 112), width=2)
    d.text((96, 1236), 'Matthew McCarthy | Principal Broker, I Home Oregon Real Estate', font=lato(23), fill=MUTED)
    return img

def story(p, hdr):
    W, H = 1080, 1920
    img = Image.new('RGB', (W, H), NAVY)
    top = hdr.copy(); r = 880 / top.height
    top = top.resize((int(top.width * r), 880), Image.LANCZOS)
    x0 = (top.width - W) // 2; top = top.crop((x0, 0, x0 + W, 880))
    img.paste(top, (0, 0))
    grad = Image.new('L', (W, 880), 0); gd = ImageDraw.Draw(grad)
    for yy in range(700, 880): gd.line([0, yy, W, yy], fill=int(255 * (yy - 700) / 180))
    img.paste(Image.new('RGB', (W, 880), NAVY), (0, 0), grad)
    d = ImageDraw.Draw(img)
    spaced(d, (W / 2, 930), 'NEW ON THE BLOG', lato(28, True), GOLD, 5, True)
    f = pf(70); lines = bwrap(d, p['title'], f, 900); y = 1000
    for l in lines: d.text((W / 2, y), l, font=f, fill=WHITE, anchor='ma'); y += 76
    y += 30; fs = lato(34)
    for l in wrap(d, p['story_sub'], fs, 900): d.text((W / 2, y), l, font=fs, fill=SOFT, anchor='ma'); y += 46
    d.text((W / 2, 1530), '↑', font=lato(52, True), fill=GOLD, anchor='ma')
    spaced(d, (W / 2, 1585), 'Tap the link to read', lato(32, True), GOLD, 2, True)
    spaced(d, (W / 2, 1640), 'Matthew McCarthy · I Home Oregon Real Estate', lato(22), MUTED, 1.5, True)
    return img

for p in POSTS:
    out = os.path.join(ROOT, p['slug']); hdr = Image.open(os.path.join(out, 'header.jpg')).convert('RGB')
    imgs = [cover(p, hdr)] + [tip(p, i + 1, s) for i, s in enumerate(p['slides'])] + [closing(p)]
    for n, im in enumerate(imgs, 1): im.save(os.path.join(out, f'carousel-{n:02d}.jpg'), quality=86)
    story(p, hdr).save(os.path.join(out, 'story.jpg'), quality=86)
    print('done', p['slug'])
