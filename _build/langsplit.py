"""Split the multilingual page (all 4 languages in lang="xx" elements) into one page per language."""
import re

LANGS = ['fr', 'en', 'pt', 'de']
SITE = 'https://loranybeauty.ch'

TAG_RE = re.compile(r'<(/?)([a-zA-Z][a-zA-Z0-9]*)\b([^>]*?)(/?)>', re.S)
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr', 'use', 'path', 'circle', 'stop'}


def _skip_ranges(s):
    """Ranges of <script>, <style> and comments, where tags must not be touched."""
    out = []
    for m in re.finditer(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->', s, re.S):
        out.append((m.start(), m.end()))
    return out


def strip_other_langs(s, keep):
    skips = _skip_ranges(s)

    def in_skip(pos):
        for a, b in skips:
            if a <= pos < b:
                return True
        return False

    removals = []
    pos = 0
    tokens = [m for m in TAG_RE.finditer(s) if not in_skip(m.start())]
    i = 0
    while i < len(tokens):
        m = tokens[i]
        closing, name, attrs, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        lm = re.search(r'\blang="([a-z]{2})"', attrs)
        if not closing and name != 'html' and lm and lm.group(1) in LANGS and lm.group(1) != keep:
            if selfclose or name in VOID:
                removals.append((m.start(), m.end()))
                i += 1
                continue
            depth = 1
            j = i + 1
            while j < len(tokens) and depth:
                t = tokens[j]
                if t.group(2).lower() == name:
                    if t.group(1):
                        depth -= 1
                    elif not t.group(4):
                        depth += 1
                j += 1
            if depth:
                raise ValueError('unbalanced <%s> at %d' % (name, m.start()))
            removals.append((m.start(), tokens[j - 1].end()))
            i = j
            continue
        i += 1
    out = []
    last = 0
    for a, b in removals:
        out.append(s[last:a])
        last = b
    out.append(s[last:])
    return ''.join(out)


def absolutize(s):
    s = re.sub(r'(src|href)="assets/', r'\1="/assets/', s)
    s = s.replace('href="favicon.svg"', 'href="/favicon.svg"')
    return s


def hreflang_links(urls):
    lines = ['<link rel="alternate" hreflang="%s" href="%s%s">' % (l, SITE, urls[l]) for l in LANGS]
    lines.append('<link rel="alternate" hreflang="x-default" href="%s%s">' % (SITE, urls['fr']))
    return '\n'.join(lines)


LANG_JS_OLD = """  var saved=null; try{saved=localStorage.getItem('lorany-lang')}catch(e){}
  if(LANGS.indexOf(saved)<0){ var nl=(navigator.language||'').toLowerCase().slice(0,2); saved=LANGS.indexOf(nl)>-1?nl:'fr'; }
  document.querySelectorAll('.lang button').forEach(function(b){b.addEventListener('click',function(){setLang(b.dataset.set)})});
  setLang(saved);"""


def lang_js(page, urls, redirect):
    import json
    js = ["  var PAGE='%s', LURL=%s;" % (page, json.dumps(urls))]
    if redirect:
        # Only the French root page sends visitors to their language; search engines are never redirected.
        js.append("""  var saved=null; try{saved=localStorage.getItem('lorany-lang')}catch(e){}
  if(!/bot|crawl|spider|slurp|lighthouse|google|bing|yandex|duckduck|facebookexternal|whatsapp/i.test(navigator.userAgent||'')){
    var want=saved; if(LANGS.indexOf(want)<0){ var nl=(navigator.language||'').toLowerCase().slice(0,2); want=LANGS.indexOf(nl)>-1?nl:'fr'; }
    if(want!==PAGE){ location.replace(LURL[want]+location.hash); return; }
  }""")
    js.append("""  document.querySelectorAll('.lang button').forEach(function(b){b.addEventListener('click',function(){ var l=b.dataset.set; if(l===PAGE)return; try{localStorage.setItem('lorany-lang',l)}catch(e){} location.href=LURL[l]+location.hash; })});
  setLang(PAGE);""")
    return '\n'.join(js)
