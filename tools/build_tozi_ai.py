#!/usr/bin/env python3
"""TOZI AI public page (fa/de/en) plus the call-to-action on the home pages. Idempotent.
Run from anywhere, then: python tools/build_shell.py && python tools/seo_inject.py
Facts are as of 2027-01-02. Update the texts here when the project state really changes."""
import os, re, io
from urllib.parse import quote
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAIL = 'partnerships@delgraphyha.com'
CSS = '<link rel="stylesheet" href="/assets/tozi-ai.css?v=1">'

T = {}
T['de'] = dict(
    dir='ltr', title='TOZI AI – Unabhängige KI aus Hamburg — Delgraphyha',
    desc='TOZI AI: ein unabhängiges Forschungsprojekt aus Hamburg mit dem Ziel eines eigenständigen Sprachmodells für Englisch und Deutsch. Wir suchen Partner für den nächsten Entwicklungsschritt.',
    h1='TOZI AI – Unabhängige KI aus Hamburg',
    lead='Ein eigenfinanziertes Forschungs- und Entwicklungsprojekt zum Aufbau eines eigenständigen Sprachmodells für Englisch und Deutsch. Wir verbinden eigene Modellentwicklung mit einer nachvollziehbaren Datenbasis und suchen Partner für den nächsten Entwicklungsschritt.',
    cta='Projekt unterstützen', cta2='Forschungs- und Entwicklungspartnerschaft',
    nav_story='Entstehung', nav_status='Fortschritt', nav_road='Fahrplan', nav_help='Partnerschaft',
    story_h='Die Entstehung von TOZI AI',
    story=['Ali Modiri, Gründer von Delgraphyha in Hamburg, begann TOZI AI mit eigenen Mitteln und einem klaren Wunsch: eine unabhängige KI Schritt für Schritt selbst aufzubauen.',
           'Am Anfang stand direktes Unterrichten mit Regeln und Beispielen: einfache Begriffe, Beziehungen, korrigierte Antworten, Gedächtnis, mehrere Sprachen und Schlussfolgern, unterstützt von Werkzeugen zur Softwareentwicklung.',
           'Aus den Ergebnissen dieser Versuche entwickelte sich die Methode weiter: zu einem Sprachmodell, das von Grund auf mit großen Textmengen trainiert wird. Als eine Grundlage für Allgemeinwissen ist die englische Wikipedia vorgeschlagen.'],
    status_h='Bisher erreicht',
    facts=[('40,1 GB', 'englische Rohdaten (16.079.915 Dokumente), 55 Dateien geprüft'), ('15,5 GB', 'deutsche Rohdaten bisher geprüft, Download läuft (Ziel: rund 35,7 GB)'), ('2', 'Sprachen in der Datenbasis: Englisch und Deutsch'), ('Pilotwerkzeuge', 'zur Datenaufbereitung gebaut und getestet')],
    source='Quellen: FineWeb-Edu und englische Wikipedia; FineWeb-2 (Deutsch) und deutsche Wikipedia. Es handelt sich um Rohdaten; die Nutzungsrechte werden noch geklärt.',
    honest='Das eigenständige Sprachmodell befindet sich in Vorbereitung; das Training hat noch nicht begonnen. Der aktuelle Website-Chat ist technisch getrennt. Datenrechte und Rechenzugang werden vorab geklärt.',
    date='Entwicklungsbericht, Stand 2. Januar 2027',
    lang_h='Sprachen', langs_p='Das Hauptmodell soll von Anfang an auf Englisch und Deutsch ausgelegt werden; Architektur und Tokenizer werden für beide Sprachen entworfen. Der erste kleine Pilot erfolgt auf Englisch, Persisch folgt in späteren Stufen. Das englische Korpus ist gesammelt; der Download der deutschen Daten hat begonnen.',
    stages_h='Stufen der Unterstützung',
    stages=[('Machbarkeitsnachweis', 'ein kleines englisches Testmodell mit dokumentierter Datenbasis'), ('Rechenzeit, Beratung und Forschungspartner', 'gesicherter Zugang, geprüfte Datenrechte, fachliche Begutachtung'),
            ('Zweisprachiges Modell', 'ein Modell für Englisch und Deutsch mit getrennter Bewertung je Sprache'), ('Weitere Fähigkeiten', 'geprüfte Erweiterungen wie Anweisungen, Gedächtnis und Werkzeuge'),
            ('Anwendungspilot', 'eine konkrete Anwendung mit einem Partner aus Wissenschaft oder Industrie'), ('Langfristige Infrastruktur', 'verlässlicher Betrieb und Weiterentwicklung')],
    road_h='Fahrplan',
    road=[('Erste Datensammlung', 'Englisch abgeschlossen, Deutsch läuft', 'now'), ('Erste Prüfung', 'Englisch erfolgt, Rechte in Klärung', 'done'), ('Datenaufbereitung und Werkzeuge', 'Läuft', 'now'),
          ('Tokenizer', 'Im Entwurf (Englisch und Deutsch)', 'plan'), ('Modellarchitektur', 'Entwurf und Prüfung', 'plan'), ('Training', 'Nächste Etappe nach Klärung', 'later'),
          ('Gedächtnis, Schlussfolgern, Lernen', 'Späteres Ziel', 'later'), ('Anwendung mit Partnern', 'Späteres Ziel', 'later')],
    help_h='Partnerschaft und Unterstützung',
    help_p='Der nächste Schritt gelingt gemeinsam. Wir suchen Hochschulen, Forschungseinrichtungen, Unternehmen und Förderstellen, die Stufe für Stufe mitgehen.',
    help=[('Rechenzugang', 'GPU-Zeit, Server und technische Beratung.'), ('Forschung', 'Wissenschaftliche Zusammenarbeit und Begutachtung.'),
          ('Datenrecht', 'Beratung zu Urheberrecht, Datenschutz und Lizenzen.'), ('Förderung', 'Gespräche über Programme, Partnerschaften und künftige Unterstützung.')],
    subject='TOZI AI Partnerschaft',
    money='Diese Seite nimmt keine Zahlungen entgegen und ist kein Angebot zur Geldanlage.',
    banner_h='TOZI AI – Entdecken & unterstützen', banner_p='Unabhängige KI aus Hamburg: unser eigenfinanziertes Projekt für ein eigenständiges Sprachmodell. Wir suchen Partner.', banner_b='TOZI AI entdecken')

T['en'] = dict(
    dir='ltr', title='TOZI AI – Independent AI from Hamburg — Delgraphyha',
    desc='TOZI AI: an independent research project from Hamburg aiming at its own language model for English and German. We are looking for partners for the next step.',
    h1='TOZI AI – Independent AI from Hamburg',
    lead='A self-funded research and development project to build an independent language model for English and German. We combine our own model development with a traceable data foundation and are looking for partners for the next stage.',
    cta='Support the project', cta2='Research and development partnership',
    nav_story='The story', nav_status='Progress', nav_road='Roadmap', nav_help='Partnership',
    story_h='The story behind TOZI AI',
    story=['Ali Modiri, founder of Delgraphyha in Hamburg, started TOZI AI with his own means and a clear wish: to build an independent AI himself, step by step.',
           'It began with direct teaching through rules and examples: simple concepts, relations, corrected answers, memory, several languages and reasoning, supported by software development tools.',
           'The results of those experiments moved the method forward: towards a language model trained from scratch on large amounts of text. English Wikipedia is proposed as one foundation of general knowledge.'],
    status_h='Progress so far',
    facts=[('40.1 GB', 'English raw data (16,079,915 documents), 55 files checked'), ('15.5 GB', 'German raw data checked so far, download in progress (target: about 35.7 GB)'), ('2', 'languages in the data foundation: English and German'), ('Pilot tools', 'for data preparation built and tested')],
    source='Sources: FineWeb-Edu and English Wikipedia; FineWeb-2 (German) and German Wikipedia. This is raw data; the rights to use it are still being clarified.',
    honest='The independent language model is in preparation; training has not started yet. The current website chat is technically separate. Data rights and access to computing are being settled first.',
    date='Development report, as of 2 January 2027',
    lang_h='Languages', langs_p='The main model is intended to cover English and German from the start, with architecture and tokenizer designed for both. The first small pilot is in English; Persian follows in later stages. The English corpus has been collected; downloading the German data has started.',
    stages_h='Stages of support',
    stages=[('Proof of concept', 'a small English test model with a documented data foundation'), ('Compute, advice and research partners', 'secured access, examined data rights, expert review'),
            ('Bilingual model', 'one model for English and German, evaluated separately per language'), ('Further abilities', 'tested extensions such as instructions, memory and tools'),
            ('Application pilot', 'a concrete use with a scientific or industrial partner'), ('Long-term infrastructure', 'reliable operation and further development')],
    road_h='Roadmap',
    road=[('Initial data collection', 'English done, German in progress', 'now'), ('Initial examination', 'English done, rights being clarified', 'done'), ('Data preparation and tools', 'In progress', 'now'),
          ('Tokenizer', 'Being designed (English and German)', 'plan'), ('Model architecture', 'Design and review', 'plan'), ('Training', 'Next stage after clarification', 'later'),
          ('Memory, reasoning, learning', 'Later goal', 'later'), ('Application with partners', 'Later goal', 'later')],
    help_h='Partnership and support',
    help_p='The next step works best together. We are looking for universities, research institutes, companies and funding bodies to move forward stage by stage.',
    help=[('Computing', 'GPU time, servers and technical advice.'), ('Research', 'Scientific cooperation and review.'),
          ('Data law', 'Advice on copyright, data protection and licences.'), ('Funding', 'Talks about programmes, partnerships and future support.')],
    subject='TOZI AI Partnership',
    money='This page collects no payments and is not an offer to invest.',
    banner_h='TOZI AI – Discover & Support', banner_p='Independent AI from Hamburg: our self-funded project for an independent language model. We are looking for partners.', banner_b='Discover TOZI AI')

T['fa'] = dict(
    dir='rtl', title='توزی: هوش مصنوعی مستقل از هامبورگ (TOZI AI) — Delgraphyha',
    desc='TOZI AI پروژهٔ پژوهشی مستقل در هامبورگ با هدف ساخت مدل زبانی خودمان برای انگلیسی و آلمانی است. برای گام بعدی به دنبال همکار هستیم.',
    h1='توزی: هوش مصنوعی مستقل از هامبورگ',
    lead='پروژهٔ پژوهش و توسعه‌ای با هزینهٔ شخصی برای ساخت یک مدل زبانی مستقل به زبان‌های انگلیسی و آلمانی. توسعهٔ مدل خودمان را با پایهٔ دادهٔ قابل پیگیری همراه می‌کنیم و برای گام بعدی به دنبال همکار هستیم.',
    cta='حمایت از پروژه', cta2='همکاری پژوهش و توسعه',
    nav_story='داستان پروژه', nav_status='پیشرفت', nav_road='نقشهٔ راه', nav_help='همکاری',
    story_h='داستان شکل‌گیری توزی',
    story=['علی مدیری، بنیان‌گذار دلگرافی‌ها در هامبورگ، توزی را با امکانات خودش و با یک خواستهٔ روشن آغاز کرد: ساختن گام‌به‌گام یک هوش مصنوعی مستقل.',
           'کار با آموزش مستقیم از راه قاعده و مثال شروع شد: مفاهیم ساده، رابطه‌ها، اصلاح پاسخ‌ها، حافظه، چند زبان و استدلال، با کمک ابزارهای برنامه‌نویسی.',
           'نتیجهٔ همین آزمایش‌ها روش را جلو برد: به سوی مدل زبانی‌ای که از صفر و با حجم بزرگی از متن آموزش داده شود. ویکی‌پدیای انگلیسی یکی از پایه‌های پیشنهادی دانش عمومی است.'],
    status_h='آنچه تا امروز انجام شده',
    facts=[('۴۰٫۱ گیگابایت', 'دادهٔ خام انگلیسی (۱۶٬۰۷۹٬۹۱۵ سند)، سلامت ۵۵ فایل تأیید شده'), ('۱۵٫۵ گیگابایت', 'دادهٔ خام آلمانی تأییدشده تا امروز؛ دانلود در جریان است (هدف: حدود ۳۵٫۷ گیگابایت)'), ('۲', 'زبان در پایهٔ داده: انگلیسی و آلمانی'), ('ابزار آزمایشی', 'آماده‌سازی داده ساخته و امتحان شده')],
    source='منابع: FineWeb-Edu و ویکی‌پدیای انگلیسی؛ FineWeb-2 (آلمانی) و ویکی‌پدیای آلمانی. این‌ها دادهٔ خام‌اند و حق استفاده از آن‌ها در حال روشن‌شدن است.',
    honest='مدل زبانی مستقل در مرحلهٔ آماده‌سازی است و آموزش آن هنوز آغاز نشده. گفت‌وگوی فعلی سایت از نظر فنی جداست. حق استفاده از داده و دسترسی پردازشی پیش از آموزش روشن می‌شود.',
    date='گزارش توسعه، وضعیت در ۲ ژانویهٔ ۲۰۲۷',
    lang_h='زبان‌ها', langs_p='هدف این است که مدل اصلی از ابتدا انگلیسی و آلمانی را پوشش دهد و معماری و توکنایزر برای هر دو طراحی شوند. نخستین آزمایش کوچک به انگلیسی است و فارسی در مراحل بعد می‌آید. دادهٔ انگلیسی گردآوری شده و دانلود دادهٔ آلمانی آغاز شده است.',
    stages_h='مراحل حمایت',
    stages=[('اثبات امکان', 'یک مدل آزمایشی کوچک انگلیسی با پایهٔ دادهٔ مستند'), ('پردازش، مشاوره و همکار علمی', 'دسترسی مطمئن، بررسی حقوق داده و بازبینی تخصصی'),
            ('مدل دوزبانه', 'یک مدل برای انگلیسی و آلمانی با سنجش جداگانه برای هر زبان'), ('توانایی‌های بیشتر', 'افزوده‌های آزموده مانند دستورپذیری، حافظه و ابزارها'),
            ('آزمایش کاربردی', 'یک کاربرد مشخص همراه با شریک علمی یا صنعتی'), ('زیرساخت بلندمدت', 'بهره‌برداری پایدار و توسعهٔ ادامه‌دار')],
    road_h='نقشهٔ راه',
    road=[('جمع‌آوری اولیهٔ داده', 'انگلیسی کامل شده، آلمانی در جریان', 'now'), ('بررسی اولیه', 'انگلیسی انجام شده، حقوق در حال روشن‌شدن', 'done'), ('آماده‌سازی داده و ابزارها', 'در جریان', 'now'),
          ('توکنایزر', 'در حال طراحی برای انگلیسی و آلمانی', 'plan'), ('معماری مدل', 'طراحی و بررسی', 'plan'), ('آموزش مدل', 'گام بعدی پس از روشن‌شدن حقوق', 'later'),
          ('حافظه، استدلال و یادگیری', 'هدف بعدی', 'later'), ('کاربرد عملی همراه با همکاران', 'هدف بعدی', 'later')],
    help_h='همکاری و حمایت',
    help_p='گام بعدی با همراهی بهتر برداشته می‌شود. به دنبال دانشگاه‌ها، مراکز پژوهشی، شرکت‌ها و نهادهای حمایت‌کننده‌ای هستیم که مرحله‌به‌مرحله همراه شوند.',
    help=[('دسترسی پردازشی', 'زمان GPU، سرور و راهنمایی فنی.'), ('پژوهش', 'همکاری علمی و بازبینی.'),
          ('حقوق داده', 'مشاوره دربارهٔ حق نشر، حریم خصوصی و مجوزها.'), ('حمایت', 'گفت‌وگو دربارهٔ برنامه‌ها، همکاری و پشتیبانی آینده.')],
    subject='TOZI AI – همکاری',
    money='این صفحه هیچ پرداختی دریافت نمی‌کند و پیشنهاد سرمایه‌گذاری نیست.',
    banner_h='توزی؛ آشنایی و حمایت', banner_p='هوش مصنوعی مستقل از هامبورگ: پروژهٔ خودتأمین ما برای ساخت یک مدل زبانی مستقل. به دنبال همکار هستیم.', banner_b='آشنایی با TOZI AI')

def read(p): return io.open(os.path.join(ROOT, p), encoding='utf-8', newline='').read()
def save(p, s): io.open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='').write(s)

def page(t):
    mail = f'mailto:{MAIL}?subject={quote(t["subject"])}'
    p = lambda items: ''.join(f'<p>{x}</p>' for x in items)
    facts = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t['facts'])
    road = ''.join(f'<li class="{c}"><b>{a}</b><span>{b}</span></li>' for a, b, c in t['road'])
    helps = ''.join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in t['help'])
    jump = ''.join(f'<a href="#{i}">{t["nav_" + k]}</a>' for i, k in [('story', 'story'), ('status', 'status'), ('roadmap', 'road'), ('support', 'help')])
    actions = f'<div class="actions"><a class="button" href="{mail}">{t["cta"]}</a><a class="button secondary" href="#support">{t["cta2"]}</a></div>'
    stages = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t['stages'])
    return (f'<main id="main" class="tozi"><p class="eyebrow">DELGRAPHYHA / TOZI AI</p><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p>{actions}'
            f'<p class="tozi-jump">{jump}</p>'
            f'<section id="status"><h2>{t["status_h"]}</h2><ul class="tozi-facts">{facts}</ul><p class="tozi-fine">{t["source"]}</p><p>{t["honest"]}</p><p class="tozi-date">{t["date"]}</p></section>'
            f'<section id="story"><h2>{t["story_h"]}</h2>{p(t["story"])}</section>'
            f'<section id="roadmap"><h2>{t["road_h"]}</h2><ol class="tozi-road">{road}</ol><h3>{t["lang_h"]}</h3><p>{t["langs_p"]}</p></section>'
            f'<section id="support"><h2>{t["help_h"]}</h2><p>{t["help_p"]}</p><div class="grid">{helps}</div><h3>{t["stages_h"]}</h3><ol class="tozi-road">{stages}</ol>'
            f'<div class="actions"><a class="button" href="{mail}">{t["cta"]}</a></div><p><a href="{mail}" dir="ltr">{MAIL}</a></p><p class="tozi-fine">{t["money"]}</p></section></main>')

def banner(t, href):
    return (f'<aside class="tozi-cta" aria-label="TOZI AI"><div><strong>{t["banner_h"]}</strong><span>{t["banner_p"]}</span></div>'
            f'<a class="button" href="{href}">{t["banner_b"]}</a></aside>')

for lang, t in T.items():
    # page: the shell of the contact page with its own head texts and <main>
    s = read(f'{lang}/tozi-ai.html') if os.path.exists(os.path.join(ROOT, lang, 'tozi-ai.html')) else read(f'{lang}/contact.html').replace('href="contact.html" lang=', 'href="tozi-ai.html" lang=').replace('/contact.html" lang=', '/tozi-ai.html" lang=')
    s = re.sub(r'<title>.*?</title>', lambda m: f'<title>{t["title"]}</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{t["desc"]}">', s, count=1)
    s = re.sub(r'<main.*?</main>', lambda m: page(t), s, count=1, flags=re.S)
    if CSS not in s: s = s.replace('</head>', CSS + '</head>', 1)
    save(f'{lang}/tozi-ai.html', s)
    # home page: one banner above the existing content
    h = read(f'{lang}/index.html')
    h = re.sub(r'<aside class="tozi-cta".*?</aside>', '', h, flags=re.S)
    h = h.replace('<main id="main">', '<main id="main">' + banner(t, 'tozi-ai.html'), 1)
    if CSS not in h: h = h.replace('</head>', CSS + '</head>', 1)
    save(f'{lang}/index.html', h)

# language chooser at "/": one compact line with all three languages
r = read('index.html')
r = re.sub(r'<aside class="tozi-cta[ "].*?</aside>', '', r, flags=re.S)
links = ''.join(f'<a class="button" lang="{l}" dir="{T[l]["dir"]}" href="{l}/tozi-ai.html">{T[l]["banner_h"]}</a>' for l in ('fa', 'de', 'en'))
assert '<main>' in r
r = r.replace('<main>', f'<main><aside class="tozi-cta tozi-cta-all" aria-label="TOZI AI">{links}</aside>', 1)
if CSS not in r: r = r.replace('</head>', CSS + '</head>', 1)
save('index.html', r)
print('ok')
