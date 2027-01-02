# بازبینی حقوقی — ۱۹ دسامبر ۲۰۲۶

به دستور مالک: متن‌های حریم خصوصی، شرایط استفاده و سفارش در سه زبان fa/de/en اصلاح شد. توضیحات قدیمی Google/YouTube داخلی از سیاست سایت عمومی جدا شد و عبارت Limited Use حفظ شد. فرم ارسال به FormSubmit به دلیل نبود شواهد قراردادی و افشای قبلی ناکافی با تماس غیرالزام‌آور مستقیم جایگزین شد؛ CSP ارسال به FormSubmit را حذف کرد. ۹ فایل HTML با parser و حفظ زبان/عنوان/لینک تماس، عدم فرم خارجی و حفظ بخش Google بررسی شدند. این اصلاحات فقط متون و فرم سایت عمومی است؛ app و TikTok، PayPal، OAuth، DNS تغییر نکردند. مستند مرکزی در شاخهٔ legal/review-20261219 مخزن خصوصی Tozi-Music-Distribution. وضعیت حقوقی نهایی نیازمند تطبیق اطلاعات واقعی ارائه‌دهنده، قرارداد پردازشگر و سیاست نگهداری است، نه تأیید فرضی وکیل. این ثبت پیش از تأیید استقرار Cloudflare انجام شد.

# RESUME — وب‌سایت دلگرافی‌ها

این پرونده برای هر کسی (آدم یا هوش مصنوعی، روی هر دستگاهی) است که کار روی این مخزن را ادامه می‌دهد.
**قاعده:** هر کاری که روی این مخزن انجام می‌شود، همان‌جا در بخش «گزارش کارها» ثبت شود: تاریخ، چه کسی یا کدام دستگاه، چه کاری، وضعیت.
در این پرونده هیچ کلید، رمز یا اطلاعات خصوصی نوشته نشود. این مخزن عمومی است.

## وضعیت فعلی (پایان کار ۱۰ نوامبر ۲۰۲۶)
- پیوند سکوها: اپل‌موزیک `6792339597` / `6792307986`، آمازون `B0H9GDCXM9` / `B0H9G5GVW3`، تایدال `82964737` / `82958907` (دلگرافی‌ها / وندرووُلاگ)
- هنرمندها در اسپاتیفای: دلگرافی‌ها `3fPjAWwLKPaJERPXuKzY71` و وندرووُلاگ `5TuKsNLofavF3WmLvB8dYr` (هر دو در حساب «اسپاتیفای برای هنرمندان» علی)
- سایت زنده: `https://delgraphyha-website.pages.dev`
- پیش‌نمایش پیش‌نویس: `https://draft.delgraphyha-website.pages.dev`
- میزبانی: پروژهٔ `delgraphyha-website` در Cloudflare Pages، بدون مرحلهٔ ساخت (فایل‌های ایستا)
- سه زبان: `fa/`، `de/`، `en/` با صفحه‌های یکسان:
  `index`، `music`، `stories`، `shorts-factory`، `privacy`، `terms`، `contact`
- ظاهر: `assets/site.css`
- امنیت: `_headers` اجرای اسکریپت، قاب (iframe) و تصویر از سایت‌های دیگر را منع می‌کند. پیوند به یوتیوب فقط به شکل لینک بیرونی است و سایت چیزی از یوتیوب بار نمی‌کند. این برای حریم خصوصی در آلمان عمداً این‌طور است.

## روش کار
- هر بار `assets/site.css` عوض شد، عدد `?v=` را در همهٔ صفحه‌ها یکی بالا ببرید تا مرورگرها نسخهٔ قدیمی را نشان ندهند.
1. طبق دستور مالک از ۲۱ دسامبر، پس از بررسی و آزمون روی `main` commit/push کنید؛ شاخهٔ موقت جدید نسازید.
2. اتصال انتشار خودکار را بررسی کنید و تغییرات آمادهٔ انتشار را فقط با مجوز مربوطه منتقل کنید.
3. بعد از هر کار، همین پرونده به‌روز می‌شود.

## گزارش کارها
| تاریخ | چه کسی | کار | وضعیت |
|---|---|---|---|
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | ساخت شاخهٔ `draft` و فعال شدن پیش‌نمایش Cloudflare | انجام شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | حذف برچسب‌های «پیش‌نویس» از پانویس صفحهٔ اول | منتشر شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | صفحهٔ «داستان‌ها» به سه زبان با اولین داستان «صدای باران پشت پنجره»؛ پیوند در منو و کارت در صفحهٔ خانه | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | صفحهٔ «موسیقی»: ۶ آهنگ و ۶ قطعهٔ بی‌کلام از کانال یوتیوب، با تصویر طراحی‌شده و پیوند به یوتیوب؛ دکمهٔ قطعهٔ همراه در صفحهٔ داستان | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | ساخت همین پرونده `RESUME.md` | انجام شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | دکمهٔ «گوش دادن در اسپاتیفای» (صفحهٔ هنرمند دلگرافی‌ها) بالا و پایین صفحهٔ موسیقی | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | بخش «وندرووُلاگ» در صفحهٔ موسیقی: ۶ فیلم طبیعت پاییزی از یوتیوب، دکمهٔ اسپاتیفای و کانال وندرووُلاگ | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | ردیف سکوهای پخش (اسپاتیفای، اپل‌موزیک، آمازون‌موزیک، تایدال، یوتیوب) برای هر دو هنرمند؛ بخش «حمایت» با برچسب «به‌زودی» بدون لینک پرداخت | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۰ | Claude (وب) | لوگوی علی روی سایت: آیکون مرورگر (`favicon.ico`، `assets/favicon-*.png`، `assets/apple-touch-icon.png`)، لوگوی سربرگ (`assets/logo-128.webp`)، نشان بزرگ برجسته با سایه در صفحهٔ خانه (`assets/logo-512.webp`؛ صفحهٔ انتخاب زبان: `assets/logo-alt-512.webp`) | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۱ | Claude (وب) | ظاهر پاییزی صفحهٔ خانه (سه زبان): رنگ گرم، برگ‌های در حال افتادن (فقط CSS، با احترام به کاهش حرکت)، نوار منظرهٔ پاییزی (`assets/autumn-landscape.svg`)، متن معرفی زنده‌تر، کارت چهارم Wanderovlog؛ برگ‌ها در صفحهٔ انتخاب زبان | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۱ | Claude (وب) | جدا کردن دو برند به خواست علی: صفحه‌های **فارسی فقط دلگرافی‌ها** (آهنگ فارسی، بی‌کلام، داستان؛ پیوند یوتیوب، اینستاگرام، تیک‌تاک، تلگرام) و صفحه‌های **آلمانی/انگلیسی فقط Wanderovlog** (سربرگ، پانویس، عنوان‌ها، صفحهٔ خانه، صفحهٔ موسیقی با آلبوم‌ها و فیلم‌ها، یوتیوب و تیک‌تاک؛ موسیقی داستان → Autumn Rain). صفحهٔ انتخاب زبان هم این تقسیم را می‌گوید | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۱ | Claude (وب) | آیکون‌های رسمی که علی از صفحه‌های برند دانلود کرد، در `assets/icons/`: اسپاتیفای، فیسبوک، اینستاگرام، تلگرام (آیکون گرد کنار اسم) و نشان کامل اپل‌موزیک و تیک‌تاک (به‌جای دکمهٔ متنی). یوتیوب، آمازون و تایدال هنوز بدون آیکون | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۱۱ | Claude (وب) | همهٔ دکمه‌های پیوند یک‌شکل و هم‌اندازه شدند: آیکون کوچک + اسم (اپل‌موزیک، تیک‌تاک و یوتیوب هم به‌جای نشان بزرگ، آیکون کوچک از همان فایل رسمی). `site.css?v=4` برای دور زدن حافظهٔ مرورگر | تأیید علی، منتشر شد |
| ۲۰۲۶-۱۱-۲۹ | Claude (وب) | جدیدترین آهنگ عمومی کانال یوتیوب («مستیِ جانِ منی»، اجرای زنده با ارکستر) به ابتدای بخش «آهنگ‌ها» در `fa/music.html` اضافه شد | روی `draft`، منتظر تأیید علی |
| ۲۰۲۶-۱۱-۱۱ | Claude (وب) | کانال تلگرام «آهنگ زیبا موزیک» (`t.me/ahangzibamusic`، فقط بی‌کلام) در صفحهٔ خانه و موسیقی فارسی | روی `draft`، منتظر تأیید علی |
| ۲۰۲۶-۱۱-۲۹ | Claude (وب) | بخش «حمایت از دلگرافی‌ها» در `fa/music.html`: برچسب «به‌زودی» حذف شد و دکمهٔ واقعی PayPal (لینک Donate هاست‌شده، بدون نیاز به API/اعتبارنامه) جایگزین شد؛ آدرس: `paypal.com/donate/?hosted_button_id=NSVGTF2C25826` (حساب PayPal به‌نام «Delgraphyha») | روی `draft`، منتظر تأیید علی |
| ۲۰۲۶-۱۱-۲۹ | Claude (وب) | بخش «حمایت» در `de/music.html` و `en/music.html` (برند Wanderovlog) هم همین‌طور: برچسب «Demnächst/Coming soon» حذف و دکمهٔ PayPal Donate جایگزین شد؛ لینک جدا (`hosted_button_id=9QG2EMB9BJ5UN`، نام پروژه «Wanderovlog»، همان حساب PayPal) برای تفکیک آماری؛ صفحهٔ پرداخت برای اسپانسر هنوز «Delgraphyha» نشان می‌دهد چون PayPal فقط نام سازمان حساب را نشان می‌دهد، نه نام پروژه — علی تأیید کرد | روی `draft`، منتظر تأیید علی |

## نقطهٔ شروع جلسهٔ بعد
**۱۱ نوامبر:** ظاهر پاییزی، جدا شدن برندها (فارسی=دلگرافی‌ها، آلمانی/انگلیسی=Wanderovlog)، فیسبوک و آیکون‌های یک‌شکل منتشر شد. کارهای مانده: صفحهٔ Impressum و سرویس پرداخت برای بخش حمایت، پیوند کانال‌های تلگرام دیگر.

یادداشت قبلی (۱۰ نوامبر): علی گفت بقیهٔ کار برای فردا. ترتیب پیشنهادی: ظاهر پاییزی صفحهٔ خانه، صفحهٔ «Impressum» (علی «گِوِربه» دارد) و سرویس پرداخت برای بخش حمایت، پیوند کانال‌های تلگرام. پیام «رپد ۲۰۲۶» اسپاتیفای فقط تا ۱۳ نوامبر ممکن است (کار علی در اسپاتیفای، نه این مخزن).

## کارهای باز و ایده‌ها
- آیکون یوتیوب اضافه شد (`assets/icons/youtube-logo.png`، از بستهٔ رسمی). آیکون آمازون‌موزیک و تایدال هم اضافه شد. همهٔ آیکون‌ها کامل‌اند (فقط فایل‌هایی که علی از منبع برند فرستاد؛ خودمان لوگو نمی‌کشیم)
- فیسبوک دلگرافی‌ها (`facebook.com/delgraphyha`) در صفحه‌های فارسی (منتشر شد ۱۱ نوامبر).
- **قاعدهٔ برند:** فارسی = دلگرافی‌ها، آلمانی و انگلیسی = Wanderovlog. محتوای یکی را در زبان دیگری نگذارید.
- ظاهر پاییزی منتشر شد (۱۱ نوامبر). بعدی: همین حال‌وهوا در صفحه‌های دیگر (اختیاری).
- لوگو انجام شد. کاورهای واقعی آثار: علی فایل کاور یا قاب ویدیو بفرستد تا داخل `assets/` قرار بگیرد. **منتظر فایل از علی**
- حمایت مالی: انجام شد برای هر سه زبان (۲۹ نوامبر) — به‌جای برچسب «به‌زودی»، دکمهٔ PayPal Donate واقعی. دو صفحهٔ Donate جدا از همان حساب PayPal ساخته شد: یکی با نام پروژه «Delgraphyha» (`hosted_button_id=NSVGTF2C25826`) در `fa/music.html`، یکی با نام پروژه «Wanderovlog» (`hosted_button_id=9QG2EMB9BJ5UN`) در `de/music.html` و `en/music.html` — برای تفکیک آماری دو برند. توجه: PayPal به اسپانسرها «نام پروژه» را نشان نمی‌دهد، فقط «نام سازمان» حساب را (که «Delgraphyha» است)؛ پس صفحهٔ پرداخت هر دو لینک برای اسپانسر همان «Spenden an Delgraphyha» را نشان می‌دهد — علی این را پذیرفت. صفحهٔ «Impressum» هنوز ساخته نشده؛ قبل از تبلیغ گسترده‌تر حمایت مالی بررسی شود.
- عضویت در کانال‌های تلگرام (پیوند کانال‌ها لازم است). **منتظر تصمیم علی**
- پیش از هر بخش درآمدزا: بررسی نیاز به صفحهٔ «Impressum» (الزام قانونی در آلمان). فعلاً چنین صفحه‌ای وجود ندارد.
- بخش مدیریت برای اینکه علی خودش محتوا اضافه کند. **برنامه‌ریزی نشده**

## یادداشت همگام‌سازی سراسری — ۲۰۲۶-۱۲-۰۱
- `AGENTS.md` (سیاست سراسری همگام‌سازی) و `README.md` به این مخزن اضافه شدند.
- این بخش فقط یادداشت همگام‌سازی/مستندسازی است، نه گزارش کامل کار؛ از زمان «پایان کار ۱۰ نوامبر» بالاتر تا امروز کارهای واقعی زیادی (صفحهٔ سفارش، کارت‌ها، دکمهٔ حمایت، داستان دوم و چند دور بازطراحی بصری) روی این سایت انجام شده که هنوز در بخش «وضعیت فعلی» بالا ثبت نشده — نشست بعدی باید آن بخش را با وضعیت واقعی امروز جایگزین کند.

## 2026-12-18 - Unified shell (test version, not pushed)
- tools/build_shell.py regenerates header/footer from i18n/locales/*.json; tools/main_hashes_baseline.json proves <main> unchanged. Chat assets are generated from the app repo (tools/sync_chat_to_site.mjs there). _headers: only script-src self and connect-src app origin added. Backup tag: backup-before-unify-20261218 (on GitHub). Local commits 23bfeff, 2efb2b5.

## 2026-12-21 — owner-authorized main consolidation
- Combined the December 18/19 branch's tablet RTL overflow and contrast corrections and asset version 18 with the already-merged legal content. Verified all 24 changed HTML files are identical to the previous main after ignoring asset version numbers; no content or production app routing changed.
- Preview-only staging endpoint, CSP exception and widget selector intentionally excluded from production; main continues using the same production chat API and CSP. Earlier feature-branch preview records remain in Git history. This does not deploy the separate Worker or change its settings.
- Owner mandates direct main-only workflow; earlier draft-first rule is superseded. Cloudflare Pages may automatically publish the reviewed static site changes after the main ref update; verify actual deployment separately.


## 2026-12-28 — DELIOV & TOZI public introduction
- Owner requested public project introduction and a five-language funding-status section on the existing website. Added `#initiative` to the root `index.html` in FA/DE/EN/FR/ES. Existing music links, chat, CSP, and infrastructure unchanged. Static HTML only; no Worker/D1, new service, or external payment integration.
- Status explicitly pending verification and payments disabled. No bank details, payment collection, amounts, private financial data, or guaranteed returns published. Public descriptions distinguish development from future infrastructure. Existing DELIOV documentation and TOZI architecture reviewed; exact nine-page dossier not located.
- Checked HTML parser, five languages/directions, unique anchors, no inline JS/CSS, preservation of chat. GitHub root change independently re-read and verified. Cloudflare deployment status needs separate verification.

## 2026-12-30 — SEO: canonical, hreflang, sitemap (owner order, Search Console notice WNC-20237597)
- Added to all 28 public pages (root + 9 pages x en/de/fa): self-canonical on the clean URL (no .html, no parameters; `/?lang=de` now canonicalises to `/`), hreflang en/de/fa + x-default on the 27 language pages. Generated by `tools/seo_inject.py` (idempotent). New `sitemap.xml` (28 URLs with alternates) and `robots.txt` with the Sitemap line; nothing disallowed (all pages are public; `demo/` pages keep their own noindex). No privacy/contact text, chat, headers or private routes touched. Rollback: revert this commit. Checked before push: one canonical per page, sitemap = canonical set.

## 2027-01-02 — TOZI AI public page (owner missions fb9616241581 + 6a883891a0f7)
New /fa|de|en/tozi-ai (story, status, 8-stage roadmap, support by mailto partnerships@), /tozi-ai -> /en/tozi-ai, menu link on all language pages, banner on the home pages and "/". Texts live in tools/build_tozi_ai.py (then build_shell.py, seo_inject.py). Status figures are as of 2027-01-02. No payments, forms or data collection. Rollback: revert this commit.

## 2027-01-02 — TOZI AI page text rewrite (owner mission 966b7e649021)
Shorter partner-facing copy in fa/de/en, progress cards, one status sentence instead of repeated disclaimers, languages note (German proposed, under review), partnership section. No amounts or payments. Rollback: revert this commit.

## 2027-01-02 — owner-approved language goal and support stages (mission 2077764009e9)
Main model aims at English + German from the start (small English pilot first, Persian later); six support stages without amounts. Rollback: revert this commit.

## 2027-01-02 TOZI page: German raw data
fa/de/en tozi-ai updated (owner chat order), live, commit eceb186. Progress wording removed on owner order; shows 15.5 GB German (verified). Raise the number when the download finishes. Rollback: git revert eceb186.
