"""从仓库正文生成可直接打开的静态站点。"""
from html import escape, unescape
import json
from pathlib import Path
from urllib.parse import unquote
import re
import shutil
import sys

from markdown_it import MarkdownIt

markdown = MarkdownIt('commonmark', {'html': False}).enable('table')

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / 'dist').resolve()
REPO = 'https://github.com/wildaxiang/wild-reverse'
chapters = sorted(ROOT.glob('[0-9][0-9]-*.md'))
titles = {p.stem[:2]: p.stem[3:] for p in chapters}
links = {p.name: p.stem[:2] + '.html' for p in chapters}
links['README.md'] = 'index.html'
questions = dict(re.findall(r'\[(\d\d) [^\]]+\]\([^)]+\)(?:\s*\| |：)([^|\n]+)', (ROOT/'README.md').read_text()))
images = []


def page(key, title, content, description):
    def nav(label, href, active):
        current = ' aria-current="page"' if active else ''
        return f'<a href="{href}"{current}>{label}</a>'
    doc = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · 野生逆向</title><meta name="description" content="{escape(description)}">
<link rel="icon" href="art/mark.webp"><link rel="stylesheet" href="style.css"><script defer src="reader.js"></script></head>
<body><a class="skip" href="#main">跳到正文</a><header><nav class="wrap" aria-label="主导航">
<a class="brand" href="index.html"><img src="art/mark.webp" alt="">Wild Reverse</a>
{nav('章节目录','index.html#chapters',key in titles)}{nav('只看图解','gallery.html',key=='gallery')}
<a href="{REPO}" class="repo">GitHub ↗</a></nav></header>
<main id="main" class="wrap">{content}</main>
<footer class="wrap"><span>野生阿象 · Stay wild. Stay curious.</span><a class="mobile-repo" href="{REPO}">GitHub ↗</a><a href="{REPO}/issues">反馈问题 ↗</a><a href="{REPO}/blob/main/LICENSE">许可</a></footer>
<dialog id="term" aria-labelledby="word"><button class="close" aria-label="关闭">×</button><h2 id="word"></h2><p></p></dialog>
<dialog id="viewer" aria-label="高清图解"><div class="bar"><span id="count" aria-live="polite"></span><a id="source">读原文</a><a id="save" download>保存原图</a><button class="close" aria-label="关闭">×</button></div>
<div class="canvas" tabindex="0" aria-label="图解，可滚动"><img alt=""></div>
<div class="controls"><button id="prev">← 上一张</button><button id="zoom">放大</button><button id="next">下一张 →</button></div></dialog>
</body></html>'''
    (OUT/f'{key}.html').write_text(doc)


def home():
    items = ''.join(f'''<a class="lesson" href="{n}.html"><img src="art/{n}.webp" alt=""><span><small>{n}</small><b>{t}</b><span>{questions[n].strip()}</span></span><i>↗</i></a>''' for n,t in titles.items())
    page('index', 'Wild Reverse', f'''<section class="hero"><div><div class="eyebrow">图解软件逆向入门指南</div>
<h1>野生逆向</h1><p>从你写过的代码出发，看看软件怎么运行。<br>再反过来，读懂 AI 找到的线索。</p>
<div class="actions"><a href="01.html">开始阅读　→</a><a href="gallery.html">浏览图解</a></div></div>
<img class="drawing" src="art/hero.webp" width="1200" height="800" alt="阿象用放大镜观察电脑里的芯片"></section>
<section id="chapters"><h2>从哪里开始？</h2><p>第一次接触逆向，按顺序读。写过网页或 Java，也可以<a href="02.html">从第 02 篇开始</a>。</p><div class="lessons">{items}</div></section>
<p class="notice">只研究自有或获授权的材料。查看、修改和再发布是不同的权限。</p>''', '写给开发者的图解软件逆向入门指南。')


def figure(match, n):
    src, alt = match.groups()
    if not re.fullmatch(r'assets/[\w-]+\.png', src):
        raise ValueError(src)
    shutil.copyfile(ROOT/src, OUT/src)
    images.append((n, src, alt))
    return f'''<figure><a data-image="{len(images)-1}" href="{src}"><img width="1024" height="1536" src="{src}" alt="{alt}" loading="lazy"></a><figcaption>点击放大 · <a href="gallery.html#{Path(src).stem}">只看图解</a></figcaption></figure>'''


def chapter(p):
    n = p.stem[:2]
    raw = p.read_text().split('\n[返回首页]')[0].split('\n', 1)[1]
    # 延续原来的中文目录锚点，保留标题中的行内代码。
    used = set()
    def heading(match):
        label = match[1]
        text = unescape(re.sub(r'<[^>]+>', '', label)).lower()
        slug = re.sub(r'\s+', '-', re.sub(r'[^\w\s-]', '', text).strip()) or 'section'
        anchor = slug
        suffix = 1
        while anchor in used:
            anchor = f'{slug}-{suffix}'
            suffix += 1
        used.add(anchor)
        return f'<h2 id="{anchor}">{label}</h2>'

    body = re.sub(r'<h2>(.*?)</h2>', heading, markdown.render(raw))
    body = re.sub(r'<p><a href="[^"]+"><img src="([^"]+)" alt="([^"]+)"\s*/?></a></p>', lambda m: figure(m,n),body)
    body = re.sub(r'href="([^"#]+\.md)"',lambda m: 'href="'+links[unquote(m[1])]+'"' if '://' not in m[1] else m[0],body)
    body = body.replace('<table>', '<div class="scroll" tabindex="0"><table>').replace('</table>', '</table></div>')
    toc = ''.join(f'<a href="#{a}">{b}</a>' for a,b in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body))
    menu = ''.join(f'<a href="{k}.html"'+(' aria-current="page"' if n==k else '')+f'><small>{k}</small>{v}</a>' for k,v in titles.items())
    j = chapters.index(p)
    prev = chapters[j-1].stem[:2] if j else None
    nxt = chapters[j+1].stem[:2] if j+1<len(chapters) else None
    back = f'<a href="{prev}.html">← {titles[prev]}</a>' if prev else '<a href="index.html">← 首页</a>'
    forward = f'<a href="{nxt}.html">{titles[nxt]} →</a>' if nxt else '<a href="index.html#chapters">返回目录 →</a>'
    page(n,titles[n],f'''<div class="reading"><aside><nav aria-label="章节目录"><b>章节目录</b>{menu}</nav></aside>
<article><div class="eyebrow">第 {n} 篇</div><h1>{titles[n]}</h1><details><summary>本篇目录</summary>{toc}</details>
<div id="prose">{body}</div><nav class="turn" aria-label="翻页">{back}{forward}</nav></article>
<aside class="toc"><nav aria-label="本篇目录"><b>本篇目录</b>{toc}</nav></aside></div>''',questions[n])


def gallery():
    cards = []
    for i,(n,src,alt) in enumerate(images):
        label = {
            '02-run-files': '我写的代码怎么运行？',
            '02-read-files': '拿到软件能还原什么？',
            '02-when-disassembly': '什么时候要看反汇编？',
            '06-timer': '按钮改了，为什么时间没变？',
            '06-add-time': '加个按钮，一定要重新编译吗？',
        }.get(Path(src).stem, titles[n])
        cards.append(f'''<section><a data-image="{i}" href="{src}"><img src="{src}" width="1024" height="1536" loading="lazy" alt="{alt}"></a><a href="{n}.html"><small>{n}</small>{label} ↗</a></section>''')
    page('gallery','图解速查',f'<div class="gallery"><img src="art/think.webp" alt="" class="thinking"><h1>图解速查</h1><p>点图放大，点标题读原文。</p><div class="grid">{"".join(cards)}</div></div>','浏览全部软件逆向知识图解。')


if OUT.exists() and any(OUT.iterdir()) and not (OUT/'.wild-reverse-build').is_file():
    sys.exit('请使用空目录，避免覆盖已有文件。')
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'.wild-reverse-build').touch()
(OUT/'.nojekyll').touch()
(OUT/'assets').mkdir(exist_ok=True)
shutil.copytree(SITE/'art', OUT/'art', dirs_exist_ok=True)
for name in ['style.css','reader.js']:
    shutil.copyfile(SITE/name, OUT/name)
home()
for path in chapters:
    chapter(path)
if {n for n,_,_ in images} != set(titles):
    sys.exit('请检查正文图解链接')
manifest = [(n,src,unescape(alt)) for n,src,alt in images]
with (OUT/'reader.js').open('a') as script:
    script.write('\nstartReader('+json.dumps(manifest,ensure_ascii=False)+');\n')
gallery()
print(f'{OUT}：{len(chapters)} 篇，{len(images)} 张图解')
