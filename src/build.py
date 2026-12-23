import qrcode
B='https://shinu-easy.github.io/'
def qr(u):
    q=qrcode.QRCode(border=0,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(u); q.make(); m=q.get_matrix(); n=len(m)
    d=''.join(f'M{x} {y}h1v1h-1z' for y,r in enumerate(m) for x,v in enumerate(r) if v)
    return f'<svg class="qr" viewBox="-4 -4 {n+8} {n+8}" role="img" aria-label="QRコード：{u}" shape-rendering="crispEdges"><path fill="#fff" d="M-4-4h{n+8}v{n+8}h-{n+8}z"/><path fill="#111" d="{d}"/></svg>'
A=[dict(id='nenga',g='賀',n='はじめての年賀状',u=B+'hajimete-nengajo/',
 lead='外国にルーツを持つ生徒が、年賀状の文化を知り、実際に1枚書くまで。',
 f=[('向いている授業','日本語・国語（夜間中学、日本語クラス）'),('時間のめやす','2コマ（指導案あり）'),('ことば','やさしい日本語＋6言語（英・中・ベトナム・ネパール・ミャンマー・ベンガル）')],
 how=['「先生へ」のタブで、流れと準備物を見る','「書く」で文を選ぶと、見本のはがきができる','はがきの大きさで印刷するか、本物のはがきに書き写す'],
 ex=[('指導案（PDF・1枚）',B+'hajimete-nengajo/textbook/nengajo-lesson-plan.pdf'),('ワークシート 日＋英（PDF）',B+'hajimete-nengajo/worksheets/nengajo-worksheet-en.pdf'),('ワークシート 日＋中（PDF）',B+'hajimete-nengajo/worksheets/nengajo-worksheet-zh.pdf')],
 note='ベトナム語・ネパール語・ミャンマー語・ベンガル語は、母語話者が確認する前の試訳です。元日に届く差出しのめやすは12月27日です（2027年用、日本郵便）。',mb='約0.5MB'),
 dict(id='kanbun',g='春',n='中学漢文・漢詩 クロスリンガル・ハブ',u=B+'kanbun-kanshi-hub/',
 lead='中学校の漢文・漢詩10作品を、白文・訓読文・書き下し文・現代語訳で見比べる。',
 f=[('向いている授業','中学国語（1〜3年の漢文・漢詩）'),('時間のめやす','導入の5分から、1作品で1コマまで（案）'),('ことば','日本語・英語・現代中国語')],
 how=['作品を選び、電子黒板で白文だけを映す','返り点パズルで、読む順番を考えさせる','朗読を聞き、鑑賞カードの問いで話し合う'],
 ex=[('春暁を開く',B+'kanbun-kanshi-hub/?u=shungyou'),('矛盾を開く',B+'kanbun-kanshi-hub/?u=moujun'),('論語を開く',B+'kanbun-kanshi-hub/?u=rongo')],
 note='読み方は光村図書『国語1〜3』の前の版（令和2年検定）に合わせています。今お使いの教科書と違うところがないか、先に確かめてください。',mb='約3MB'),
 dict(id='hitsujun',g='書',n='漢字 筆順れんしゅう',u=B+'kanji-hanzi-drill/',
 lead='常用漢字2136字の筆順を、1画ずつ見て、なぞって、書く。',
 f=[('向いている授業','国語・日本語（小学校の漢字から中学まで）'),('時間のめやす','授業のはじめの5分（案）'),('ことば','日本語（中国語から学ぶコースは日中併記）')],
 how=['学年か検索で字を選び、筆順を再生する','「なぞる」で、1画ずつ判定を受けながら書く','書き順練習のプリントを作って印刷する'],
 ex=[('「学」の筆順を開く',B+'kanji-hanzi-drill/?k=%E5%AD%A6'),('「学」をなぞる',B+'kanji-hanzi-drill/?k=%E5%AD%A6&amp;m=trace')],
 note='ファイルが大きいので、大勢で一度に開くと時間がかかることがあります。授業の前に一度開いておくと安心です。',mb='約11MB')]
def sec(a):
    return f'''<section class="app {a['id']}" id="{a['id']}"><div class="pic" aria-hidden="true"><span>{a['g']}</span></div><div class="txt">
<h2>{a['n']}</h2><p class="lead">{a['lead']}</p>
<div class="go"><a class="btn" href="{a['u']}" target="_blank" rel="noopener">アプリを開く</a><button type="button" class="btn sub" data-u="{a['u']}">URLをコピー</button></div>
<p class="url">{a['u']}</p>
<dl>{''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k,v in a['f'])}</dl>
<h3>授業での使い方</h3><ol>{''.join(f'<li>{h}</li>' for h in a['how'])}</ol>
<p class="ex">{''.join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in a['ex'])}</p>
<p class="note">{a['note']}</p></div><figure>{qr(a['u'].replace('&amp;','&'))}<figcaption>{a['mb']}</figcaption></figure></section>'''
css='''
:root{color-scheme:light dark;--bg:light-dark(#fff,#17130f);--ink:light-dark(#1b1613,#f4ede4);--mute:light-dark(#5b514a,#c3b7aa);--line:light-dark(#d9cfc4,#463c33);--red:#b92b1f;--a:light-dark(#a3241a,#ff9a86)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.75 "BIZ UDPGothic","Hiragino Kaku Gothic ProN","Yu Gothic UI",Meiryo,sans-serif;overflow-x:clip}
a{color:var(--a)}h1,h2,h3,p,dl,ol,figure{margin:0}.in{max-width:1180px;margin:auto;padding-inline:max(5vw,16px)}
:focus-visible{outline:3px solid #1c6fb5;outline-offset:3px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
.top{background:var(--red);color:#fff;padding-block:clamp(28px,5vw,56px)}.top h1{font-size:clamp(32px,5vw,50px);line-height:1.2}.top p{max-width:60em;margin-top:12px}.top nav{display:flex;flex-wrap:wrap;gap:10px;margin-top:20px}.top nav a{color:#fff;border:2px solid #fff;border-radius:8px;padding:8px 16px;text-decoration:none;min-height:44px}
.app{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr) 150px;border-bottom:1px solid var(--line)}
.pic{display:grid;place-items:center;color:#fff;overflow:hidden}.pic span{font:600 clamp(150px,20vw,240px)/1 "Klee One","UD Digi Kyokasho N-R","YuKyokasho",serif}
.nenga .pic{background:#d8432f}.kanbun .pic{background:#d77a93}.hitsujun .pic{background:#2d2a28}
.txt{padding:clamp(24px,3.5vw,44px) clamp(18px,3vw,40px)}h2{font-size:clamp(24px,3vw,32px);line-height:1.35}.lead{font-size:18px;margin-top:6px}
.go{display:flex;flex-wrap:wrap;gap:12px;margin-top:18px}.btn{display:inline-block;font:inherit;font-weight:700;min-height:48px;padding:9px 22px;border-radius:8px;border:2px solid var(--red);background:var(--red);color:#fff;text-decoration:none;cursor:pointer}.sub{background:transparent;color:var(--a);border-color:var(--a)}
.url{font-size:14px;color:var(--mute);overflow-wrap:anywhere;margin-top:8px;user-select:all}
dl{margin-top:18px;border-top:1px solid var(--line)}dl div{display:grid;grid-template-columns:8.5em minmax(0,1fr);gap:12px;border-bottom:1px solid var(--line);padding:7px 0;font-size:16px}dt{color:var(--mute)}dd{margin:0}
h3{font-size:18px;margin-top:20px}ol{padding-left:1.5em;margin-top:4px}.ex{display:flex;flex-wrap:wrap;gap:6px 20px;margin-top:12px}.ex a{padding:8px 0}.note{font-size:15px;line-height:1.7;color:var(--mute);margin-top:12px}
figure{padding:clamp(24px,3.5vw,44px) 20px 0 0;text-align:center}.qr{width:130px;height:130px;display:block}figcaption{font-size:14px;color:var(--mute);width:130px;margin-top:4px}
.foot{padding-block:clamp(28px,4vw,48px)}.foot h2{font-size:24px}.foot ul{margin:10px 0 0;padding-left:1.3em;max-width:52em}.foot li+li{margin-top:6px}.foot small{display:block;margin-top:20px;font-size:14px;color:var(--mute)}
@media(max-width:860px){.app{grid-template-columns:1fr 130px}.pic{grid-column:1/-1;height:150px}.pic span{font-size:128px}.txt{padding-right:12px}figure{padding-right:16px}.qr,figcaption{width:112px}.qr{height:112px}}
@media(max-width:560px){.app{grid-template-columns:1fr}.txt{padding-right:18px}figure{display:flex;gap:14px;align-items:center;padding:0 18px 24px}dl div{grid-template-columns:7em minmax(0,1fr)}}
@media print{@page{size:A4;margin:9mm 11mm}:root{color-scheme:light!important}body{font-size:9.6pt;line-height:1.4;-webkit-print-color-adjust:exact;print-color-adjust:exact}.in{padding:0}.top{background:none;color:#000;padding:0 0 3mm;border-bottom:.6mm solid var(--red)}.top h1{font-size:19pt}.top p{margin-top:1mm}.top nav,.go,.ex{display:none}
.app{grid-template-columns:23mm 1fr 32mm;break-inside:avoid;padding:2.2mm 0}.pic{grid-column:auto;height:auto}.pic span{font-size:17mm}.txt{padding:0 4mm}h2{font-size:14pt}.lead{font-size:10pt;margin:0}.url{font-size:9pt;margin:0;color:#000}dl{margin-top:1.5mm}dl div{padding:.6mm 0;font-size:9pt;grid-template-columns:26mm 1fr}h3{font-size:10pt;margin-top:1.5mm}ol{margin:0}.note{font-size:8.2pt;line-height:1.45;margin-top:1mm}figure{display:block;padding:0}.qr{width:30mm;height:30mm}figcaption{width:30mm;font-size:8pt}.foot{padding:3mm 0 0}.foot h2{font-size:11pt}.foot ul{margin:0;max-width:none}.foot li+li{margin:0}.foot small{margin-top:1.5mm;font-size:8pt}}
'''
html=f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><title>授業で使えるアプリ集</title>
<meta name="claude:search" content="先生が授業で使う、ブラウザで動く国語・日本語のアプリ3つのリンク集。年賀状、漢文・漢詩、漢字の筆順のアプリを、向いている授業・使い方・QRコードつきで紹介し、URLをコピーできる。大きな漢字1字の色面が並ぶ、A4・1枚に印刷もできるページ。">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=BIZ+UDPGothic:wght@400;700&family=Klee+One:wght@600&display=swap"><style>{css}</style></head><body>
<header class="top"><div class="in"><h1>授業で使えるアプリ集</h1><p>国語・日本語の授業で使える、自作のアプリです。ブラウザで開くだけで使えます。登録も費用も要りません。</p><nav aria-label="アプリ"><a href="#nenga">年賀状</a><a href="#kanbun">漢文・漢詩</a><a href="#hitsujun">漢字の筆順</a></nav></div></header>
<main>{''.join(map(sec,A))}</main>
<footer class="foot in"><h2>使う前に</h2><ul>
<li>生徒用の端末では、フィルタで開けないことがあります。そのときは、先生の画面を映すか、印刷して使ってください。</li>
<li>入力した内容は、使ったブラウザの中にだけ保存され、外部には送信されません。共用の端末には、生徒の名前や住所を残さないでください。</li>
<li>学校教育での利用と、ご自身の学習での利用は自由です。商用で使うときは、作者へご一報ください。</li></ul>
<small>© 上野振宇　2026年12月23日 作成</small></footer>
<script>{{
for(const b of document.querySelectorAll('[data-u]'))b.addEventListener('click',async()=>{{
 let ok=false;try{{await navigator.clipboard.writeText(b.dataset.u);ok=true}}catch(e){{const r=document.createRange(),s=getSelection();r.selectNodeContents(b.closest('.txt').querySelector('.url'));s.removeAllRanges();s.addRange(r);try{{ok=document.execCommand('copy')}}catch(_){{}}}}
 b.textContent=ok?'コピーしました':'下のURLを長押しでコピー';setTimeout(()=>b.textContent='URLをコピー',2500)}})
}}</script></body></html>'''
open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','index.html'),'w',encoding='utf8').write(html); print(len(html))
