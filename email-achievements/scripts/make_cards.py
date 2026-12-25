#!/usr/bin/env python3
"""把写好的成就填进 cards.html，生成一个能直接打开的网页。只用 Python 标准库，不连网。

    python3 make_cards.py 成就.txt 我的邮箱成就.html --lang zh-Hans
    python3 make_cards.py --words                          列出已有的语言，并打印英文界面文字，用来翻译
    python3 make_cards.py achievements.txt out.html --lang sv --ui sv.json

成就.txt 就是 SKILL.md「输出」里那种文字。--lang 是用户的语言；网页没有这种语言时，用 --ui 给一份翻译好的界面文字。
"""
import argparse, json, os, re, sys

parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument('source', nargs='?')
parser.add_argument('output', nargs='?')
parser.add_argument('--lang')
parser.add_argument('--ui')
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
if not args.source or not args.output:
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
