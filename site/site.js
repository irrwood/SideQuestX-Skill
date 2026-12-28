// 在线生成器：接在 cards.html 的脚本后面，用它的函数。粘贴就看；也能把全部成就装进一个链接
// 链接有两种，内容都在 # 后面，浏览器不会发给服务器：
//   #c=  网页和脚本做的：deflate 压缩，再每 8 字节写成 11 个字母数字。没有标点，聊天软件不会拆开它
//   #t=  AI 直接手写的：#t=语言&a=图&n=名字&r=品阶&f=发现&p=那句话&a=…&end，中文写成 %XX，空格写成 _
// 以前发出去的也要一直能打开：#z=（base64url）和用 ~ 隔开的 #t=
const HOME = 'https://irrwood.github.io/SideQuestX-Skill/'
const MAX = { link: 200000, text: 400000, eggs: 400, line: 300 }
const LONG = 4000
const TOP = 30 // 链接里最多带几枚，免得太长被截断。make_cards.py 的 --link 用同一个数

const bytes = async (data, stream) => new Uint8Array(await new Response(new Blob([data]).stream().pipeThrough(stream)).arrayBuffer())
const ABC = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
const WIDTH = [0, 2, 3, 5, 6, 7, 9, 10, 11] // 几个字节写成几个字符
async function pack(text) {
  const raw = await bytes(new TextEncoder().encode(text), new CompressionStream('deflate-raw'))
  let s = ''
  for (let i = 0; i < raw.length; i += 8) {
    const part = raw.subarray(i, i + 8)
    let n = part.reduce((n, b) => n << 8n | BigInt(b), 0n), chars = ''
    for (let k = WIDTH[part.length]; k; k--) { chars = ABC[n % 62n] + chars; n /= 62n }
    s += chars
  }
  return s
}
function unbase62(code) {
  const out = []
  for (let i = 0; i < code.length; i += 11) {
    const part = code.slice(i, i + 11), size = WIDTH.indexOf(part.length)
    let n = 0n
    for (const c of part) n = n * 62n + BigInt(ABC.indexOf(c))
    if (size < 1 || n >> BigInt(size * 8)) break
    for (let k = size - 1; k >= 0; k--) out.push(Number(n >> BigInt(k * 8) & 255n))
  }
  return Uint8Array.from(out)
}
async function unpack(kind, code) {
  if (!code || code.length > MAX.link) throw new Error('link')
  const raw = kind === 'c' ? unbase62(code) : Uint8Array.from(atob(code.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0))
  // 边解边数，免得一小段展开成几百兆
  const reader = new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader(), parts = []
  let partial = false
  for (let size = 0; ;) {
    // 链接被截断时，前面解得开的照样用
    const { done, value } = await reader.read().catch(() => { partial = true; return { done: true } })
    if (done) break
    if ((size += value.length) > MAX.text) { reader.cancel(); throw new Error('size') }
    parts.push(value)
  }
  let text = new TextDecoder('utf-8', { fatal: !partial }).decode(await new Blob(parts).arrayBuffer())
  if (partial) text = text.slice(0, Math.max(0, text.lastIndexOf('\n\n')))
  return { text, partial }
}

// 链接里只放成就本身：AI 前后说的话不带。清单里的代码网页自己查得到，也不带
function lean() {
  const known = Object.fromEntries(Object.entries(JSON.parse($('codes').textContent)).map(([name, code]) => [plain(name), code]))
  return `[lang:${lang}]\n` + eggs.slice(0, TOP).map(e => [
    `${e.emoji} ${e.name}【${rank(e)}】${e.art ? `[图:${e.art}]` : ''}${known[plain(e.name)] === e.code ? '' : `[码:${e.code}]`}`.trim(), e.fact, e.punch
  ].filter(Boolean).join('\n')).join('\n\n')
}

// ---- 明文链接。各家聊天软件会把它编码成不同的样子，AI 也会写错：能读的都读出来，坏的一条只影响自己
const KEYS = {} // 清单里每条的图 → [代码, 品阶, 中文名, 中文那句话, 英文名, 英文那句话]，由 site/build.py 从 ideas.md 填进来
function decode(text) {
  // 只还原合法的 %XX，「38%」这种照原样留着；有的软件会编码两遍
  const once = s => s.replace(/(?:%[0-9a-f]{2})+/gi, run => {
    try { return decodeURIComponent(run) } catch {
      return new TextDecoder().decode(Uint8Array.from(run.slice(1).split('%'), h => parseInt(h, 16)))
    }
  })
  text = once(text)
  return /(?:%[0-9a-f]{2}){2}/i.test(text) ? once(text) : text
}
// 方括号和换行有特别的意思，不让内容带进来
const flat = s => s.replace(/[\r\n_]+/g, ' ').replace(/[\uFFFD\p{Cc}]/gu, '').replace(/【/g, '〔').replace(/】/g, '〕').replace(/\[/g, '〔').replace(/\]/g, '〕').replace(/\s+/g, ' ').trim()
/// &n= 这样写明的五段。清单里的可以只写图和发现，其余照清单补
function fields(one, code) {
  const got = {}
  one.split(/&(?=[nrfp]=)/i).forEach((s, i) => { got[i ? s[0].toLowerCase() : 'a'] = flat(i ? s.slice(2) : s) })
  const idea = Object.hasOwn(KEYS, got.a.toLowerCase()) ? KEYS[got.a.toLowerCase()] : []
  const at = code === 'zh-Hans' || !idea[4] ? 2 : 4
  if (!got.f) return null
  return [got.a, got.n || idea[at] || '', Object.hasOwn(RARITY, (got.r ?? '').toLowerCase()) ? got.r : idea[1] ?? 'common', got.f, got.p || idea[at + 1] || '']
}
/// 从聊天里复制出来、丢了 ~ 的：靠图的键、品阶的词和第一个句号重新分开
function glued(one) {
  const key = Object.keys(ART).filter(k => one.startsWith(k)).sort((a, b) => b.length - a.length)[0] ?? one.match(EMOJI)?.[0] ?? ''
  const rest = one.slice(key.length), word = rest.match(GLUED)
  if (!word) return null
  const [, fact, punch] = word[3].match(/^(.*?(?:[。！？]|[.!?](?=\s|\p{Lu})))(.*)$/u) ?? [, word[3], '']
  return [key, word[1], word[2], fact, punch].map(s => s.trim())
}
const GLUED = new RegExp(`^(.{1,50}?)(${Object.keys(RARITY).sort((a, b) => b.length - a.length).join('|')})(.+)$`, 'iu')
function readPlain(hash) {
  if (hash.length > MAX.link) return null
  let body = decode(hash).replace(/&amp;/gi, '&').replace(/\\(?=[^\w\s])|\\(?=_)/g, '')
  const whole = /&end\W*$/i.test(body)
  body = body.replace(whole ? /&end\W*$/i : /(?:&a?|%[0-9a-f]?)$/i, '')
  // 说好了空格写成 _；习惯写成 + 的也认，「1+1」不动
  if (!/[_\s]/.test(body)) body = body.replace(/(?<=[\p{L}\p{P}\d])\+(?=\p{L})|(?<=[\p{L}\p{P}])\+(?=\d)/gu, ' ')
  const [head, ...list] = body.split(/&a=/i), code = known(flat(head))
  let lost = 0
  const out = []
  for (const one of list.slice(0, MAX.eggs)) {
    const named = /&[nrfp]=/i.test(one), parts = named ? fields(one, code) : one.includes('~') ? one.split('~').map(flat) : glued(flat(one))
    if (!parts) { lost++; continue }
    const at = parts.findIndex((p, i) => i < 3 && Object.hasOwn(RARITY, p.toLowerCase()))
    // 品阶前面是图和名字，后面是发现和那句话
    const before = at < 0 ? parts.slice(0, 2) : parts.slice(0, at), after = (at < 0 ? parts.slice(2) : parts.slice(at + 1)).filter(Boolean)
    let [key = '', name = ''] = before.length > 1 ? before : Object.hasOwn(ART, before[0] ?? '') ? before : ['', before[0]]
    const art = Object.hasOwn(ART, key.toLowerCase()) ? key.toLowerCase() : null
    name ||= art ? ART[art].name : ''
    if (!name || !after.length) { lost++; continue }
    const emoji = (art ? ART[art].emoji.match(EMOJI)?.[0] : key.match(EMOJI)?.[0]) ?? ''
    // 内容里碰巧像标题的（末尾写着品阶），去掉括号，免得多出一枚
    const line = s => (HEAD.test(clean(s)) ? s.replace(/[()（）]/g, ' ') : s).slice(0, MAX.line)
    out.push(`${name.match(EMOJI) ? '' : emoji + ' '}${name.slice(0, 50)}【${at < 0 ? 'Common' : parts[at]}】${art ? `[图:${art}]` : ''}${art && KEYS[art] ? `[码:${KEYS[art][0]}]` : ''}\n${after.slice(0, 2).map(line).join('\n')}`)
  }
  return { text: (code ? `[lang:${code}]\n` : '') + out.join('\n\n'), partial: !whole || lost > 0 }
}
const tidy = text => text.split(/\r?\n/).map(line => line.slice(0, MAX.line)).join('\n')

/// 从网址或粘贴的文字里找出链接带的内容。后面多粘了括号之类的不要紧
async function readLink(text) {
  const link = text.match(/#([czt])=(.*)$/s)
  if (!link) return null
  const got = link[1] === 't' ? readPlain(link[2]) : await unpack(link[1], link[2].match(link[1] === 'c' ? /^[A-Za-z0-9]*/ : /^[\w-]*/)[0])
  return got && { ...got, text: tidy(got.text) }
}
function reveal(got) {
  if (!got || parse(got.text).found.length > MAX.eggs || !show(got.text)) return false
  gap.hidden = !got.partial
  return true
}
async function begin() {
  const linked = /^#[czt]=/.test(location.hash)
  if (linked) { if (reveal(await readLink(location.hash).catch(() => null))) return }
  else {
    let text = null
    try { text = sessionStorage.getItem('sqx-text') } catch {}
    if (text && await take(text)) return
  }
  await ask()
  if (linked) $('wrong').textContent = T.broken
}
/// 粘贴进来的：先当成就文字认，认不出再看是不是粘了链接
async function take(text) {
  return show(text) || reveal(await readLink(text).catch(() => null))
}

const gap = make('p'); gap.id = 'gap'; gap.hidden = true; $('result').prepend(gap)
const tools = make('div'), link = make('button', 'cap tinted'), note = make('p')
tools.id = 'tools'; tools.append(link, note)
document.querySelector('footer').before(tools)
link.onclick = async () => {
  const url = HOME + '#c=' + await pack(lean())
  await toClipboard(url, link, 'link')
  tell(url.length > LONG)
}
function tell(long) {
  const part = eggs.length > TOP ? T.part.replace('{n}', TOP).replace('{all}', eggs.length) : ''
  note.textContent = [part, long ? T.long : '', T.linkNote].filter(Boolean).join(' ')
}
async function toClipboard(text, button, key) {
  let done = false
  try { await navigator.clipboard.writeText(text); done = true } catch {
    const box = make('textarea'); box.value = text; document.body.append(box); box.select()
    try { done = document.execCommand('copy') } catch {}
    box.remove()
  }
  if (done) { button.textContent = T.copied; setTimeout(() => { button.textContent = T[key] }, 1600) }
}
const prompt = make('button', 'cap dark'); prompt.id = 'prompt'
prompt.onclick = () => toClipboard(T.prompt, prompt, 'copyPrompt')
$('pasteSub').after(prompt)

// 接上原来的几个动作
const baseSpeak = speak, baseAsk = ask, baseShow = show
speak = code => { baseSpeak(code); prompt.textContent = T.copyPrompt; link.textContent = T.link; gap.textContent = T.partial }
ask = async () => { tools.hidden = true; await baseAsk() }
show = text => { gap.hidden = true; const ok = baseShow(text); if (ok) tell(false); tools.hidden = !ok || !('CompressionStream' in window); return ok }
$('make').onclick = async () => {
  const text = $('input').value
  if (!await take(text)) { $('wrong').textContent = T.wrong; return }
  // 刷新还在；关掉这个标签页就没了
  try { sessionStorage.setItem('sqx-text', text) } catch {}
}
$('again').onclick = () => {
  try { sessionStorage.removeItem('sqx-text') } catch {}
  history.replaceState(null, '', location.pathname)
  speak(navigator.languages.map(known).find(Boolean) ?? 'en'); $('input').value = ''; $('make').disabled = true; ask()
}
addEventListener('hashchange', () => location.reload())
speak(lang)

// 字体要从网上取：先等一会儿，来不及就先显示，到了再重画
const ready = Promise.all(FONTS.map(f => document.fonts.load(f, '人A1’'))).catch(() => {})
let late = false
Promise.race([ready, new Promise(ok => setTimeout(() => { late = true; ok() }, 2500))]).then(begin)
ready.then(() => { if (late && !$('result').hidden) { eggs.forEach(e => { e.plan = null }); turn(at) } })
