# Idempotent SEO head injection + sitemap.xml for the static site. Run from the repo root: python3 tools/seo_inject.py
import io,os,re,subprocess,datetime
BASE='https://www.delgraphyha.com'; LANGS=['en','de','fa']; PAGES=['index','contact','impressum','music','order','privacy','shorts-factory','stories','terms','tozi-ai']
def clean(l,n): return f'{BASE}/{l}/' if n=='index' else f'{BASE}/{l}/{n}'
def lastmod(path):
    try: d=subprocess.check_output(['git','log','-1','--format=%cs','--',path],text=True).strip()
    except Exception: d=''
    return d or datetime.date.today().isoformat()
def inject(path,tags):
    s=io.open(path,encoding='utf8',newline='').read()
    s=re.sub(r'<link rel="canonical"[^>]*>|<link rel="alternate" hreflang=[^>]*>','',s)
    nl='\r\n' if '\r\n' in s else '\n'
    a='<meta charset="utf-8">'; assert s.count(a)==1,path
    s=s.replace(a,a+nl+tags,1); io.open(path,'w',encoding='utf8',newline='').write(s)
urls=[(BASE+'/','index.html')]
inject('index.html',f'<link rel="canonical" href="{BASE}/">')
for n in PAGES:
    for l in LANGS:
        f=f'{l}/{n}.html'; tags=f'<link rel="canonical" href="{clean(l,n)}">'+''.join(f'<link rel="alternate" hreflang="{a}" href="{clean(a,n)}">' for a in LANGS)+f'<link rel="alternate" hreflang="x-default" href="{clean("en",n)}">'
        inject(f,tags); urls.append((clean(l,n),f))
x=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for u,f in urls:
    alt=''
    m=re.match(r'(en|de|fa)/(.+)\.html',f)
    if m:
        n=m.group(2); alt=''.join(f'<xhtml:link rel="alternate" hreflang="{a}" href="{clean(a,n)}"/>' for a in LANGS)+f'<xhtml:link rel="alternate" hreflang="x-default" href="{clean("en",n)}"/>'
    x.append(f'<url><loc>{u}</loc><lastmod>{lastmod(f)}</lastmod>{alt}</url>')
x.append('</urlset>'); io.open('sitemap.xml','w',encoding='utf8',newline='\n').write('\n'.join(x)+'\n')
io.open('robots.txt','w',encoding='utf8',newline='\n').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
print(len(urls),'urls')
