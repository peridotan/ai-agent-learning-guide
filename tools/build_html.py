import re,json,pathlib,html
D=pathlib.Path(__file__).resolve().parent.parent
data=json.loads((D/'lessons.json').read_text(encoding='utf-8'))
src={}
for line in (D/'primary-sources.md').read_text(encoding='utf-8').splitlines():
 if re.match(r'\| P\d\d',line):
  p=line.split('|')[1].strip(); links=re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)',line);src[p]=links
esc=html.escape
def body(s,topic):
 s=esc(s)
 return re.sub(r'\[(P\d\d(?:[^\]]*?)?)\]',lambda m:'<span class="ref">'+re.sub(r'P\d\d',lambda n:f'<a href="#{topic}-source-{n.group(0)}" data-ref="{n.group(0)}">{n.group(0)}</a>',m.group(1))+'</span>',s)
curr={r[0]:r for r in re.findall(r'^\| (\d\d-\d\d) \| ([●○]) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$',(D/'curriculum-review.md').read_text(encoding='utf-8'),re.M)}
def level(x):return '基礎' if curr[x['id']][1]=='●' else '発展'
route_data=sorted(data,key=lambda x:(level(x)!='基礎',x['id']))
titles={x['id']:x['title'] for x in data}
def prerequisites(x):
 pre=curr[x['id']][-1]
 if pre=='-':return '前提テーマなし'
 return ' ／ '.join(f'<a href="#{id}" data-topic="{id}">{esc(titles[id])}</a>' for id in pre.split(','))
groups={}
for x in data:groups.setdefault(x['part'],[]).append(x)
nav=''.join(f'<details class="chapter" {"open" if i==0 else ""}><summary>{esc(part)}</summary>'+''.join(f'<a href="#{x["id"]}" data-topic="{x["id"]}"><span class="leveltag">{level(x)}</span><span>{esc(x["title"])}</span></a>' for x in xs)+'</details>' for i,(part,xs) in enumerate(groups.items()))
select='<label for="topic-select">教材を選ぶ</label><select id="topic-select"><option value="">テーマを選択</option>'+''.join(f'<optgroup label="{esc(part)}">'+''.join(f'<option value="{x["id"]}">{level(x)}：{esc(x["title"])}</option>' for x in xs)+'</optgroup>' for part,xs in groups.items())+'</select>'
allids={x['id'] for x in data}
def related(x):
 return ' ／ '.join(f'<a href="#{r[:5]}" data-topic="{r[:5]}">{esc(r)}</a>' if r[:5] in allids else esc(r)+'（発展・未制作）' for r in x['related'].split('／') if r)

articles=[]
for i,x in enumerate(route_data):
 a=[f'<article id="{x["id"]}" aria-labelledby="heading-{x["id"]}" data-view="lesson" hidden>',f'<div class="crumb">{x["part"]} <span>／</span> {level(x)} {(i % 36)+1}/36</div>', f'<h1 id="heading-{x["id"]}" tabindex="-1">{esc(x["title"])}</h1>',f'<p class="lead">{esc(x["lead"])}</p>',f'<p class="goal"><b>学習目標</b> {esc(x["goal"])}</p>', ];
 if curr[x['id']][-1]!='-':a.append(f'<p class="prereq-top"><b>前提テーマ：</b> {prerequisites(x)}</p>')
 a.append('<aside class="essentials"><h2>このテーマの要点</h2><ul>')
 a += [f'<li>{esc(t)}</li>' for t in x['take']]
 a+=['</ul></aside>','<nav class="local" aria-label="テーマ内目次">']
 for name,anchor in [('本文','reading'),('比較・設計例','compare'),('理解度チェック','check'),('関連・出典','sources')]:a.append(f'<a href="#{x["id"]}-{anchor}">{name}</a>')
 if i>0:a.append(f'<a class="prevtop" href="#{route_data[i-1]["id"]}" data-topic="{route_data[i-1]["id"]}">← 前へ</a>')
 if i<len(route_data)-1:a.append(f'<a class="nexttop" href="#{route_data[i+1]["id"]}" data-topic="{route_data[i+1]["id"]}">{'発展編へ →' if i==35 else '次へ →'}</a>')
 a+=['</nav>',f'<section id="{x["id"]}-reading" class="reading">']
 for title,p in x['sections']:a += [f'<h2>{esc(title)}</h2>',f'<p>{body(p,x["id"])}</p>']
 a+=['</section>',f'<section id="{x["id"]}-compare"><h2>比較・設計例</h2><p class="muted">焼き菓子店の架空事例を用いた教材独自の整理</p><div class="table-wrap"><table><thead><tr>']
 h,rows=x['table'];a+= [f'<th scope="col">{esc(t)}</th>' for t in h]+['</tr></thead><tbody>']
 for row in rows:a+=['<tr>']+[f'<{"th scope=row" if j==0 else "td"}>{esc(t)}</{"th" if j==0 else "td"}>' for j,t in enumerate(row)]+['</tr>']
 a+=['</tbody></table></div></section>',f'<section id="{x["id"]}-check"><h2>理解度チェック</h2><p class="muted">まず自分の答えを考えてから、解答と理由を確認してください。</p>']
 for j,(q,ans) in enumerate(x['quiz'],1):a += [f'<div class="question"><p><b>問{j}.</b> {esc(q)}</p><details><summary>解答と理由を見る</summary><p>{esc(ans)}</p></details></div>']
 a+=['</section>',f'<section id="{x["id"]}-sources"><h2>関連テーマと出典</h2><p class="muted">前提テーマ</p><p>{prerequisites(x)}</p><p class="muted">関連テーマ</p><p>{related(x)}</p><p class="muted">一次情報の基準確認日：2026-12-30（一部2027-01-01再照合）。仕様版や対象範囲は各原典を確認してください。↗ のリンクは別タブで開きます。</p><ul class="sources">']
 for p in x['refs']:
  a.append(f'<li id="{x["id"]}-source-{p}"><b>{p}</b> '+' ／ '.join(f'<a href="{esc(url)}" target="_blank" rel="noopener noreferrer">{esc(label)} ↗</a>' for label,url in src[p])+'</li>')
 if x['id'] in ('05-02','05-04','05-05'):a.append('<li><b>版の補足</b> <a href="https://modelcontextprotocol.io/specification/2026-07-28/changelog" target="_blank" rel="noopener noreferrer">2026-07-28版の変更履歴 ↗</a>（基準版の説明と区別。<a href="#05-04" data-topic="05-04">05-04の差分説明</a>）</li>')
 a+=['</ul></section>','<footer class="next">']
 if i>0:a.append(f'<a href="#{route_data[i-1]["id"]}" data-topic="{route_data[i-1]["id"]}">← {esc(route_data[i-1]["title"])}</a>')
 if i<len(route_data)-1:a.append(f'<a href="#{route_data[i+1]["id"]}" data-topic="{route_data[i+1]["id"]}">{esc(route_data[i+1]["title"])} →</a>')
 a+=['</footer></article>'];articles.append('\n'.join(a))
css='''*{box-sizing:border-box}html{scroll-padding-top:82px}body{margin:0;background:#f6f8fa;color:#202d35;font-family:system-ui,-apple-system,"Yu Gothic",Meiryo,sans-serif;font-size:16px;line-height:1.85}a{color:#155f69;text-decoration:underline;text-underline-offset:3px}a:hover{color:#0b4148}a:focus-visible,summary:focus-visible{outline:3px solid #b45c00;outline-offset:4px}header{background:#fff;border-bottom:1px solid #d6e0e2;position:sticky;top:0;z-index:2;display:flex;align-items:center;justify-content:space-between;padding:12px 32px;gap:16px;min-height:64px}.brand{font-size:20px;font-weight:750;letter-spacing:-.3px;color:#173f45}.sub{color:#52636c;font-size:13px}.layout{display:grid;grid-template-columns:268px minmax(0,1fr);gap:0;max-width:1440px;margin:auto;align-items:start}aside.sidebar{padding:24px 20px;position:sticky;top:64px;max-height:calc(100vh - 64px);overflow:auto}.sidebar h2{font-size:15px;margin:0 0 9px;color:#52636c}.topicnav{display:grid;gap:7px}.topicnav a{display:block;padding:12px;border-radius:6px;color:#28383e;text-decoration:none;border:1px solid transparent;line-height:1.5;overflow-wrap:anywhere}.topicnav a:hover{background:#edf2f3}.topicnav a[aria-current="page"]{background:#e2f0ef;border-color:#7bb0ad;color:#104b4e;font-weight:700}.topicnav small{display:block;font-size:12px;color:#4c6468;margin-bottom:3px}.topicnav span{font-size:15px}.sidebar p{font-size:13px;color:#52636c;margin-top:20px}.main{padding:30px clamp(20px,5vw,70px) 65px;border-left:1px solid #dce4e5;background:white;min-height:calc(100vh - 64px)}article{max-width:890px;margin:0 auto}.crumb{font-size:13px;color:#52636c}.crumb span{color:#879b9d}h1{font-size:clamp(26px,3vw,38px);line-height:1.35;margin:10px 0 14px;letter-spacing:-.025em;overflow-wrap:anywhere}.lead{font-size:18px;line-height:1.8;margin:0 0 16px;color:#233a42}.goal{margin:0 0 22px;padding:12px 16px;border-left:3px solid #458681;background:#f4f8f8}.goal b{color:#1d625f;margin-right:8px}.essentials{background:#f0f6f5;border:1px solid #cadfdc;border-radius:8px;padding:15px 22px;margin-bottom:20px}.essentials h2{border:0;margin:0;font-size:18px}.essentials ul{margin:6px 0 0;padding-left:22px;line-height:1.8}.local{display:flex;flex-wrap:wrap;gap:10px 25px;padding:12px 0;border-bottom:1px solid #cbd8dd;font-size:14px}.local a{font-weight:650}.reading h2,section>h2{font-size:22px;line-height:1.45;margin:32px 0 12px;color:#173f45}.reading p{margin:0 0 18px}.ref{font-size:.82em;white-space:normal;color:#52636c}.ref a{font-weight:650}.table-wrap{overflow:auto}table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.6;table-layout:fixed}th,td{border:1px solid #cbd8dd;padding:12px;text-align:left;vertical-align:top;overflow-wrap:anywhere}thead th{background:#edf4f4;color:#173f45}tbody th{background:#f8fafb;font-weight:650}th:first-child{width:30%}.muted{font-size:14px;color:#52636c}.question{border-top:1px solid #d6e0e2;padding:10px 0 15px}.question p{margin:7px 0}summary{color:#155f69;cursor:pointer;font-weight:650;min-height:36px;padding:6px 0}details p{background:#f2f6f6;padding:12px 16px}.sources{padding-left:22px;overflow-wrap:anywhere}.sources li{margin:8px 0}.next{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;border-top:1px solid #d6e0e2;padding-top:20px;margin-top:32px}.skip{position:absolute;left:-9999px}.skip:focus{position:fixed;left:12px;top:8px;background:#fff;padding:8px;z-index:5}[hidden]{display:none!important}@media(max-width:760px){header{position:static;display:block;padding:10px 16px;min-height:0}.brand{font-size:18px}.layout{display:block}.sidebar{position:static!important;max-height:none!important;padding:14px 16px!important;border-bottom:1px solid #d6e0e2}.topicnav{grid-template-columns:1fr}.sidebar p{display:none}.topicnav a{padding:9px 12px}.main{border-left:0;padding:20px 16px 40px}.lead{font-size:17px}.essentials{padding:12px 15px}.local{gap:8px 18px}html{scroll-padding-top:12px}th,td{padding:8px 6px;font-size:13px}}'''
css += """ .prereq-top{font-size:14px;line-height:1.6;margin:-10px 0 16px;overflow-wrap:anywhere}.prereq-top b{color:#52636c;font-weight:600}.prereq-top a{display:inline-block} table:has(th:nth-child(5)) th:first-child{width:20%} .layout{grid-template-columns:310px minmax(0,1fr)}.sidebar{scrollbar-width:thin}.topicnav{gap:3px}.chapter{border-bottom:1px solid #dce4e5}.chapter summary{font-size:14px;line-height:1.5;color:#28383e;min-height:38px;padding:9px 5px}.chapter a{margin-left:9px;padding:8px 11px;font-size:14px}.chapter a span{font-size:14px}.chapter a .leveltag{display:inline-block;color:#44636b;font-weight:650;font-size:11px;margin-right:8px;vertical-align:1px}.mobile-select{display:none}.prevtop{margin-left:auto}.sidebar .subnote{line-height:1.5} @media(max-width:760px){.topicnav{display:none}.sidebar h2,.sidebar .subnote{display:none}.mobile-select{display:grid;gap:4px}.mobile-select label{font-weight:650;font-size:14px}.mobile-select select{font:inherit;border:1px solid #819b9e;border-radius:5px;background:white;color:#202d35;padding:8px;width:100%;min-height:44px}.prevtop{margin-left:0}.local{gap:8px 14px}} select:focus-visible{outline:3px solid #b45c00;outline-offset:3px} """

gloss=[]
for line in (D/'glossary.md').read_text(encoding='utf-8').splitlines():
 if not line.startswith('| ') or line.startswith('| 用語'):continue
 term,definition,targets=[v.strip() for v in line.strip('|').split('|')]
 gloss.append((term,definition,targets.split('、')))
toc='<section id="toc" data-view="toc"><h1 tabindex="-1">AI Agentを体系的に学ぶ</h1><p class="lead">AI Agentの仕組みから、安全な設計・運用・導入判断まで。基礎36テーマと発展36テーマを順に学ぶことも、関心のあるテーマから読むこともできます。</p><div class="start-links"><a href="#01-01">基礎編から学ぶ</a><a href="#01-04">発展編から学ぶ</a></div><h2>全12編・72テーマ</h2><div class="toc-grid">'
for part,xs in groups.items():
 toc+=f'<section class="toc-card"><h3>{esc(part)}</h3><ul>'+''.join(f'<li><a href="#{x["id"]}"><span class="toc-level">{level(x)}</span>{esc(x["title"])}</a></li>' for x in xs)+'</ul></section>'
toc+='</div></section>'
g='<section id="glossary" data-view="glossary" hidden><h1 tabindex="-1">用語索引</h1><p class="lead">用語の短い説明と対応教材を確認できます。詳細と出典はリンク先の教材を参照してください。</p><dl class="glossary-list">'
for term,definition,targets in sorted(gloss,key=lambda x:x[0].casefold()):
 g+=f'<dt>{esc(term)}</dt><dd>{esc(definition)}<div class="glossary-links">'+ ' ／ '.join(f'<a href="#{i}">{esc(titles[i])}</a>' for i in targets)+'</div></dd>'
g+='</dl></section>'
search='<section id="search" data-view="search" hidden><h1 tabindex="-1">教材を検索</h1><p id="result-count" role="status"></p><ul id="results" class="results"></ul></section>'
idx=[dict(id=x['id'], title=x['title'],goal=x['goal'],part=x['part'],level=level(x), aliases=' '.join(term+' '+definition for term,definition,targets in gloss if x['id'] in targets),text=' '.join([x['lead'],*x['take'],*[' '.join(y) for y in x['sections']],*[' '.join(y) for y in x['quiz']],*[' '.join(y) for y in x['table'][1]]])) for x in data]
data_js=json.dumps(idx,ensure_ascii=False).replace('<','\\u003c').replace('&','\\u0026')
css+="""
.local .nexttop{background:#155f69;color:#fff;padding:7px 13px;border-radius:5px;text-decoration:none;font-weight:700}.local .nexttop:hover{background:#0b4148}.local .nexttop:focus-visible{outline-offset:3px}

:root{--header-height:64px}html{scroll-padding-top:calc(var(--header-height) + 12px)}header{flex-wrap:wrap;gap:10px 18px;padding:10px 24px}.brand{text-decoration:none;white-space:nowrap}.header-nav{display:flex;gap:14px;align-items:center}.header-nav a{font-size:15px;font-weight:650;white-space:nowrap}.header-nav a[aria-current=page]{color:#173f45;text-decoration-thickness:3px}.search-form{display:flex;gap:6px;align-items:center;min-width:0}.search-form input{min-width:0;width:clamp(120px,20vw,260px);font:inherit;line-height:1.4;border:1px solid #819b9e;border-radius:5px;padding:9px;color:#202d35;background:#fff}.search-form button,.start-links a{font:inherit;font-weight:650;background:#155f69;color:#fff;border:1px solid #155f69;border-radius:6px;padding:8px 14px;text-decoration:none;cursor:pointer;line-height:1.4}.search-form button:hover,.start-links a:hover{background:#0b4148}.search-form input:focus-visible,.search-form button:focus-visible{outline:3px solid #b45c00;outline-offset:3px}.sidebar{top:var(--header-height);max-height:calc(100vh - var(--header-height))}.main{min-height:calc(100vh - var(--header-height));min-width:0}.main>[data-view]{max-width:890px;margin:0 auto}.start-links{display:flex;flex-wrap:wrap;gap:12px;margin:20px 0 30px}.start-links a:nth-child(2){background:white;color:#155f69}.toc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}.toc-card{border:1px solid #d6e0e2;border-radius:8px;padding:14px 15px;min-width:0}.toc-card h3{font-size:16px;line-height:1.5;margin:0 0 10px;color:#173f45}.toc-card ul{margin:0;padding:0;list-style:none}.toc-card li{border-top:1px solid #edf2f3}.toc-card a{display:flex;gap:8px;align-items:baseline;padding:8px 0;font-size:14px;line-height:1.5;overflow-wrap:anywhere}.toc-level{flex:none;color:#52636c;font-size:12px}.glossary-list dt{font-weight:750;padding-top:12px;border-top:1px solid #dce4e5}.glossary-list dd{margin:4px 0 14px;overflow-wrap:anywhere}.glossary-links{font-size:14px;margin-top:4px}.results{list-style:none;margin:0;padding:0}.results li{padding:14px 0;border-bottom:1px solid #dce4e5}.results small{display:block;color:#52636c}.results a{display:block;font-weight:700;overflow-wrap:anywhere}.results p{margin:4px 0 0;overflow-wrap:anywhere}.skip:focus{top:2px}.visually-hidden{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
@media(max-width:1000px){header{justify-content:flex-start}.search-form{margin-left:auto}}
@media(max-width:760px){header{display:flex;position:static;padding:12px 16px;gap:8px 14px}.header-nav{gap:12px}.search-form{width:100%;margin:0}.search-form input{width:100%;flex:1}.brand{white-space:normal}.toc-grid{grid-template-columns:1fr}html{scroll-padding-top:12px}.main{min-height:60vh}.start-links a{flex:1 1 auto;text-align:center}}
"""
script=(D/'tools/search_core.js').read_text(encoding='utf-8')+'\n'+(D/'tools/app.js').read_text(encoding='utf-8')
markup='<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="aalg-version" content="1.0.0"><title>AI Agent Learning Guide</title><style>'+css+'</style></head><body><a class="skip" href="#main">本文へ移動</a><header><a href="#toc" class="brand">AI Agent Learning Guide</a><nav class="header-nav" aria-label="全体ナビゲーション"><a href="#toc" data-nav="toc">目次</a><a href="#glossary" data-nav="glossary">用語索引</a></nav><form id="search-form" class="search-form" role="search"><label class="visually-hidden" for="query">教材検索</label><input id="query" type="search" placeholder="教材を検索"><button type="submit">検索</button></form></header><div class="layout"><aside class="sidebar"><h2>学習テーマ（72件）</h2><nav class="topicnav" aria-label="教材テーマ">'+nav+'</nav><div class="mobile-select">'+select+'</div><p class="subnote">基礎36＋発展36テーマ。前後ボタンは基礎編から発展編へ進む順序です。</p></aside><main id="main" tabindex="-1" class="main"><noscript><p>教材の表示切替と検索にはJavaScriptが必要です。JavaScriptを有効にするか、同梱のMarkdown教材を参照してください。</p></noscript>'+toc+g+search+''.join(articles)+'</main></div><script id="search-index" type="application/json">'+data_js+'</script><script>'+script+'</script></body></html>'
# Embed a license notice in the source without altering the rendered interface.
notice = "\nAI Agent Learning Guide v1.0.0 — Copyright (c) 2027 peridotan\n"
notice += "Original code: MIT License (text below). Original educational content: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/\n"
notice += "Third-party materials and trademarks are excluded; rights remain with their respective owners.\n"
notice += (D/'LICENSE').read_text(encoding='utf-8')
assert '--' not in notice
markup = markup.replace('</head>', '<!--' + notice + '--></head>', 1)
(D/'index.html').write_text(markup, encoding='utf-8', newline='\n')
