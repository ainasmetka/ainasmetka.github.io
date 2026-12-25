# Генерира статиите за новите функции, архива statii/index.html и картите в index.html (между <!--STATII--> и <!--/STATII-->).
# Данни: statii/posts.json. Пускане: python3 tools/statii.py (от корена на сайта).
import json, html, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = json.load(open(f'{R}/statii/posts.json', encoding='utf-8'))
P.sort(key=lambda p: (p['date'], p['slug']), reverse=True)
e = html.escape
M = ['януари','февруари','март','април','май','юни','юли','август','септември','октомври','ноември','декември']
def dt(d): y,m,dd = d.split('-'); return f'{int(dd)} {M[int(m)-1]} {y}'
HEAD = '''<!DOCTYPE html><html lang="bg"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t} — AI на сметка</title><meta name="description" content="{d}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;700&family=IBM+Plex+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style>:root{{color-scheme:light dark;--bg:light-dark(#f6f4ef,#0d1630);--ink:light-dark(#16223B,#eef2fb);--soft:light-dark(#5a6478,#a9b4cf);--card:light-dark(#fff,#15214a);--line:light-dark(#ddd8cc,#2a3a6b);--acc:light-dark(#c23b22,#E8B43A);--ok:#1F8A5B}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.65 "IBM Plex Sans",system-ui,sans-serif}}main{{max-width:720px;margin:0 auto;padding:24px 18px 80px}}a{{color:var(--acc)}}
.top{{font-size:14px;margin-bottom:28px}}.kick{{font-size:14px;color:var(--soft);margin:0 0 8px}}h1{{font-size:clamp(28px,5vw,42px);line-height:1.1;letter-spacing:-.02em;margin:0 0 14px}}h2{{font-size:21px;margin:30px 0 8px}}
.ans{{background:var(--card);border:1px solid var(--line);border-left:6px solid var(--ok);border-radius:12px;padding:16px 18px;font-size:19px;font-weight:500}}
ol,ul{{padding-left:22px}}li{{margin:6px 0}}.cta{{display:flex;flex-wrap:wrap;gap:10px;margin-top:34px;padding-top:20px;border-top:1px solid var(--line)}}
.cta a{{font-weight:700;text-decoration:none;padding:12px 18px;border-radius:10px;background:var(--acc);color:light-dark(#fff,#16223B)}}.cta a.s{{background:transparent;border:1px solid var(--line);color:var(--ink)}}
.list{{display:grid;gap:12px;margin-top:18px}}.it{{display:block;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;text-decoration:none;color:var(--ink)}}.it small{{color:var(--soft)}}.it b{{display:block;font-size:19px;margin:4px 0}}.it span{{color:var(--soft);font-size:15px}}</style></head><body><main>'''
def post(p):
    how = ''.join(f'<li>{e(x)}</li>' for x in p['how'])
    return HEAD.format(t=e(p['title']), d=e(p['lead'])) + f'''<p class="top"><a href="index.html">← Всички статии</a></p>
<p class="kick">{e(p['type'])} · {dt(p['date'])} · 1 мин четене</p><h1>{e(p['title'])}</h1><div class="ans">{e(p['lead'])}</div>
<h2>Какво е новото</h2><p>{e(p['what'])}</p><h2>Защо ти помага</h2><p>{e(p['why'])}</p><h2>Как да го пробваш</h2><ol>{how}</ol>
<div class="cta"><a href="../index.html#{p['anchor']}">{e(p['cta'])}</a><a class="s" href="https://www.youtube.com/@ainasmetka?sub_confirmation=1">Абонирай се</a></div></main></body></html>'''
def href(p, base): return base + (p.get('file') or p['slug'] + '.html')
for p in P:
    if not p.get('file'):
        open(f"{R}/statii/{p['slug']}.html", 'w', encoding='utf-8').write(post(p))
items = ''.join(f'<a class="it" href="{href(p,"")}"><small>{e(p["type"])} · {dt(p["date"])}</small><b>{e(p["title"])}</b><span>{e(p["lead"])}</span></a>' for p in P)
open(f'{R}/statii/index.html','w',encoding='utf-8').write(HEAD.format(t='Всички статии', d='Статии за новите функции на сайта и практични въпроси за AI в малкия бизнес.') +
  f'<p class="top"><a href="../index.html">← Към сайта</a></p><h1>Новото на сайта и въпросите за AI</h1><p>Всеки ден — статия за новата функция. Понякога — един практичен въпрос за 5 минути.</p><div class="list">{items}</div></main></body></html>')
Q = [p for p in P if p['type'] == 'Въпрос'][:3]; F = [p for p in P if p['type'] != 'Въпрос'][:6-len(Q)]  # първо въпросите, после новото
cards = ''.join(f'<a class="art" href="{href(p,"statii/")}"><small>{e(p["type"])} · {dt(p["date"])}</small><b>{e(p["title"])}</b><span>{e(p["lead"])}</span></a>' for p in Q+F)
f = f'{R}/index.html'; s = open(f, encoding='utf-8').read()
s = re.sub(r'<!--STATII-->.*?<!--/STATII-->', '<!--STATII-->' + cards + '<!--/STATII-->', s, flags=re.S)
open(f, 'w', encoding='utf-8').write(s); print(len(P), 'статии')
