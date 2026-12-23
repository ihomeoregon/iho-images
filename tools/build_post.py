"""Build I Home Oregon blog post HTML from a simple spec.

Usage (from repo root): python3 -I tools/build_post.py <spec.py> <commit-for-hero>
The spec file defines: SLUG, OUT, HERO_ALT, TITLE, EYEBROW, DATELINE, LEAD, BODY,
KEEP (list of (url, text)), CTA_HEAD.
"""
import runpy
import sys

LINK = 'style="color: #1b2a44; font-weight: bold;"'


def tip(text):
    return ('<div style="background: #f7f4ec; border-left: 4px solid #FCB408; border-radius: 8px; '
            'padding: 16px 20px; margin: 22px 0;"><p style="margin: 0;"><strong style="color: #1b2a44;">'
            "Matthew's tip:</strong> " + text + '</p></div>')


def h2(text):
    return f'<h2 style="font-size: 25px; margin: 30px 0 8px;"><span style="color: #1b2a44;">{text}</span></h2>'


def ext(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener" {LINK}>{text}</a>'


def own(path, text):
    return f'<a href="https://www.ihomeoregon.com{path}" {LINK}>{text}</a>'


def build(spec, commit):
    s = spec
    hero = (f'<p style="margin: 0 0 20px;"><img src="https://cdn.jsdelivr.net/gh/ihomeoregon/iho-images@{commit}/blog/{s["SLUG"]}/header.jpg" '
            f'alt="{s["HERO_ALT"]}" style="width: 100%; height: auto; border-radius: 10px;" /></p>')
    keep = ''.join(f'<li><a href="{u}" {LINK}>{t}</a></li>' for u, t in s['KEEP'])
    parts = [
        '<style>.site-interior-template-image-header{display:none !important;}</style>',
        hero,
        '<div style="max-width: 820px; margin: 0 auto; padding: 0 16px 30px; line-height: 1.75; font-size: 17px; color: #333;">',
        f'<h2 style="text-align: center; font-size: 34px; line-height: 1.25; margin: 6px 0 12px;"><span style="color: #1b2a44;">{s["TITLE"]}</span></h2>',
        f'<p style="text-align: center; color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 14px; margin: 0 0 6px;">{s["EYEBROW"]}</p>',
        f'<p style="text-align: center; color: #666; font-size: 14px; margin: 0 0 14px;">{s["DATELINE"]}</p>',
        f'<p style="text-align: center; font-size: 19px; margin: 0 0 24px;">{s["LEAD"]}</p>',
        s['BODY'],
        f'<div style="border-top: 2px solid #FCB408; margin: 30px 0 0; padding-top: 14px;"><p style="color: #b98500; font-weight: bold; letter-spacing: 1.5px; font-size: 13px; margin: 0 0 8px;">KEEP READING</p><ul style="margin: 0;">{keep}</ul></div>',
        f'<div style="background: #1b2a44; border-radius: 12px; padding: 26px 20px; margin: 34px 0 10px; text-align: center;"><h2 style="font-size: 24px; margin: 0 0 8px;"><span style="color: #ffffff;">{s["CTA_HEAD"]}</span></h2><p style="color: #FCB408; font-weight: bold; letter-spacing: 1.5px; font-size: 14px; margin: 0 0 14px;">TEXTING IS THE FASTEST WAY TO REACH ME</p><p style="margin: 0 0 10px;"><a href="sms:+19712852718" style="display: inline-block; background: #FCB408; color: #1b2a44; font-weight: bold; font-size: 18px; padding: 14px 32px; border-radius: 6px; text-decoration: none; margin: 6px;">Text Matthew</a> <a href="tel:+19712852718" style="display: inline-block; background: #1b2a44; color: #ffffff; font-weight: bold; font-size: 18px; padding: 12px 30px; border-radius: 6px; border: 2px solid #FCB408; text-decoration: none; margin: 6px;">Call 971-285-2718</a></p><p style="color: #ffffff; font-style: italic; font-size: 15px; margin: 0;">Friendly answers, no pressure.</p></div>',
        '<p style="text-align: center; font-size: 16px; margin: 18px 0 0;"><strong>Matthew McCarthy</strong><br /><strong>Oregon:</strong> Principal Broker | <strong>Washington:</strong> Broker<br /><span style="font-size: 14px; color: #666;">Certified Negotiation Expert (CNE) &middot; Diamond Masters Circle Qualifier</span></p>',
        f'<p style="text-align: center; font-size: 15px; margin: 14px 0 0;">{own("/Client-Reviews", "Read client reviews")} &nbsp;&middot;&nbsp; {own("/Blog", "&larr; More articles on the blog")}</p>',
        '</div>',
    ]
    return '\n'.join(parts) + '\n'


if __name__ == '__main__':
    spec = runpy.run_path(sys.argv[1], init_globals={'tip': tip, 'h2': h2, 'ext': ext, 'own': own})
    html = build(spec, sys.argv[2])
    open(spec['OUT'], 'w').write(html)
    print(spec['OUT'], len(html))
