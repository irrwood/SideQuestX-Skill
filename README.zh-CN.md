<p align="center"><img src="docs/icon.png" width="96" alt="Side Quest X"></p>
<h1 align="center">Side Quest X Skill</h1>
<p align="center">从你的邮箱里，找出好笑又真实的人生成就。</p>
<p align="center"><a href="README.md">English</a> · <b>简体中文</b></p>
<p align="center"><img src="docs/cards-zh.png" width="820" alt="用这个 skill 做出来的三张成就卡片：一千封未读、会员费刚付完就开吃、忘记密码大师"></p>

*图中内容和数字均为示例。*

## 快速使用

**1. 把这段发给能看你邮箱、能打开网页的 AI：**

```text
请读 https://github.com/irrwood/SideQuestX-Skill 里的 email-achievements/SKILL.md，照着做，从我的邮箱里挖成就。
开始前先问我看哪几个邮箱、哪些话题不要碰。只读邮件，不要发送、删除或修改。
真实又好笑的全部留下，不限数量。全部用中文写。
不用做网页。照「给用户一个链接」一节，把成就写成一个能直接点开的链接给我，全部文字放在链接下面的一个代码块里。
```

**2. 点开它给你的链接。** 你的成就卡片马上就能看。

链接打不开，或者成就比链接能带的多（10 到 30 枚），就把回答里的文字粘贴到[生成器](https://irrwood.github.io/SideQuestX-Skill/)，能看到全部。

想要别的语言，直接打开生成器，它会按浏览器的语言给出提示词，自带 11 种。其他语言，把提示词里的「中文」换掉就行。

### 你的 AI 不太一样时

- **不能打开网页**：附上 [SKILL.md](email-achievements/SKILL.md)、[ideas.md](email-achievements/references/ideas.md) 和 [rules.json](email-achievements/references/rules.json)，把第一行换成「按照附件里的 SKILL.md，从我的邮箱里挖成就。」
- **看不到你的邮箱**：加一句「你看不到我的邮箱，所以请先给我 8 个搜索词，我自己去搜，再把数量和日期发给你。」
- **Claude Code**：加一句「先把 email-achievements 文件夹安装到 ~/.claude/skills/。」以后说「挖一下我的邮箱成就」就行。
- **链接断成两截，点不开**：对它说「链接里不能有中文，照 SKILL.md 重做一次」。也可以把断掉的链接整段复制，粘贴到生成器。
- **想要离线文件**：把最后一行换成「用 skill 自带的模板 assets/cards.html 做成网页，不要自己设计，也不要改样式，把 HTML 文件给我。」

### 接着可以说

- 再来一批，多一点丢人的。
- 只挖旅行的：火车票、机票、酒店，先按行程列一张表。
- 只看 2025 年，做一份年度回顾。
- 第 3 条删掉，两条游戏的合并，重新生成网页。
- 只查上次之后的新邮件，看看有没有新成就。
- 做一份 1MB 以内的轻量网页。
- 全部换成英文，网页也换。

## 网页

一次看一枚，往下滑是全部图鉴，每一枚都能存成图片。成就只留在你的设备上，不会上传。专属链接把内容放在 `#` 后面，浏览器不会把这部分发给服务器，但拿到链接的人都能看到。网页的字体和配图从 GitHub 取，GitHub 能看到你的 IP 和取了哪几张通用配图，看不到任何邮件内容；AI 做的 HTML 文件断网也能用；想要完全不联网的，让它加上 `--offline`。有些聊天软件的预览不能运行脚本，那里会显示一份静态的，全部成就和配图都在。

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
