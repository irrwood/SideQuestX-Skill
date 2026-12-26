// 在线生成器：接在 cards.html 的脚本后面，用它的函数。粘贴就看；也能把全部成就装进一个链接
// 链接有两种，内容都在 # 后面，浏览器不会发给服务器：
//   #z=  网页和脚本做的：deflate 压缩再 base64url 的文字
//   #t=  AI 直接手写的明文：#t=语言&a=图~名字~品阶~发现~那句话&a=…&end，空格写成 _
const HOME = 'https://irrwood.github.io/SideQuestX-Skill/'
const MAX = { link: 200000, text: 400000, eggs: 400, line: 300 }
const LONG = 4000
const TOP = 30 // 链接里最多带几枚，免得太长被截断。make_cards.py 的 --link 用同一个数

const bytes = async (data, stream) => new Uint8Array(await new Response(new Blob([data]).stream().pipeThrough(stream)).arrayBuffer())
async function pack(text) {
  const raw = await bytes(new TextEncoder().encode(text), new CompressionStream('deflate-raw'))
  let s = ''
  for (const b of raw) s += String.fromCharCode(b)
  return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '')
}
async function unpack(code) {
  if (code.length > MAX.link || !/^[\w-]+$/.test(code)) throw new Error('link')
  const raw = Uint8Array.from(atob(code.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0))
  // 边解边数，免得一小段展开成几百兆
  const reader = new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate-raw')).getReader(), parts = []
  for (let size = 0; ;) {
    const { done, value } = await reader.read()
    if (done) break
    if ((size += value.length) > MAX.text) { reader.cancel(); throw new Error('size') }
    parts.push(value)
  }
  return new TextDecoder('utf-8', { fatal: true }).decode(await new Blob(parts).arrayBuffer())
}

// 链接里只放成就本身：AI 前后说的话不带。清单里的代码网页自己查得到，也不带
function lean() {
  const known = Object.fromEntries(Object.entries(JSON.parse($('codes').textContent)).map(([name, code]) => [plain(name), code]))
  return `[lang:${lang}]\n` + eggs.slice(0, TOP).map(e => [
    `${e.emoji} ${e.name}【${rank(e)}】${e.art ? `[图:${e.art}]` : ''}${known[plain(e.name)] === e.code ? '' : `[码:${e.code}]`}`.trim(), e.fact, e.punch
  ].filter(Boolean).join('\n')).join('\n\n')
}

// ---- 明文链接。各家聊天软件会把它编码成不同的样子，AI 也会写错：能读的都读出来，坏的一条只影响自己
const KEYS = {} // 清单里每条的图 → 代码，由 site/build.py 从 ideas.md 填进来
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
function readPlain(hash) {
  if (hash.length > MAX.link) return null
  let body = decode(hash).replace(/&amp;/gi, '&').replace(/\\(?=[^\w\s])|\\(?=_)/g, '')
  const whole = /&end\W*$/i.test(body)
  body = body.replace(whole ? /&end\W*$/i : /(?:&a?|%[0-9a-f]?)$/i, '')
  // 说好了空格写成 _；习惯写成 + 的也认，「1+1」不动
  if (!/[_\s]/.test(body)) body = body.replace(/(?<=[\p{L}\p{P}\d])\+(?=\p{L})|(?<=[\p{L}\p{P}])\+(?=\d)/gu, ' ')
  const [head, ...list] = body.split(/&a=/i)
  // 方括号和换行有特别的意思，不让内容带进来
  const flat = s => s.replace(/[\r\n_]+/g, ' ').replace(/[\uFFFD\p{Cc}]/gu, '').replace(/【/g, '〔').replace(/】/g, '〕').replace(/\[/g, '〔').replace(/\]/g, '〕').replace(/\s+/g, ' ').trim()
  let lost = 0
  const out = []
  for (const one of list.slice(0, MAX.eggs)) {
    const parts = one.split('~').map(flat)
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
    out.push(`${name.match(EMOJI) ? '' : emoji + ' '}${name.slice(0, 50)}【${at < 0 ? 'Common' : parts[at]}】${art ? `[图:${art}]` : ''}${art && KEYS[art] ? `[码:${KEYS[art]}]` : ''}\n${after.slice(0, 2).map(line).join('\n')}`)
  }
  const code = known(flat(head))
  return { text: (code ? `[lang:${code}]\n` : '') + out.join('\n\n'), partial: !whole || lost > 0 }
}
const tidy = text => text.split(/\r?\n/).map(line => line.slice(0, MAX.line)).join('\n')

async function begin() {
  const code = location.hash.match(/^#z=(.*)$/)?.[1]
  const written = location.hash.match(/^#t=(.*)$/s)?.[1]
  let text = null, broken = false
  if (code) try { text = tidy(await unpack(code)) } catch { broken = true }
  else if (written != null) {
    const got = readPlain(written)
    if (got && show(got.text)) { gap.hidden = !got.partial; return }
    broken = true
  } else try { text = sessionStorage.getItem('sqx-text') } catch {}
  if (text && parse(text).found.length <= MAX.eggs && show(text)) return
  await ask()
  if (broken || (code && text)) $('wrong').textContent = T.broken
}

const gap = make('p'); gap.id = 'gap'; gap.hidden = true; $('result').prepend(gap)
const tools = make('div'), link = make('button', 'cap tinted'), note = make('p')
tools.id = 'tools'; tools.append(link, note)
document.querySelector('footer').before(tools)
link.onclick = async () => {
  const url = HOME + '#z=' + await pack(lean())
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
$('make').onclick = () => {
  const text = $('input').value
  if (!show(text)) { $('wrong').textContent = T.wrong; return }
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
