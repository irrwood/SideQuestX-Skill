#!/usr/bin/env python3
"""把写好的成就填进 cards.html，生成一个能直接打开的网页。只用 Python 标准库，不连网。

    python3 make_cards.py 成就.txt 我的邮箱成就.html --lang zh-Hans
    python3 make_cards.py 成就.txt 输出.html --lang zh-Hans --lite    1MB 以内的轻量网页，能直接放进聊天
    python3 make_cards.py 成就.txt --link --lang zh-Hans            不做文件，打印一个点开就能看的专属链接
    python3 make_cards.py --words                          列出已有的语言，并打印英文界面文字，用来翻译
    python3 make_cards.py achievements.txt out.html --lang sv --ui sv.json

成就.txt 就是 SKILL.md「输出」里那种文字。还没有代码的成就会领到一个，写回这个文件的标题末尾，再跑一次也不会变。
--lite 只带用到的配图和字；配图太多时换成小一号的。装了 fonttools 和 brotli 才能保留中文的宋体和手写体，没装就用设备自带的字体。
--offline 让网页完全不连网：平时它会从公开仓库取高清配图，取不到就用内嵌的。
--lang 是用户的语言；网页没有这种语言时，用 --ui 给一份翻译好的界面文字。
"""
import argparse, base64, html as markup, io, json, os, re, sys, zlib

from new_code import mint, valid

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('source', nargs='?')
parser.add_argument('output', nargs='?')
parser.add_argument('--lang')
parser.add_argument('--ui')
parser.add_argument('--lite', action='store_true')
parser.add_argument('--offline', action='store_true')
parser.add_argument('--link', action='store_true')
parser.add_argument('--words', action='store_true')
args = parser.parse_args()

template = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'cards.html')
with open(template, encoding='utf-8') as f:
    html = f.read()
slot = '<script type="text/plain" id="data"></script>'
extra = '<script type="application/json" id="extra">{}</script>'
block = re.search(r'<script type="application/json" id="words">(.*?)</script>', html, re.S)
if html.count(slot) != 1 or html.count(extra) != 1 or not block:
    sys.exit('cards.html 不对，重新下载一份')
words = json.loads(block[1])
# 示例只在粘贴页用得到，不用翻译
needed = {key: value for key, value in words['en'].items() if key != 'sampleText'}

if args.words:
    print('已有的语言：' + ' '.join(words))
    print(json.dumps(needed, ensure_ascii=False, indent=2))
    sys.exit()
if args.link and (args.ui or not args.lang):
    parser.error('--link 要写 --lang，而且只能用网页自带的语言；别的语言请做成文件')
if not args.source or not (args.output or args.link):
    parser.error('要给成就文字和输出的网页两个文件名')


def known(code):
    code = code.lower()
    if code.startswith('zh'):
        return 'zh-Hant' if re.search('hant|tw|hk|mo', code) else 'zh-Hans'
    return next((k for k in words if k.lower().split('-')[0] == code.split('-')[0]), None)


ui = None
if args.ui:
    if not args.lang or not re.fullmatch(r'[A-Za-z]{2,3}(-[A-Za-z0-9]+)*', args.lang):
        sys.exit('用 --ui 时要用 --lang 写明语言，比如 --lang sv')
    with open(args.ui, encoding='utf-8-sig') as f:
        ui = json.load(f)
    missing = [key for key in needed if not ui.get(key)]
    if missing or len(ui['ranks']) != 6 or '{n}' not in ui['count']:
        sys.exit('界面文字不全：要有 %s；ranks 是从普通到神话的 6 个词，count 里要留着 {n}' % '、'.join(missing or needed))
    ui = {key: ui[key] for key in needed}
elif args.lang and not known(args.lang):
    sys.exit('网页还没有 %s 的界面文字。先运行 --words，把那份英文翻译好存成 JSON，再用 --ui 传进来' % args.lang)

with open(args.source, encoding='utf-8-sig') as f:
    text = f.read()
ranks = {rank for one in [*words.values(), *([ui] if ui else [])] for rank in one['ranks']}
found = re.findall(r'^.+[【\[(（]\s*(?:%s)\s*[】\])）]' % '|'.join(map(re.escape, ranks)), text, re.M | re.I)
if not found:
    sys.exit('没认出成就。每一枚的第一行要像：🔑 忘记密码大师【稀有】')
# 每一枚的代码：写了的要对；没写的，清单里同名的用清单的，其余现发一个
known_codes = json.loads(re.search(r'<script type="application/json" id="codes">(.*?)</script>', html, re.S)[1])
plain = lambda name: re.sub(r'''[\s·・,，.。、!！'’"“”「」\-—]''', '', name.lower())
known_codes = {plain(name): code for name, code in known_codes.items()}
tag = re.compile(r'\s*\[(?:码|碼|code)[:：]\s*([^\]]*)\]', re.I)
head = re.compile(r'^(.+)[【\[(（]\s*(?:%s)\s*[】\])）]' % '|'.join(map(re.escape, ranks)), re.I)
lines = text.split('\n')
starts = [i for i, line in enumerate(lines) if head.match(line)]
codes, bad = {}, []
for i, end in zip(starts, starts[1:] + [len(lines)]):
    said = [code.strip().lower() for line in lines[i:end] for code in tag.findall(line)]
    if not said:
        continue
    title = lines[i].strip()
    if len(set(said)) > 1 or not valid(said[0]):
        bad.append('代码抄错了：%s。清单里的照抄 ideas.md，自己想的不要写代码，脚本会发' % title)
    elif said[0] in codes.values():
        bad.append('和前面的代码重复了：' + title)
    codes[i] = said[0]
if bad:
    sys.exit('\n'.join(bad))
new = 0
for i in starts:
    if i in codes:
        continue
    title = re.sub(r'\*\*|__|`', '', head.match(lines[i])[1])
    title = re.sub(r'^\s*(?:[>#]+\s*|[-*•]\s+|\d{1,2}[.)、]\s+)+', '', title)
    name = plain(re.sub(r'^[^\w「『“"《]+', '', title))    # 去掉开头的 emoji
    code = known_codes.get(name)
    codes[i] = code if code and code not in codes.values() else mint()
    lines[i] = '%s [码:%s]' % (lines[i].rstrip(), codes[i])
    new += 1
if new:
    text = '\n'.join(lines)
    with open(args.source, 'w', encoding='utf-8') as f:
        f.write(text)


# ---- 轻量网页
LIMIT = 1_000_000
TOP = 30    # 链接里最多带几枚，和 site/site.js 一样
SITE = 'https://irrwood.github.io/SideQuestX-Skill/'


def clean(line):
    return re.sub(r'^\s*(?:[>#]+\s*|[-*•]\s+|\d{1,2}[.)、]\s+)+', '', re.sub(r'\*\*|__|`', '', line)).strip()


def dress(art):
    """每一枚用哪张图：和 cards.html 的 dress() 一样算。返回每一枚的内容和 {行号: 图的键}"""
    want = re.compile(r'\[(?:图|圖|art)[:：]\s*([\w-]+)\s*\]', re.I)
    marks = re.compile(want.pattern + '|' + tag.pattern, re.I)
    eggs, used = [], {}
    for i, end in zip(starts, starts[1:] + [len(lines)]):
        title = re.sub(r'\*\*|__|`', '', head.match(lines[i])[1])
        title = re.sub(r'^\s*(?:[>#]+\s*|[-*•]\s+|\d{1,2}[.)、]\s+)+', '', marks.sub('', title))
        title = title.strip()
        name = re.sub(r'^[^\w「『“"《]+', '', title)
        emoji = ''.join(title[:len(title) - len(name)].split()[:1]).replace('\ufe0f', '')
        # 后面两行是发现和那句话，图的键写在这几行里都算
        body, wants = [], want.search(lines[i])
        for line in lines[i + 1:end]:
            if not marks.sub('', line).strip():
                continue
            wants = wants or want.search(line)
            body.append(marks.sub('', line))
            if len(body) == 2:
                break
        eggs.append((i, name, emoji, clean(body[0]) if body else '', clean(body[1]) if len(body) > 1 else '', wants and wants[1]))

    def take(i, key):
        if key in art and key not in used.values() and i not in used:
            used[i] = key

    def has(said, word):
        if not word.isascii():
            return word in said
        return re.search(r'(^|[^a-z])%ss?([^a-z]|$)' % re.escape(word), said, re.I)

    for i, *_, wants in eggs:
        take(i, wants)
    for i, name, *_ in eggs:
        said = plain(name)
        for key, one in art.items():
            own = plain(one['name'])
            if own == said or min(len(own), len(said)) >= 4 and (own.startswith(said) or said.startswith(own)):
                take(i, key)
                break
    for i, name, emoji, fact, _, _ in eggs:
        if i in used:
            continue
        best, pick = 0, None
        for key, one in art.items():
            if key in used.values():
                continue
            score = 8 if emoji and emoji in one['emoji'] else 0
            for word in one['words']:
                weight = min(4, len(word) / 2 if word.isascii() else len(word))
                score += 6 + weight if has(name, word) else weight if has(fact, word) else 0
            if score > best:
                best, pick = score, key
        if best >= 3:
            take(i, pick)
    return eggs, used


def preview(html, eggs, used, art):
    """不能运行脚本的地方看到的那一份：全部成就，带图。配图从这里读，不存第二份"""
    order = ['common', 'rare', 'encounter', 'epic', 'legendary', 'mythic']
    said = {i: re.search(r'[【\[(（]\s*(%s)\s*[】\])）]' % '|'.join(map(re.escape, ranks)), lines[i], re.I)[1] for i, *_ in eggs}
    lang = args.lang if ui else known(args.lang) if args.lang else next((k for k, w in words.items() if {r.lower() for r in said.values()} <= {r.lower() for r in w['ranks']}), 'en')
    say = ui or words[lang]
    level = {}
    for one in [*words.values(), say]:
        level.update((rank.lower(), at) for at, rank in enumerate(one['ranks']))
    safe = markup.escape
    items = []
    for i, name, emoji, fact, punch, _ in eggs:
        at = level[said[i].lower()]
        key = used.get(i)
        picture = '<img data-art="%s" src="data:image/webp;base64,%s" alt="">' % (key, art[key]['data']) if key else '<i>%s</i>' % safe(emoji or '🏅')
        items.append('<li>%s<span class="tag %s">%s</span><h2>%s</h2><p>%s</p><p>%s</p></li>' % (picture, order[at], safe(say['ranks'][at]), safe(name), safe(fact), safe(punch)))
    page = '<section id="static"><h1>%s</h1><p>%s</p><ol>%s</ol></section>' % (safe(say['title']), safe(say['count'].replace('{n}', str(len(eggs)))), '\n'.join(items))
    html = re.sub(r'<section id="static">.*?</section>', lambda _: page, html, count=1, flags=re.S)
    html = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % lang, html, count=1)
    name = '<em>Side Quest X</em>' + (' · 人生成就' if lang.startswith('zh') else '')
    for key, value in (('appName', name), ('appText', safe(say['app'])), ('get', safe(say['get']))):
        html = re.sub(r'(id="%s">)(?=</)' % key, lambda m: m[1] + value, html, count=1)
    return html


def finish(html):
    """选好配图，写好静态预览；--lite 再去掉用不到的配图和字"""
    global text
    mark = 'const ART = '
    start = html.index(mark) + len(mark)
    art, length = json.JSONDecoder().raw_decode(html[start:])
    eggs, used = dress(art)
    # 选好的图写进文字，网页就不会另选
    for i, key in used.items():
        if '[图:%s]' % key not in lines[i]:
            lines[i] = re.sub(r'\s*\[(?:图|圖|art)[:：][^\]]*\]', '', lines[i], flags=re.I) + ' [图:%s]' % key
    text = '\n'.join(lines)
    chosen = set(used.values())

    def build(top, art, keys):
        rest = {key: {**art[key], 'data': ''} if key in chosen else art[key] for key in keys}
        tail = html[start + length:]
        return preview(top, eggs, used, art) + json.dumps(rest, ensure_ascii=False, separators=(',', ':')) + tail

    if not args.lite:
        return build(html[:start], art, list(art))

    slim = {k: {**v, 'sampleText': ''} for k, v in words.items()}
    lang = args.lang and known(args.lang)
    shown = json.dumps(ui, ensure_ascii=False) if ui else ''.join(json.dumps(words[k], ensure_ascii=False) for k in ([lang] if lang else words))
    always = shown + ''.join(map(chr, range(32, 0x180))) + '人生成就“”‘’「」『』【】《》，。、；：？！…—·№'
    # 名字用粗宋体，那句话用细宋体，发现用手写体：各带各的字
    said = {'700': [], '500': [], '400': []}
    for i, end in zip(starts, starts[1:] + [len(lines)]):
        body = [line for line in lines[i + 1:end] if line.strip()]
        said['700'].append(lines[i])
        said['400'] += body[:2]
        said['500'] += [lines[i], *body]
    kept = [True]

    def font(m):
        if len(m[0]) < 200_000:
            return m[0]
        try:
            from fontTools import subset
            from fontTools.ttLib import TTFont
            face = TTFont(io.BytesIO(base64.b64decode(m[2])))
            options = subset.Options(notdef_outline=True)
            cutter = subset.Subsetter(options)
            cutter.populate(unicodes=[ord(c) for c in set(always + ''.join(said[re.search(r'font-weight: (\d+)', m[1])[1]]))])
            cutter.subset(face)
            out = io.BytesIO()
            face.flavor = 'woff2'
            face.save(out)
            return m[1] + base64.b64encode(out.getvalue()).decode() + m[3]
        except ImportError:
            kept[0] = False
            return ''

    top = html[:start].replace(block[1], json.dumps(slim, ensure_ascii=False, separators=(',', ':')))
    top = re.sub(r'(@font-face \{[^}]*?base64,)([A-Za-z0-9+/=]+)(\)[^}]*\})', font, top)
    # 重新粘贴要用全部的图和字，轻量网页里没有
    top = top.replace('</head>', '<style>#again { display: none; }</style>\n</head>', 1)
    with open(os.path.join(os.path.dirname(template), 'art-small.json'), encoding='utf-8') as f:
        small = {key: {**art[key], 'data': data} for key, data in json.load(f).items()}
    # 太大就先换小图，还不行就连中文字体也不带
    bare = re.sub(r'@font-face \{[^}]*?base64,[A-Za-z0-9+/=]{60000,}\)[^}]*\}\n?', '', top)
    for head_part, pictures in ((top, art), (top, small), (bare, small)):
        page = build(head_part, pictures, [key for key in art if key in chosen])
        if len((page + text).encode()) + 2000 < LIMIT:
            break
    if not kept[0]:
        print('没装 fonttools 和 brotli，中文会用设备自带的字体。想保留原来的字体：pip install fonttools brotli，再运行一次')
    return page


if args.link:
    # 和 site/site.js 的 lean()、pack() 一样：只放成就本身，清单里的代码网页自己查得到，不带
    art = json.JSONDecoder().raw_decode(html[html.index('const ART = ') + len('const ART = '):])[0]
    eggs, used = dress(art)
    parts = ['[lang:%s]' % known(args.lang)]
    for n, (i, name, emoji, fact, punch, _) in enumerate(eggs[:TOP]):
        rank = re.search(r'[【\[(（]\s*(%s)\s*[】\])）]' % '|'.join(map(re.escape, ranks)), lines[i], re.I)[1]
        title = ('%s %s【%s】' % (emoji, name, rank)).strip()
        title += '[图:%s]' % used[i] if i in used else ''
        title += '' if known_codes.get(plain(name)) == codes[i] else '[码:%s]' % codes[i]
        parts.append(('' if n == 0 else '\n') + '\n'.join(filter(None, [title, fact, punch])))
    packer = zlib.compressobj(9, zlib.DEFLATED, -15)
    data = packer.compress('\n'.join(parts).encode()) + packer.flush()
    # 只用字母数字：有些聊天软件会把 ~、_、- 当成排版，或者在标点处断开
    abc, width = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz', (0, 2, 3, 5, 6, 7, 9, 10, 11)
    link = SITE + '#c='
    for i in range(0, len(data), 8):
        n = int.from_bytes(data[i:i + 8], 'big')
        link += ''.join(abc[n // 62 ** k % 62] for k in reversed(range(width[len(data[i:i + 8])])))
    print('链接带了 %d 枚，%d 个字符' % (min(len(eggs), TOP), len(link)))
    if len(eggs) > TOP:
        print('一共 %d 枚，链接只放最前面的 %d 枚。告诉用户，并把全部文字也给他，粘贴到 %s 能看到全部' % (len(eggs), TOP, SITE))
    print(link)
    sys.exit()
if args.offline:
    html = re.sub(r"const HD = '[^']*'", "const HD = ''", html)
    html = re.sub(r'(img-src data: blob:) https://[^;]*;', r'\1;', html)
html = finish(html)
if args.lang:
    text = '[lang:%s]\n%s' % (args.lang if ui else known(args.lang), text)
# 内容放在 script 里，「</script」和「<!--」会把它提前截断：拆开
text = re.sub(r'<(?=[/!])', '< ', text)
html = html.replace(slot, slot.replace('></', '>' + text + '</', 1))
if ui:
    data = json.dumps({args.lang: ui}, ensure_ascii=False).replace('<', '\\u003c')
    html = html.replace(extra, extra.replace('{}', data))
with open(args.output, 'w', encoding='utf-8') as f:
    f.write(html)
print('%d 枚成就 → %s' % (len(found), args.output))
if new:
    print('新写了 %d 个代码到 %s，留着它：以后重做网页用它，代码才不会变' % (new, args.source))
if args.lite:
    size = os.path.getsize(args.output)
    print('轻量网页 %.2f MB%s' % (size / 1e6, '' if size < LIMIT else '，还是超过 1MB：成就太多，分成两份做，或者只能当附件发'))
