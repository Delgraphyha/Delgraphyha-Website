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
T['en'] = dict(
    dir='ltr', title='TOZI AI – Discover & Support — Delgraphyha',
    desc='TOZI AI is an independent, long-term research and development project by Delgraphyha in Hamburg: an English language model built from scratch. Current status, roadmap and how to support it.',
    eyebrow='DELGRAPHYHA / TOZI AI', h1='TOZI AI – Discover & Support',
    lead='An independent, long-term research and development project by Delgraphyha in Hamburg. The goal: an English language model trained from scratch, with our own weights and without depending on third-party APIs. Other languages are planned later.',
    badge='Development report · as of 2 January 2027',
    notice='<strong>There is no finished TOZI model yet.</strong> The chat assistant currently on this website is not a product of this independent model.',
    nav_story='The story', nav_status='Current status', nav_road='Roadmap', nav_help='Support',
    goal_h='What we want to build',
    goal='The first target is an English language model whose weights are our own. Memory, controlled learning, reasoning with answer checking and the use of tools are goals for later stages. None of them is a feature of a new model today.',
    story_h='The story behind TOZI AI',
    story=['TOZI AI was started by Ali Modiri, founder of Delgraphyha in Hamburg, as a self-funded project, with the aim of building an independent artificial intelligence.',
           'For a long time he experimented, together with software development assistance tools, with teaching a system directly and step by step: simple concepts, definitions, examples, relations, correction of wrong answers, memory, several languages and reasoning. The idea was to teach it gradually from experience. This does not mean that the system learned the way a person does or that it truly understands.',
           'The experiments showed that a small set of rules and examples is not enough for general understanding of language. From that experience the project moved to a more scientific approach: a language model trained from scratch on large amounts of text.',
           'The motivation is a human one: to build independent technology step by step with limited resources, to write down what fails, to learn from it, and to invite others to help.'],
    status_h='Where the project stands today',
    facts=[('40.1 GB', 'first raw data collection, 55 files'), ('16,079,915', 'raw documents in total'), ('9,672,101', 'documents from FineWeb-Edu'), ('6,407,814', 'documents from English Wikipedia')],
    status=['Samples of the data have been examined, and a trial cleaning tool has been built and tested.',
            'Full processing of the data, training a real tokenizer and training model weights have <strong>not started</strong>.',
            'The rights to use the data and access to GPU computing are still being examined.'],
    caution='Downloading data does not create intelligence and does not mean a model exists. These files are not yet approved training data.',
    wiki='English Wikipedia is one of the proposed foundations of general knowledge for future training, and the proposed first pilot once rights and resources are settled. No training on it has taken place.',
    road_h='Roadmap in eight stages',
    road=[('Initial data collection', 'Done', 'done'), ('Initial examination', 'Done · rights still open', 'done'), ('Data preparation and trial tools', 'In progress', 'now'),
          ('Tokenizer', 'Being designed', 'plan'), ('Model architecture', 'Design and review', 'plan'), ('Training', 'Not started', 'later'),
          ('Memory, reasoning and learning abilities of the new model', 'Future', 'later'), ('Putting it into operation', 'Future', 'later')],
    help_h='How you can support TOZI AI',
    help_p='We would like to hear from universities, research institutes, companies and individuals who can contribute:',
    help=[('Research cooperation', 'Scientific and academic collaboration, review and advice.'), ('Legal advice on data', 'Copyright, data protection and licences of training data.'),
          ('Computing infrastructure', 'GPUs, servers or compute time.'), ('Partnership and future funding', 'Talks about cooperation and possible financial support later.')],
    cta='Write to us', subject='TOZI AI Partnership & Support',
    money='No payments or donations are collected on this page. It is not an offer to invest, promises no profit or return, and Delgraphyha does not present itself as a charity. No university or public body has endorsed the project.',
    banner_h='TOZI AI – Discover & Support', banner_p='Our independent research project: an English language model built from scratch. Early development, no finished model yet.', banner_b='Discover TOZI AI')

T['de'] = dict(
    dir='ltr', title='TOZI AI – Entdecken & unterstützen — Delgraphyha',
    desc='TOZI AI ist ein unabhängiges, langfristiges Forschungs- und Entwicklungsprojekt von Delgraphyha in Hamburg: ein englisches Sprachmodell von Grund auf. Stand, Fahrplan und Möglichkeiten zur Unterstützung.',
    eyebrow='DELGRAPHYHA / TOZI AI', h1='TOZI AI – Entdecken & unterstützen',
    lead='Ein unabhängiges, langfristiges Forschungs- und Entwicklungsprojekt von Delgraphyha in Hamburg. Das Ziel: ein englisches Sprachmodell, das von Grund auf trainiert wird, mit eigenen Gewichten und ohne Abhängigkeit von Schnittstellen Dritter. Weitere Sprachen sind für später vorgesehen.',
    badge='Entwicklungsbericht · Stand 2. Januar 2027',
    notice='<strong>Es gibt noch kein fertiges TOZI-Modell.</strong> Der derzeitige Chat-Assistent auf dieser Website ist kein Produkt dieses eigenständigen Modells.',
    nav_story='Entstehung', nav_status='Aktueller Stand', nav_road='Fahrplan', nav_help='Unterstützen',
    goal_h='Was entstehen soll',
    goal='Das erste Ziel ist ein englisches Sprachmodell mit eigenen Gewichten. Gedächtnis, kontrolliertes Lernen, Schlussfolgern mit Prüfung der Antworten und die Nutzung von Werkzeugen sind Ziele für spätere Stufen. Nichts davon ist heute Funktion eines neuen Modells.',
    story_h='Die Entstehung von TOZI AI',
    story=['TOZI AI wurde von Ali Modiri, Gründer von Delgraphyha in Hamburg, als selbstfinanziertes Projekt begonnen, mit dem Ziel, eine unabhängige künstliche Intelligenz aufzubauen.',
           'Lange Zeit erprobte er, unterstützt von Werkzeugen zur Softwareentwicklung, das direkte, schrittweise Unterrichten eines Systems: einfache Begriffe, Definitionen, Beispiele, Beziehungen, das Korrigieren falscher Antworten, Gedächtnis, mehrere Sprachen und Schlussfolgern. Das System sollte nach und nach aus Erfahrung lernen. Das bedeutet nicht, dass es wie ein Mensch gelernt hat oder wirklich versteht.',
           'Die Versuche zeigten, dass wenige Regeln und Beispiele für ein allgemeines Sprachverständnis nicht ausreichen. Aus dieser Erfahrung wechselte das Projekt zu einem wissenschaftlicheren Ansatz: ein Sprachmodell, das von Grund auf mit großen Textmengen trainiert wird.',
           'Die Motivation ist eine menschliche: mit begrenzten Mitteln Schritt für Schritt eine unabhängige Technik aufbauen, Fehlschläge festhalten, daraus lernen und andere zur Mitarbeit einladen.'],
    status_h='Wo das Projekt heute steht',
    facts=[('40,1 GB', 'erste Rohdatensammlung, 55 Dateien'), ('16.079.915', 'Rohdokumente insgesamt'), ('9.672.101', 'Dokumente aus FineWeb-Edu'), ('6.407.814', 'Dokumente aus der englischen Wikipedia')],
    status=['Stichproben der Daten wurden geprüft, und ein Testwerkzeug zur Bereinigung wurde gebaut und erprobt.',
            'Die vollständige Datenverarbeitung, das Training eines echten Tokenizers und das Training von Modellgewichten haben <strong>noch nicht begonnen</strong>.',
            'Die Nutzungsrechte an den Daten und der Zugang zu GPU-Rechenleistung werden noch geklärt.'],
    caution='Das Herunterladen von Daten erzeugt keine Intelligenz und bedeutet nicht, dass es ein Modell gibt. Die Dateien sind noch keine freigegebenen Trainingsdaten.',
    wiki='Die englische Wikipedia ist eine der vorgeschlagenen Grundlagen für Allgemeinwissen im künftigen Training und der vorgeschlagene erste Pilot, sobald Rechte und Ressourcen geklärt sind. Ein Training damit hat nicht stattgefunden.',
    road_h='Fahrplan in acht Stufen',
    road=[('Erste Datensammlung', 'Abgeschlossen', 'done'), ('Erste Prüfung', 'Erfolgt · Rechte noch offen', 'done'), ('Datenaufbereitung und Testwerkzeuge', 'Läuft', 'now'),
          ('Tokenizer', 'Im Entwurf', 'plan'), ('Modellarchitektur', 'Entwurf und Prüfung', 'plan'), ('Training', 'Noch nicht begonnen', 'later'),
          ('Gedächtnis, Schlussfolgern und Lernfähigkeit des neuen Modells', 'Zukunft', 'later'), ('Betrieb', 'Zukunft', 'later')],
    help_h='So können Sie TOZI AI unterstützen',
    help_p='Wir freuen uns über Nachricht von Hochschulen, Forschungseinrichtungen, Unternehmen und Einzelpersonen, die etwas beitragen können:',
    help=[('Forschungskooperation', 'Wissenschaftliche Zusammenarbeit, Begutachtung und Beratung.'), ('Rechtsberatung zu Daten', 'Urheberrecht, Datenschutz und Lizenzen von Trainingsdaten.'),
          ('Recheninfrastruktur', 'GPUs, Server oder Rechenzeit.'), ('Partnerschaft und künftige Förderung', 'Gespräche über Zusammenarbeit und eine mögliche spätere finanzielle Unterstützung.')],
    cta='Schreiben Sie uns', subject='TOZI AI Partnerschaft & Unterstützung',
    money='Auf dieser Seite werden keine Zahlungen oder Spenden entgegengenommen. Sie ist kein Angebot zur Geldanlage, verspricht keinen Gewinn und keine Rendite, und Delgraphyha tritt nicht als gemeinnützige Einrichtung auf. Keine Hochschule oder öffentliche Stelle hat das Projekt bestätigt.',
    banner_h='TOZI AI – Entdecken & unterstützen', banner_p='Unser unabhängiges Forschungsprojekt: ein englisches Sprachmodell von Grund auf. Frühe Entwicklung, noch kein fertiges Modell.', banner_b='TOZI AI entdecken')

T['fa'] = dict(
    dir='rtl', title='توزی؛ آشنایی و حمایت (TOZI AI) — Delgraphyha',
    desc='TOZI AI پروژهٔ پژوهش و توسعهٔ مستقل و بلندمدت دلگرافی‌ها در هامبورگ است: ساخت یک مدل زبانی انگلیسی از صفر. وضعیت امروز، نقشهٔ راه و راه‌های حمایت.',
    eyebrow='DELGRAPHYHA / TOZI AI', h1='توزی؛ آشنایی و حمایت',
    lead='پروژهٔ پژوهش و توسعهٔ مستقل و بلندمدت دلگرافی‌ها در هامبورگ. هدف: ساخت یک مدل زبانی انگلیسی از صفر، با وزن‌های اختصاصی خودمان و بدون وابستگی به سرویس‌های دیگران. زبان‌های دیگر برای بعد در نظر گرفته شده‌اند.',
    badge='گزارش توسعه · وضعیت در ۲ ژانویهٔ ۲۰۲۷',
    notice='<strong>هنوز هیچ مدل آماده‌ای به نام توزی وجود ندارد.</strong> دستیار گفت‌وگوی فعلی این سایت محصول این مدل مستقل نیست.',
    nav_story='داستان پروژه', nav_status='وضعیت امروز', nav_road='نقشهٔ راه', nav_help='حمایت',
    goal_h='چه می‌خواهیم بسازیم',
    goal='هدف نخست یک مدل زبانی انگلیسی است که وزن‌هایش متعلق به خودمان باشد. حافظه، یادگیری کنترل‌شده، استدلال و بررسی پاسخ و استفاده از ابزارها هدف مرحله‌های بعدی‌اند و امروز قابلیت هیچ مدل تازه‌ای نیستند.',
    story_h='داستان شکل‌گیری پروژه',
    story=['توزی را علی مدیری، بنیان‌گذار دلگرافی‌ها در هامبورگ، به‌صورت پروژه‌ای با هزینهٔ شخصی و با هدف ساخت یک هوش مصنوعی مستقل آغاز کرد.',
           'او مدت‌ها، همراه با ابزارهای کمکی برنامه‌نویسی، آموزش مستقیم و قدم‌به‌قدم یک سیستم را آزمود: مفاهیم ساده، تعریف‌ها، مثال‌ها، رابطه‌ها، اصلاح پاسخ‌های اشتباه، حافظه، چند زبان و استدلال. تلاش این بود که سیستم کم‌کم از تجربه آموزش ببیند. این به آن معنا نیست که سیستم مانند انسان یاد گرفته یا واقعاً می‌فهمد.',
           'آزمایش‌ها نشان دادند که قاعده‌ها و مثال‌های کوچک برای فهم عمومی زبان کافی نیستند. از همین تجربه، پروژه به راه علمی‌تری رفت: مدل زبانی‌ای که از صفر و با حجم بزرگی از متن آموزش داده شود.',
           'انگیزه انسانی است: ساختن فناوری مستقل، گام‌به‌گام و با منابع محدود، ثبت شکست‌ها و یادگرفتن از آن‌ها، و دعوت از دیگران برای همراهی.'],
    status_h='پروژه امروز کجاست',
    facts=[('۴۰٫۱ گیگابایت', 'نخستین مجموعهٔ دادهٔ خام، ۵۵ فایل'), ('۱۶٬۰۷۹٬۹۱۵', 'سند خام در مجموع'), ('۹٬۶۷۲٬۱۰۱', 'سند از FineWeb-Edu'), ('۶٬۴۰۷٬۸۱۴', 'سند از ویکی‌پدیای انگلیسی')],
    status=['نمونه‌هایی از داده‌ها بررسی شده و یک ابزار آزمایشی پاک‌سازی ساخته و امتحان شده است.',
            'پردازش کامل داده‌ها، آموزش توکنایزر واقعی و آموزش وزن‌های مدل <strong>هنوز شروع نشده‌اند</strong>.',
            'حق استفاده از داده‌ها و دسترسی به پردازندهٔ گرافیکی (GPU) هنوز در حال بررسی است.'],
    caution='دانلود داده به معنی هوشمندی یا وجود مدل آماده نیست. این فایل‌ها هنوز دادهٔ تأییدشده برای آموزش نیستند.',
    wiki='ویکی‌پدیای انگلیسی یکی از پایه‌های پیشنهادی دانش عمومی برای آموزش آینده و، پس از روشن‌شدن حقوق و منابع، اولویت پیشنهادی آزمایش نخست است. هنوز هیچ آموزشی روی آن انجام نشده است.',
    road_h='نقشهٔ راه در هشت مرحله',
    road=[('جمع‌آوری اولیهٔ داده', 'کامل شده', 'done'), ('بررسی اولیه', 'انجام شده · حقوق هنوز باز است', 'done'), ('آماده‌سازی داده و ابزار آزمایشی', 'در جریان', 'now'),
          ('توکنایزر', 'در حال طراحی', 'plan'), ('معماری مدل', 'طراحی و بررسی', 'plan'), ('آموزش مدل', 'هنوز شروع نشده', 'later'),
          ('توانایی‌های حافظه، استدلال و یادگیری در مدل جدید', 'آینده', 'later'), ('به‌کارگیری عملی', 'آینده', 'later')],
    help_h='چطور می‌توانید حمایت کنید',
    help_p='خوشحال می‌شویم دانشگاه‌ها، مراکز پژوهشی، شرکت‌ها و افرادی که می‌توانند کمک کنند با ما تماس بگیرند:',
    help=[('همکاری علمی و پژوهشی', 'همکاری دانشگاهی، بازبینی و راهنمایی.'), ('مشاورهٔ حقوقی داده', 'حق نشر، حریم خصوصی و مجوز داده‌های آموزشی.'),
          ('زیرساخت پردازشی', 'پردازندهٔ گرافیکی، سرور یا زمان پردازش.'), ('همکاری و حمایت مالی آینده', 'گفت‌وگو دربارهٔ همکاری و امکان حمایت مالی در آینده.')],
    cta='به ما بنویسید', subject='TOZI AI – همکاری و حمایت',
    money='در این صفحه هیچ پرداخت یا کمک مالی دریافت نمی‌شود. این صفحه پیشنهاد سرمایه‌گذاری نیست، هیچ سود یا بازدهی وعده نمی‌دهد و دلگرافی‌ها خود را نهاد خیریه معرفی نمی‌کند. هیچ دانشگاه یا نهاد دولتی این پروژه را تأیید نکرده است.',
    banner_h='توزی؛ آشنایی و حمایت', banner_p='پروژهٔ پژوهشی مستقل ما: ساخت یک مدل زبانی انگلیسی از صفر. در آغاز راه است و هنوز مدل آماده‌ای وجود ندارد.', banner_b='آشنایی با TOZI AI')

def read(p): return io.open(os.path.join(ROOT, p), encoding='utf-8', newline='').read()
def save(p, s): io.open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='').write(s)

def page(t):
    mail = f'mailto:{MAIL}?subject={quote(t["subject"])}'
    p = lambda items: ''.join(f'<p>{x}</p>' for x in items)
    facts = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t['facts'])
    road = ''.join(f'<li class="{c}"><b>{a}</b><span>{b}</span></li>' for a, b, c in t['road'])
    helps = ''.join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in t['help'])
    jump = ''.join(f'<a href="#{i}">{t["nav_" + k]}</a>' for i, k in [('story', 'story'), ('status', 'status'), ('roadmap', 'road'), ('support', 'help')])
    return (f'<main id="main" class="tozi"><p class="eyebrow">{t["eyebrow"]}</p><h1>{t["h1"]}</h1><p class="lead">{t["lead"]}</p>'
            f'<p class="tozi-date">{t["badge"]}</p><p class="tozi-notice">{t["notice"]}</p>'
            f'<div class="actions"><a class="button" href="{mail}">{t["cta"]}</a><a class="button secondary" href="#roadmap">{t["nav_road"]}</a></div>'
            f'<p class="tozi-jump">{jump}</p>'
            f'<section><h2>{t["goal_h"]}</h2><p>{t["goal"]}</p></section>'
            f'<section id="story"><h2>{t["story_h"]}</h2>{p(t["story"])}</section>'
            f'<section id="status"><h2>{t["status_h"]}</h2><ul class="tozi-facts">{facts}</ul>{p(t["status"])}<p class="tozi-notice">{t["caution"]}</p><p>{t["wiki"]}</p></section>'
            f'<section id="roadmap"><h2>{t["road_h"]}</h2><ol class="tozi-road">{road}</ol></section>'
            f'<section id="support"><h2>{t["help_h"]}</h2><p>{t["help_p"]}</p><div class="grid">{helps}</div>'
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
