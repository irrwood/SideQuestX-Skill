#!/usr/bin/env python3
"""成就代码：每种成就一个，全宇宙不重复，发了就不改、不回收。只用 Python 标准库，不连网。

    python3 new_code.py [几个]        发新代码
    python3 new_code.py check 代码    这个代码对不对（抄错会认出来）
    python3 new_code.py fill 库/      给库里还没有代码的成就补上，已有的不动

代码 = sqx1 + 类型（q 是一种成就）+ 160 位随机数 + 6 个字符的校验，共 43 个字符。
写法和比特币 bc1p 地址一样（bech32m，BIP-350），开头不同，不会被当成钱包地址。
"""
import json, os, re, secrets, sys

HRP = 'sqx'
CHARS = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l'
BECH32M = 0x2bc830a3
KIND = 0    # q：一种成就。1（p）留给「某个人的某一次解锁」，还没启用


def _polymod(values):
    check = 1
    for value in values:
        top = check >> 25
        check = (check & 0x1ffffff) << 5 ^ value
        for i, g in enumerate((0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3)):
            if top >> i & 1:
                check ^= g
    return check


def _expand(hrp):
    return [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]


def bech32m(hrp, data):
    rest = _polymod(_expand(hrp) + data + [0] * 6) ^ BECH32M
    return hrp + '1' + ''.join(CHARS[d] for d in data + [rest >> 5 * (5 - i) & 31 for i in range(6)])


def bech32m_ok(text):
    if text not in (text.lower(), text.upper()):
        return False
    hrp, one, body = text.lower().rpartition('1')
    if not hrp or not one or len(body) < 6 or any(c not in CHARS for c in body):
        return False
    return _polymod(_expand(hrp) + [CHARS.index(c) for c in body]) == BECH32M


def mint(kind=KIND):
    """随机数来自操作系统的密码学随机源。不要改成用名字或编号算：那样重名就会重复"""
    number = secrets.randbits(160)
    return bech32m(HRP, [kind] + [number >> 5 * (31 - i) & 31 for i in range(32)])


def valid(code):
    """只认小写的那一种写法"""
    return isinstance(code, str) and len(code) == 43 and code.startswith(HRP + '1' + CHARS[KIND]) and bech32m_ok(code)


def fill(target):
    """返回补了几个。只插进新的一行，文件里别的地方原样不动"""
    path = os.path.join(target, 'sidequest.json') if os.path.isdir(target) else target
    with open(path, encoding='utf-8') as f:
        text = f.read()
    pack = json.loads(text)
    added = 0
    for egg in pack['eggs']:
        if 'code' in egg:
            continue
        egg['code'] = mint()
        added += 1
        text = re.sub(r'(\{\s*"id"\s*:\s*"%s"\s*,)(\s*)' % re.escape(egg['id']),
                      lambda m: '%s%s"code": "%s",%s' % (m[1], m[2], egg['code'], m[2]), text, count=1)
    try:
        same = json.loads(text) == pack
    except ValueError:
        same = False
    if not same:    # id 不在最前面之类的：整个重写一遍
        text = json.dumps(pack, ensure_ascii=False, indent=2) + '\n'
    if added:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(text)
    return added


def main(argv):
    if len(argv) == 2 and argv[0] == 'check':
        good = valid(argv[1])
        print('对' if good else '不对')
        return 0 if good else 1
    if len(argv) == 2 and argv[0] == 'fill':
        print('补了 %d 个代码' % fill(argv[1]))
        return 0
    if len(argv) > 1 or (argv and not argv[0].isdigit()):
        print(__doc__)
        return 2
    for _ in range(int(argv[0]) if argv else 1):
        print(mint())
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
