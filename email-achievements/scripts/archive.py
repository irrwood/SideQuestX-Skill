#!/usr/bin/env python3
"""成就存档：查到哪了、挖到了什么、删掉了什么，都在一个 JSON 里。只用 Python 标准库，不连网。格式见 references/archive.md。

    python3 archive.py plan 存档.json                       还要查什么：没查过的、没查完的、上次之后的新邮件
    python3 archive.py text 存档.json 成就.txt --lang zh-Hans  把留下的写成文字，交给 make_cards.py
        --top 20    只要前 20 条        --new    只要上次交出去之后新增和升级的
"""
import argparse, datetime, json, os, re, sys

from new_code import mint, valid

HERE = os.path.dirname(os.path.abspath(__file__))
KINDS = ['coincidence', 'cross', 'habit', 'gap', 'count']
RARITIES = ['common', 'rare', 'encounter', 'epic', 'legendary', 'mythic']
OVERLAP = 2    # 续查时往回多看几天，免得漏掉晚到的；重复的按邮件编号去掉


def load(path):
    with open(path, encoding='utf-8-sig') as f:
        return json.load(f)


def save(path, data):
    # 先写到旁边再换过去，中途断了也不会弄坏存档
    with open(path + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.replace(path + '.tmp', path)


def plan(archive):
    rules = load(os.path.join(HERE, '..', 'references', 'rules.json'))
    done = archive.get('searches', {})
    boxes = archive.get('scope', {}).get('mailboxes') or sys.exit('存档里还没写 scope.mailboxes：先问用户看哪几个邮箱')
    for key, search in rules['searches'].items():
        feeds = sum(key in idea['search'] for idea in rules['ideas'])
        for box in boxes:
            state = done.get('%s@%s' % (key, box), {})
            status = state.get('status', 'todo')
            if status == 'done' and state.get('until'):
                since = datetime.date.fromisoformat(state['until'][:10]) - datetime.timedelta(days=OVERLAP)
                what = '只查 %s 之后的新邮件' % since
            elif status == 'partial':
                what = '接着查，从 %s' % (state.get('cursor') or '最早查到的那封往前')
            else:
                what = '还没查'
            print('%s@%s：%s（能对 %d 条）%s' % (key, box, what, feeds, ' | '.join(search['any'])))


def text(archive, args):
    with open(os.path.join(HERE, '..', 'assets', 'cards.html'), encoding='utf-8') as f:
        words = json.loads(re.search(r'<script type="application/json" id="words">(.*?)</script>', f.read(), re.S)[1])
    lang = args.lang if args.lang in words else next((k for k in words if k.split('-')[0] == args.lang.split('-')[0]), None)
    ranks = args.ranks.split(',') if args.ranks else words[lang]['ranks'] if lang else sys.exit('没有 %s 的品阶词，用 --ranks 从低到高写 6 个，逗号隔开' % args.lang)
    if len(ranks) != 6:
        sys.exit('--ranks 要正好 6 个')

    eggs = archive.get('eggs', [])
    cut = [egg for egg in eggs if egg.get('status') == 'cut']
    gone = {egg.get('code') for egg in cut} - {None} | {egg['name'] for egg in cut}
    keep, bad, used = [], [], {egg['code'] for egg in cut if egg.get('code')}
    for egg in eggs:
        if egg.get('status') != 'keep':
            continue
        why = None
        if egg.get('code') in gone or egg['name'] in gone:
            why = '用户删过这条'
        elif not egg.get('evidence'):
            why = '没有证据，应该标成 unsure'
        elif egg.get('rarity') not in RARITIES or egg.get('kind') not in KINDS:
            why = 'rarity 或 kind 写错了'
        elif not egg.get('fact') or not egg.get('punch') or '\n' in egg['name'] + egg['fact'] + egg['punch']:
            why = 'fact 和 punch 都要有，而且各写一行'
        elif re.search(r'[\w.+-]+@[\w-]+\.\w', egg['name'] + egg['fact'] + egg['punch']):
            why = '写了邮箱地址'
        elif egg.get('code') and (not valid(egg['code']) or egg['code'] in used):
            why = '代码抄错了，或者和别的重复'
        if why:
            bad.append('%s：%s' % (egg['name'], why))
            continue
        egg['code'] = egg.get('code') or mint()
        used.add(egg['code'])
        keep.append(egg)
    # 用户排过的在前；其余按巧合、对起来、固执、空白、数量，同类里难得的在前
    keep.sort(key=lambda egg: (egg.get('order', 1e9), KINDS.index(egg['kind']), -RARITIES.index(egg['rarity'])))
    chosen = [egg for egg in keep if egg.get('sent') != egg['rarity']] if args.new else keep
    chosen = chosen[:args.top]
    if bad:
        print('这些没有写进去：\n  ' + '\n  '.join(bad))
    if not chosen:
        save(args.archive, archive)
        sys.exit('没有新的成就，不用打扰用户' if args.new else '还没有能交的成就')
    with open(args.output, 'w', encoding='utf-8') as f:
        f.write('\n\n'.join('%s %s【%s】%s[码:%s]\n%s\n%s' % (
            egg.get('emoji', '🏅'), egg['name'], ranks[RARITIES.index(egg['rarity'])],
            '[图:%s]' % egg['art'] if egg.get('art') else '', egg['code'], egg['fact'], egg['punch']) for egg in chosen) + '\n')
    for egg in chosen if args.new else keep:
        egg['sent'] = egg['rarity']
    save(args.archive, archive)
    print('%d 条 → %s' % (len(chosen), args.output))


parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
commands = parser.add_subparsers(dest='command', required=True)
commands.add_parser('plan').add_argument('archive')
writer = commands.add_parser('text')
writer.add_argument('archive')
writer.add_argument('output')
writer.add_argument('--lang', required=True)
writer.add_argument('--ranks')
writer.add_argument('--top', type=int)
writer.add_argument('--new', action='store_true')
args = parser.parse_args()
if args.command == 'plan':
    plan(load(args.archive))
else:
    text(load(args.archive), args)
