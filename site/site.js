// 在线生成器：接在 cards.html 的脚本后面，用它的函数。粘贴就看；也能把全部成就装进一个链接
// 链接：#z= 后面是 deflate 压缩再 base64url 的文字。# 后面的内容浏览器不会发给服务器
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
const tidy = text => text.split(/\r?\n/).map(line => line.slice(0, MAX.line)).join('\n')

async function begin() {
  const code = location.hash.match(/^#z=(.*)$/)?.[1]
  let text = null, broken = false
  if (code) try { text = tidy(await unpack(code)) } catch { broken = true }
  else try { text = sessionStorage.getItem('sqx-text') } catch {}
  if (text && parse(text).found.length <= MAX.eggs && show(text)) return
  await ask()
  if (broken || (code && text)) $('wrong').textContent = T.broken
}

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
speak = code => { baseSpeak(code); prompt.textContent = T.copyPrompt; link.textContent = T.link }
ask = async () => { tools.hidden = true; await baseAsk() }
show = text => { const ok = baseShow(text); if (ok) tell(false); tools.hidden = !ok || !('CompressionStream' in window); return ok }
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
