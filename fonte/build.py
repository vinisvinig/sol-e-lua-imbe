# Gera ../site/ (pronto pro GitHub Pages) a partir de index.src.html
# - baixa as fontes do Google (só latin) para site/assets/fonts e troca o <link> por @font-face local
# - copia ../assets/*.webp usados, og.jpg e (se existir) assets/musica.mp3
# - escreve robots.txt, sitemap.xml, .nojekyll
# Uso: python3 build.py
import re, os, shutil, urllib.request, datetime
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(D); O = R + '/site'
URL = 'https://vinisvinig.github.io/sol-e-lua-imbe/'
src = open(D + '/index.src.html').read()
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA)).read()
css_url = re.search(r'<link rel="stylesheet" href="(https://fonts.googleapis.com[^"]+)"', src).group(1).replace('&amp;', '&')
css = get(css_url).decode()
blocos = re.findall(r'/\* latin \*/\s*(@font-face\s*{[^}]*})', css)
shutil.rmtree(O, ignore_errors=True); os.makedirs(O + '/assets/fonts')
nomes = {}
for b in blocos:
    u = re.search(r'url\((https://[^)]+)\)', b).group(1)
    if u in nomes: continue
    fam = 'bricolage' if 'Bricolage' in b else 'jakarta'
    est = 'italic' if 'italic' in b else 'normal'
    nomes[u] = f'{fam}-{est}-{len(nomes)}.woff2'
    open(O + '/assets/fonts/' + nomes[u], 'wb').write(get(u))
fontes = '\n'.join(re.sub(r'url\((https://[^)]+)\)', lambda m: 'url(assets/fonts/' + nomes[m.group(1)] + ')', b) for b in blocos)
pre = ''.join(f'<link rel="preload" href="assets/fonts/{n}" as="font" type="font/woff2" crossorigin>\n' for u, n in nomes.items() if 'bricolage' in n)
s = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', src)
s = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>', lambda m: pre + '<style>' + fontes + '</style>', s)
open(O + '/index.html', 'w').write(s)
usados = set(re.findall(r'assets/([\w-]+\.webp)', s)) | set(re.findall(r"\['([\w-]+)','", s) and [x + '.webp' for x in re.findall(r"\['([\w-]+)','", s)])
for f in sorted(usados): shutil.copy(R + '/assets/' + f, O + '/assets/' + f)
if os.path.exists(R + '/assets/musica.mp3'): shutil.copy(R + '/assets/musica.mp3', O + '/assets/musica.mp3')
shutil.copy(R + '/og.jpg', O + '/og.jpg')
for g in __import__('glob').glob(R + '/google*.html'): shutil.copy(g, O + '/')
shutil.copytree(R + '/assets/logo', O + '/assets/logo')
open(O + '/.nojekyll', 'w').write('')
open(O + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n')
hoje = datetime.date.today().isoformat()
open(O + '/sitemap.xml', 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}</loc><lastmod>{hoje}</lastmod></url></urlset>\n')
tot = sum(os.path.getsize(os.path.join(a, f)) for a, _, fs in os.walk(O) for f in fs)
print('site ok:', len(s) // 1024, 'KB html,', len(usados), 'imagens,', tot // 1024, 'KB total, fontes', list(nomes.values()))
