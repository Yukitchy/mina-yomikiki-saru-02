# python3 tools/build.py → index.html。絵は out/ の ChatGPT 生成画像をそのまま使う。名前と説明は tools/notes.json
import html, json
U = 'https://yukitchy.github.io/mina-yomikiki-saru-02/'; E = html.escape; NOTES = json.load(open('tools/notes.json'))
CSS = '''*{box-sizing:border-box;margin:0}body{font:15px/1.7 "Hiragino Sans",system-ui,sans-serif;color:#111;background:#F7F5F3}
.wrap{max-width:1120px;margin:0 auto;padding:56px 24px 96px}h1{font-size:28px}.lead{color:#6A6559;margin:8px 0 40px;max-width:44em}
.card.cur{background:#EFECE6;margin:0 -24px;padding-left:24px;padding-right:24px}.card{border-top:1px solid #111;padding:32px 0 48px;display:grid;grid-template-columns:200px minmax(0,1fr);gap:32px}
.no{font:700 15px/1 system-ui;color:#B3261E}.name{font-size:20px;font-weight:700;margin:8px 0 6px}.note{color:#6A6559;font-size:14px;text-wrap:pretty}
.row{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;align-items:start}figure{display:flex;flex-direction:column;gap:8px}
figcaption{font-size:12px;color:#6A6559}.chk{aspect-ratio:1;background:repeating-conic-gradient(#e6e3de 0 25%,#fff 0 50%) 0 0/20px 20px;border:1px solid #E2E2E2}
.chk img,.tile img{width:100%;display:block}.tile{aspect-ratio:1;display:grid;place-items:center;background:#EAE7E1;padding:10%}
.sm{display:flex;align-items:end;gap:20px;padding:20px;border:1px solid #E2E2E2;background:#fff}.sm img{display:block}.dk{display:flex;align-items:end;gap:20px;margin-left:auto;padding:12px;border-left:1px solid #E2E2E2}
@media(max-width:760px){.card{grid-template-columns:minmax(0,1fr);gap:16px}.row{grid-template-columns:repeat(2,minmax(0,1fr))}.wrap{padding:32px 16px 64px}}'''
cards = ''.join(f'''<section class="card{' cur' if n==0 else ''}" id="a{n}"><div><div class="no">{"現行" if n==0 else f"案 {n}"}</div><div class="name">{E(NOTES[str(n)][0])}</div><p class="note">{E(NOTES[str(n)][1])}</p></div>
<div class="row"><figure><div class="chk"><img src="out/{n}.png" alt="案{n} 透過版"></div><figcaption>透過（正本）</figcaption></figure>
<figure><div class="tile"><img src="out/{n}-tile.png" alt="案{n} 地色つき"></div><figcaption>地色つき（アプリアイコン）</figcaption></figure>
<figure><div class="sm"><img src="out/{n}-180.png" width="60" height="60" alt=""><img src="out/{n}-32.png" width="32" height="32" alt=""><span class="dk"><img src="out/{n}.png" width="60" height="60" alt=""><img src="out/{n}.png" width="32" height="32" alt=""></span></div><figcaption>60 / 32px（アイコン｜透過）</figcaption></figure></div></section>''' for n in range(0, 6))
T = 'よみきき 猿のロゴ 右手5案'; D = '前ボードの1番をベースに、右手だけを「目を凝らして見ている」仕草に変えた5案。顔・色・耳に当てた左手はそのまま。'
open('index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>{T}</title><meta name="description" content="{D}"><meta property="og:title" content="{T}"><meta property="og:description" content="{D}">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}out/1-og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="out/1-32.png"><style>{CSS}</style></head><body><div class="wrap"><h1>{T}</h1>
<p class="lead">{D} 番号で選んでください。透過版が正本、地色つきは見せ方用です。</p>{cards}</div></body></html>''')
print('ok')
