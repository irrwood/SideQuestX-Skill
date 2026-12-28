#!/usr/bin/env python3
"""从 cards.html 做出在线生成器：根目录的 index.html，加上 site/fonts 和 site/art。改了 cards.html、words.json 或 site.js 之后运行一次。只用标准库。"""
import base64, hashlib, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HOME = 'https://irrwood.github.io/SideQuestX-Skill/'


def read(*path):
    with open(os.path.join(*path), encoding='utf-8') as f:
        return f.read()


def write(data, *path):
    os.makedirs(os.path.dirname(os.path.join(*path)), exist_ok=True)
    with open(os.path.join(*path), 'wb') as f:
        f.write(data)


html = read(ROOT, 'email-achievements', 'assets', 'cards.html')


def swap(old, new):
    global html
    if html.count(old) != 1:
        raise SystemExit('cards.html 变了，对不上：' + old[:60])
    html = html.replace(old, new)


# 字体和配图放成单独的文件，网页先出来
def font(m):
    data = base64.b64decode(m[2])
    name = '%s-%s.woff2' % (m[1].split('"')[1].lower().replace(' ', '-'), hashlib.sha256(data).hexdigest()[:8])
    if len(data) < 60000:
        return m[0]
    write(data, HERE, 'fonts', name)
    return m[1] + 'url(site/fonts/%s)' % name + ' format("woff2"); font-display: swap; }'


html = re.sub(r'(@font-face \{[^}]*?src: )url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)[^}]*\}', font, html)
mark = 'const ART = '
start = html.index(mark) + len(mark)
art, length = json.JSONDecoder().raw_decode(html[start:])
for key, one in art.items():
    write(base64.b64decode(one.pop('data')), HERE, 'art', key + '.webp')
    one['url'] = 'site/art/%s.webp' % key
html = html[:start] + json.dumps(art, ensure_ascii=False, separators=(',', ':')) + html[start + length:]
html = re.sub(r"const HD = '[^']*'", "const HD = 'art/'", html)

# 多出来的字
words = json.loads(re.search(r'<script type="application/json" id="words">(.*?)</script>', html, re.S)[1])
more = json.loads(read(HERE, 'words.json'))
if set(words) != set(more):
    raise SystemExit('words.json 的语言和 cards.html 不一样')
swap('<script type="application/json" id="extra">{}</script>', '<script type="application/json" id="extra">%s</script>' % json.dumps({k: {**words[k], **more[k]} for k in words}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))

# 开场交给 site.js
begin = html.index('// 画布用得到的字体先备好\nPromise.all(')
end = html.index('</script>', begin)
fonts = re.search(r'Promise\.all\((\[.*?\])\.map', html[begin:end])[1]
html = html[:begin] + 'const FONTS = %s\n' % fonts + html[end:]
rows = [[c.strip(' `') for c in line.strip('|').split('|')] for line in read(ROOT, 'email-achievements', 'references', 'ideas.md').splitlines() if line.startswith('|') and 'sqx1q' in line]
ideas = read(ROOT, 'email-achievements', 'references', 'ideas.md')
english = {m[1]: [m[2], m[3]] for m in re.finditer(r'^\| `([\w-]+)` \| [^|]+ \| ([^|]+) \| ([^|]+) \|$', ideas, re.M)}
# 图 → 代码、品阶、中文名、中文那句话，有英文的再加两项
keys = {row[4]: [row[5], row[3], row[0].removeprefix('★ '), row[2], *english.get(row[4], [])] for row in rows}
if len(keys) != len(rows) or not set(keys) <= set(art):
    raise SystemExit('ideas.md 里的图重复了，或者 cards.html 里没有')
site = read(HERE, 'site.js').replace('const KEYS = {}', 'const KEYS = ' + json.dumps(keys, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
swap('</body>', '<script>\n%s</script>\n</body>' % site)
swap('</head>', '''<style>
#pasteArt { zoom: .72; }
#paste p { margin-bottom: 14px; }
#paste textarea { height: 150px; }
#prompt, #tools button { white-space: nowrap; padding: 0 26px; width: max-content; max-width: 100%; }
#prompt { flex: none; margin: 0 auto 16px; min-width: 200px; min-height: 48px; }
#gap { max-width: 430px; margin: 0 auto; padding: 12px 28px 0; text-align: center; font-size: 13px; text-wrap: balance; }
#gap[hidden] { display: none; }
#tools { max-width: 430px; margin: 0 auto; padding: 12px 28px 28px; text-align: center; }
#tools button { min-width: 220px; min-height: 52px; }
#tools p { color: var(--soft); font-size: 13px; margin-top: 12px; text-wrap: balance; }
</style>
</head>''')
swap('<title>Side Quest X</title>', '''<title>Side Quest X</title>
<meta name="description" content="Turn your inbox into funny, true life achievements. Paste your AI's answer and see the cards.">
<meta property="og:title" content="Inbox Achievements · Side Quest X">
<meta property="og:description" content="Turn your inbox into funny, true life achievements.">
<meta property="og:image" content="%sdocs/cards-en.png">
<link rel="icon" href="docs/icon.png">''' % HOME)
swap('只能连一个地方：公开仓库里的高清配图。成就的文字发不出去，连不上就用内嵌的图', '由 site/build.py 从 cards.html 生成，不要直接改。只能从本站取字体和配图，成就的文字发不出去')
# 只放行这几段脚本，链接里带来的内容永远不会被当成脚本
run = re.findall(r'<script(?: id="art")?>(.*?)</script>', html, re.S)
hashes = ' '.join("'sha256-%s'" % base64.b64encode(hashlib.sha256(one.encode()).digest()).decode() for one in run)
html = re.sub(r'content="default-src \'none\';[^"]*"', lambda _: 'content="default-src \'none\'; img-src \'self\' data: blob:; font-src \'self\' data:; style-src \'unsafe-inline\'; script-src %s; base-uri \'none\'; form-action \'none\'"' % hashes, html, count=1)
write(html.encode(), ROOT, 'index.html')
print('index.html %.0f KB，%d 段脚本' % (len(html.encode()) / 1000, len(run)))
