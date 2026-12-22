#!/usr/bin/env python3
"""Regenerates the shared header/footer of every public page from i18n/locales/*.json.
Never touches <main>. Run: python tools/build_shell.py   (then python tools/check_shell.py)"""
import re, json, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = 'https://app.delgraphyha.com'
CREATOR = 'https://creator.delgraphyha.com'
LANGS = [('fa', 'فارسی'), ('de', 'Deutsch'), ('en', 'English')]
CSS_V = '18'
loc = {l: json.load(open(f'{ROOT}/i18n/locales/{l}.json', encoding='utf-8')) for l, _ in LANGS}

def header(lang, page):
    t = loc[lang]
    nav = ''
    for key, href in [('home','index.html'),('music','music.html'),('stories','stories.html'),('order','order.html')]:
        cur = ' aria-current="page"' if page == href else ''
        nav += f'<a href="{href}"{cur}>{t["nav_"+key]}</a>'
    langs = ''.join(
        f'<a href="../{l}/{page}" lang="{l}" hreflang="{l}"{" aria-current=\"true\"" if l==lang else ""}>{n}</a>'
        for l, n in LANGS)
    sf_cur = ' aria-current="page"' if page == 'shorts-factory.html' else ''
    family = (f'<nav class="family" aria-label="{t["family_label"]}">'
              f'<a href="index.html" class="fam on" aria-current="true">{t["fam_site"]}</a>'
              f'<a href="shorts-factory.html" class="fam"{sf_cur}>{t["fam_about"]}</a>'
              f'<a href="{APP}/?lang={lang}" class="fam app" rel="noopener">{t["fam_app"]}</a>'
              f'<a href="{CREATOR}/{lang}/index.html" class="fam creator" rel="noopener">{t["fam_creator"]}</a></nav>')
    return (f'<header class="shell"><div class="top"><a class="brand" href="index.html" dir="ltr">'
            f'<img class="logo" src="/assets/logo-128.webp" width="128" height="128" alt=""><span>Delgraphyha<small>{t["tagline"]}</small></span></a>'
            f'<div class="languages" aria-label="{t["lang_label"]}">{langs}</div></div>{family}'
            f'<details class="menu"><summary>{t["menu"]}</summary><nav aria-label="{t["nav_label"]}">{nav}'
            f'<a href="{APP}/preise?lang={lang}">{t["nav_pricing"]}</a>'
            f'<a href="{CREATOR}/{lang}/index.html">{t["fam_creator"]}</a>'
            f'<a href="{APP}/anmelden?lang={lang}">{t["nav_login"]}</a></nav></details>'
            f'<nav class="main" aria-label="{t["nav_label"]}">{nav}'
            f'<a href="{APP}/preise?lang={lang}">{t["nav_pricing"]}</a>'
            f'<a class="cta" href="{APP}/anmelden?lang={lang}">{t["nav_login"]}</a></nav></header>')

def footer(lang):
    t = loc[lang]
    links = ''.join(f'<a href="{h}">{t["foot_"+k]}</a>' for k, h in [('privacy','privacy.html'),('terms','terms.html'),('contact','contact.html')])
    app = f'<a href="{APP}/impressum?lang={lang}">{t["foot_imprint"]}</a><a href="{APP}/agb?lang={lang}">{t["foot_agb"]}</a>'
    return (f'<footer><div class="footerlinks">{links}{app}</div>'
            f'<p>Delgraphyha · {t["foot_line"]}</p></footer>')

changed = 0
for lang, _ in LANGS:
    for f in sorted(glob.glob(f'{ROOT}/{lang}/*.html')):
        page = os.path.basename(f)
        s = open(f, encoding='utf-8').read()
        o = s
        s = re.sub(r'<header.*?</header>', lambda m: header(lang, page), s, count=1, flags=re.S)
        s = re.sub(r'<footer.*?</footer>', lambda m: footer(lang), s, count=1, flags=re.S)
        s = re.sub(r'site\.css\?v=\d+', f'site.css?v={CSS_V}', s)
        if 'winter.css' not in s:
            s = re.sub(r'(<link rel="stylesheet" href="[^"]*site\.css\?v=\d+">)', r'\1<link rel="stylesheet" href="/assets/winter.css?v=1">', s, count=1)
        if 'tozi-chat.css' not in s:
            s = s.replace('</head>', f'<link rel="stylesheet" href="/assets/tozi-chat.css?v={CSS_V}"></head>', 1)
            s = s.replace('</body>', f'<script src="/assets/tozi-chat.js?v={CSS_V}" data-api="{APP}" data-site="www" defer></script></body>', 1)
        s = re.sub(r'<script src="/assets/tozi-chat\.js\?v=\d+"[^>]*data-site="www" defer></script>', f'<script src="/assets/tozi-chat.js?v={CSS_V}" data-api="{APP}" data-site="www" defer></script>', s)
        s = re.sub(r'tozi-chat\.css\?v=\d+', f'tozi-chat.css?v={CSS_V}', s)
        s = re.sub(r'(<a class="skip" href="#main">)[^<]*', lambda m: m.group(1) + loc[lang]['skip'], s)
        if s != o:
            open(f, 'w', encoding='utf-8', newline='').write(s); changed += 1
print('updated', changed, 'pages')
