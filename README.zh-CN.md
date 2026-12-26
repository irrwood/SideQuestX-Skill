<p align="center"><img src="docs/icon.png" width="96" alt="Side Quest X"></p>
<h1 align="center">Side Quest X Skill</h1>
<p align="center">从你的邮箱里，找出好笑又真实的人生成就。</p>
<p align="center"><a href="README.md">English</a> · <b>简体中文</b></p>
<p align="center"><img src="docs/cards-zh.png" width="820" alt="用这个 skill 做出来的三张成就卡片：一千封未读、会员费刚付完就开吃、忘记密码大师"></p>

*图中内容和数字均为示例。*

## 快速使用

复制提示词，发给你的 AI。想要别的语言，把提示词里的「中文」换成那种语言就行。

### Claude Code

一段话安装并运行：

```text
请把 https://github.com/irrwood/SideQuestX-Skill 里的 email-achievements 文件夹安装到 ~/.claude/skills/，然后用这个 skill 从我的邮箱里挖成就。
开始之前先问我：看哪几个邮箱、哪些话题不要碰。只读邮件，不要发送、删除或修改任何内容。
先把 skill 里的 70 条点子全部对一遍，真实又好笑的全部留下，不限数量，最后做成网页给我。成就和网页全部用中文。
```

### Muse、Dot 等能打开网页的 AI

不用安装。连接邮箱后发送：

```text
请读 https://github.com/irrwood/SideQuestX-Skill/tree/main/email-achievements 里的 SKILL.md、references/ideas.md 和 references/rules.json，再看 references/platforms.md 里关于你的那一段，然后照着从我的邮箱里挖成就。
只读邮件，不要发送、删除或修改任何内容。先找巧合，单纯数量多的放最后；邮件里证明不了的标成「证据不足」，不要写进去。
真实又好笑的全部留下，不限数量。存一份存档，方便以后改稿和只查新邮件。成就和网页全部用中文，网页要只有我自己能打开。
```

如果你的 Muse 里有 `~/workspace/custom-skills/` 这个文件夹，可以让它把 `email-achievements` 放进去，以后说一句「挖一下我的邮箱成就」就行。

### 其他 AI


1. 连接你的邮箱。
2. 附上 [SKILL.md](email-achievements/SKILL.md) 和 [ideas.md](email-achievements/references/ideas.md)。
3. 发送这段：

```text
按照附件里的 SKILL.md，从我的邮箱里挖成就，真实又好笑的能挖多少就挖多少，不限数量，先把 ideas.md 里的 70 条全部对一遍。
只读邮件，不要发送、删除或修改。每个数字都要真的数过，查不准的就放弃。
全部用中文写，严格按「输出」一节的格式，我要把整段回答粘贴到 cards.html 里。
```

4. 下载 [cards.html](email-achievements/assets/cards.html)，用浏览器打开，把整段回答粘进去。

### 没有连接邮箱

附上同样两个文件，发送：

```text
按照附件里的 SKILL.md 帮我挖邮箱成就。你看不到我的邮箱，所以请先给我 8 个搜索词，我自己去搜，再把数量和日期发给你。
全部用中文写。
```

### 接着可以说

- 再来一批，多一点丢人的。
- 只挖旅行的：火车票、机票、酒店，先按行程列一张表。
- 只看 2025 年，做一份年度回顾。
- 第 3 条删掉，两条游戏的合并，重新生成网页。
- 只查上次之后的新邮件，看看有没有新成就。
- 做一份 1MB 以内的轻量网页。
- 全部换成英文，网页也换。

## 网页

一次看一枚，往下滑是全部图鉴，每一枚都能存成图片。成就只在这个文件里，不会上传。联网时，网页会从这个仓库取更清晰的配图，GitHub 能看到你的 IP 和取了哪几张通用配图，看不到任何邮件内容；没有网就用内嵌的图。想要完全不联网的网页，让 AI 加上 `--offline`。有些聊天软件的预览不能运行脚本，那里会显示一份静态的，全部成就和配图都在。

## 语言

回答、网页和结尾的推荐语都会跟着你用的语言走。网页自带简体中文、繁體中文、English、日本語、한국어、Español、Français、Deutsch、Português、Italiano 和 Русский；其他语言由能运行脚本的 AI 现场翻译。

## 隐私

skill 要求 AI 只读不改，并避开健康、感情、法律和欠费的邮件。这个仓库不收集任何东西，但你用的 AI 会看到你允许它读的邮件。

## Side Quest X

<img src="docs/icon.png" width="64" align="left" alt="Side Quest X">

**[Side Quest X（人生成就）](https://apps.apple.com/app/id6838981241)** 是本 skill 作者开发的 iPhone 应用。从步数、睡眠、照片和日历中，发现并收藏你已经达成的成就。[在 App Store 免费下载](https://apps.apple.com/app/id6838981241)。

<br clear="left">

回答结尾、网页最后一页和网页底部都有这段推荐。不想要的话，删掉 `SKILL.md` 里的「推荐语」一节，再把 `cards.html` 里的 `const LAST = true` 改成 `false`，并删掉 `<div class="app">` 那一块。

## 许可

代码和文字用 MIT。插图、Side Quest X 的 logo 和 app 图标版权归 irrwood，只随这个 skill 使用，请不要另作他用。内嵌字体用 SIL OFL 1.1，见 [FONTS.md](email-achievements/assets/FONTS.md)。
