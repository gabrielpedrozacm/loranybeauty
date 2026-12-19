"""Build the public pages from _build/index.multi.html (+ treatment pages).
Run from the repo root:  python3 _build/build.py
"""
import os, re, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from langsplit import LANGS, SITE, strip_other_langs, absolutize, hreflang_links, LANG_JS_OLD, lang_js

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_build', 'index.multi.html')

HOME = {'fr': '/', 'en': '/en/', 'pt': '/pt/', 'de': '/de/'}
LOCALE = {'fr': 'fr_CH', 'en': 'en_GB', 'pt': 'pt_PT', 'de': 'de_CH'}
DESC = {
    'fr': "L'Or Any Beauty (Lorany Beauty), institut de beauté à Genève : Hydrafacial, skincare et nettoyage de peau en profondeur, soins du visage, madérothérapie, drainage lymphatique et épilation à la cire chaude. Rue de Lyon 6, à deux pas de la gare Cornavin.",
    'en': "L'Or Any Beauty (Lorany Beauty), beauty studio in Geneva: Hydrafacial, skincare and deep skin cleansing, facials, wood therapy, lymphatic drainage, massage and hot wax hair removal. Rue de Lyon 6, steps from Cornavin station.",
    'pt': "L'Or Any Beauty (Lorany Beauty), instituto de beleza em Genebra: Hydrafacial, skincare e limpeza de pele em profundidade, tratamentos de rosto, maderoterapia, drenagem linfática, massagens e depilação com cera quente. Rue de Lyon 6, a dois passos da estação Cornavin.",
    'de': "L'Or Any Beauty (Lorany Beauty), Kosmetikstudio in Genf: Hydrafacial, Skincare und Tiefenreinigung der Haut, Gesichtsbehandlungen, Holztherapie, Lymphdrainage, Massagen und Haarentfernung mit Warmwachs. Rue de Lyon 6, wenige Schritte vom Bahnhof Cornavin.",
}


def write(path, html):
    full = os.path.join(ROOT, path.lstrip('/'))
    if full.endswith('/'):
        full += 'index.html'
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(html)
    return full


def localize_head(s, l, urls, desc):
    url = SITE + urls[l]
    s = s.replace('<html lang="fr">', '<html lang="%s" data-lang="%s">' % (l, l), 1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">\n%s' % (url, hreflang_links(urls)), s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, s, count=1)
    s = re.sub(r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="%s">' % LOCALE[l], s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', lambda m: '<meta name="description" content="%s">' % desc.replace('"', '&quot;'), s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: '<meta property="og:description" content="%s">' % desc.replace('"', '&quot;'), s, count=1)
    return s


def build_home(extra_links=None):
    src = open(SRC, encoding='utf-8').read()
    assert LANG_JS_OLD in src, 'language JS block not found'
    out = []
    for l in LANGS:
        s = strip_other_langs(src, l)
        s = localize_head(s, l, HOME, DESC[l])
        s = absolutize(s)
        s = s.replace(LANG_JS_OLD, lang_js(l, HOME, redirect=(l == 'fr')))
        if extra_links:
            s = extra_links(s, l)
        out.append(write(HOME[l], s))
    return out


if __name__ == '__main__':
    import treatments
    files = build_home(treatments.home_links)
    files += treatments.build_all(write)
    # sitemap
    urls = list(HOME.values()) + treatments.all_urls()
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for group in [HOME] + treatments.url_groups():
        for l in LANGS:
            sm.append('<url><loc>%s%s</loc>' % (SITE, group[l]))
            for l2 in LANGS:
                sm.append('  <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (l2, SITE, group[l2]))
            sm.append('  <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>' % (SITE, group['fr']))
            sm.append('</url>')
    sm.append('</urlset>')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')
    print('\n'.join(f.replace(ROOT, '') for f in files))
