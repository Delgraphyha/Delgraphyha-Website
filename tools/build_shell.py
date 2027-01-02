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
    def cur(h): return ' aria-current="page"' if page == h else ''
    nav = ''.join(f'<a href="{h}"{cur(h)}>{t["nav_"+k]}</a>' for k, h in [('home','index.html'),('music','music.html'),('stories','stories.html'),('order','order.html'),('tozi','tozi-ai.html')])
    sf, cs = f'{APP}/?lang={lang}', f'{CREATOR}/{lang}/index.html'
    products = (f'<details class="dd prod"><summary>{t["products"]}</summary><div class="panel" role="group" aria-label="{t["products"]}">'
                f'<a class="item" href="shorts-factory.html"{cur("shorts-factory.html")}><b>Shorts Factory</b><span>{t["prod_sf_d"]}</span></a>'
                f'<a class="item" href="{cs}" rel="noopener"><b>{t["fam_creator"]}</b><span>{t["prod_cs_d"]}</span></a>'
                f'<a class="foot" href="{sf}" rel="noopener">{t["prod_open_app"]} \u2197</a></div></details>')
    langs = ''.join(f'<a href="../{l}/{page}" lang="{l}" hreflang="{l}"{" aria-current=\"true\"" if l==lang else ""}>{loc[l]["lang_name"]}</a>' for l, _ in LANGS)
    signin = (f'<details class="dd sign"><summary class="cta">{t["nav_login"]}</summary><div class="panel" role="group" aria-label="{t["nav_login"]}">'
              f'<a class="item" href="{APP}/anmelden?lang={lang}" rel="noopener"><b>{t["signin_sf"]}</b></a>'
              f'<a class="item" href="{CREATOR}/auth/login?lang={lang}" rel="noopener"><b>{t["signin_cs"]}</b></a>'
              f'<p class="note">{t["signin_note"]}</p></div></details>')
    mobile = (f'<details class="menu"><summary aria-label="{t["menu"]}"><span class="mo">{t["menu"]}</span><span class="mc">{t["menu_close"]}</span></summary><div class="mpanel"><nav aria-label="{t["nav_label"]}">{nav}'
              f'<a href="{APP}/preise?lang={lang}">{t["nav_pricing"]}</a></nav>'
              f'<details class="acc"><summary>{t["products"]}</summary><nav><a href="shorts-factory.html">Shorts Factory</a><a href="{cs}" rel="noopener">{t["fam_creator"]}</a><a href="{sf}" rel="noopener">{t["prod_open_app"]} \u2197</a></nav></details>'
              f'<details class="acc"><summary>{t["nav_login"]}</summary><nav><a href="{APP}/anmelden?lang={lang}" rel="noopener">{t["signin_sf"]}</a><a href="{CREATOR}/auth/login?lang={lang}" rel="noopener">{t["signin_cs"]}</a></nav><p class="note">{t["signin_note"]}</p></details>'
              f'<details class="acc"><summary>{t["lang_label"]}</summary><div class="langrow">{langs}</div></details></div></details>')
    return (f'<header class="shell hdr"><div class="bar"><a class="brand" href="index.html" dir="ltr">'
            f'<img class="logo" src="/assets/logo-128.webp" width="44" height="44" alt=""><span class="bt"><b>Delgraphyha</b><small>{t["tagline"]}</small></span></a>'
            f'<nav class="main" aria-label="{t["nav_label"]}">{nav}{products}<a href="{APP}/preise?lang={lang}">{t["nav_pricing"]}</a></nav>'
            f'<div class="tools"><details class="dd lang"><summary aria-label="{t["lang_label"]}">{lang.upper()}</summary><div class="panel langs">{langs}</div></details>{signin}{mobile}</div></div></header>')

def footer(lang):
    t = loc[lang]
    links = ''.join(f'<a href="{h}">{t["foot_"+k]}</a>' for k, h in [('privacy','privacy.html'),('terms','terms.html'),('contact','contact.html')])
    app = f'<a href="impressum.html">{t["foot_imprint"]}</a><a href="{APP}/agb?lang={lang}">{t["foot_agb"]}</a>'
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
        if 'header.css' not in s:
            s = s.replace('</head>', '<link rel="stylesheet" href="/assets/header.css?v=3"></head>', 1)
        if 'header.js' not in s:
            s = s.replace('</body>', '<script src="/assets/header.js?v=2" defer></script></body>', 1)
        if 'tozi-chat.css' not in s:
            s = s.replace('</head>', f'<link rel="stylesheet" href="/assets/tozi-chat.css?v=20"></head>', 1)
            s = s.replace('</body>', f'<script src="/assets/tozi-chat.js?v=20" data-api="https://tozi.delgraphyha.com" data-site="www" defer></script></body>', 1)
        s = re.sub(r'<script src="/assets/tozi-chat\.js\?v=\d+"[^>]*data-site="www" defer></script>', f'<script src="/assets/tozi-chat.js?v=20" data-api="https://tozi.delgraphyha.com" data-site="www" defer></script>', s)
        s = re.sub(r'tozi-chat\.css\?v=\d+', f'tozi-chat.css?v=20', s)
        s = re.sub(r'(<a class="skip" href="#main">)[^<]*', lambda m: m.group(1) + loc[lang]['skip'], s)
        if s != o:
            open(f, 'w', encoding='utf-8', newline='').write(s); changed += 1
print('updated', changed, 'pages')
