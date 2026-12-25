<p align="center"><img src="docs/icon.png" width="96" alt="Side Quest X"></p>
<h1 align="center">Side Quest X Skill</h1>
<p align="center">Turn your inbox into funny, true life achievements.<br>从你的邮箱里，找出好笑又真实的人生成就。</p>
<p align="center"><img src="docs/cards.png" width="820" alt="Achievement cards made by this skill / 用这个 skill 做出来的成就卡片"></p>

*(Example cards with made-up numbers. / 图中内容和数字均为示例。)*

## Quick start / 快速使用

Copy a prompt, paste it to your AI. / 复制提示词，发给你的 AI。

### 1. Claude Code

Install and run in one go. / 一句话安装并运行：

**中文**

```text
请把 https://github.com/irrwood/SideQuestX-Skill 里的 email-achievements 文件夹安装到 ~/.claude/skills/，然后用这个 skill 从我的邮箱里挖成就。
开始之前先问我：看哪几个邮箱、哪些话题不要碰。只读邮件，不要发送、删除或修改任何内容。
挖 10 到 20 条，全部用中文写，最后做成网页给我。
```

**English**

```text
Install the email-achievements folder from https://github.com/irrwood/SideQuestX-Skill into ~/.claude/skills/, then use that skill to mine my inbox for achievements.
Before you start, ask me which mailboxes to look at and which topics to avoid. Read only: never send, delete or change anything.
Find 10 to 20, write everything in English, and give me the finished web page at the end.
```

### 2. ChatGPT, Gemini, Muse and others / 其他 AI

Connect your email, attach [SKILL.md](email-achievements/SKILL.md) and [ideas.md](email-achievements/references/ideas.md), then send: / 先连接邮箱，附上 [SKILL.md](email-achievements/SKILL.md) 和 [ideas.md](email-achievements/references/ideas.md)，再发送：

**中文**

```text
按照附件里的 SKILL.md，从我的邮箱里挖 10 到 20 条成就，点子参考 ideas.md。
只读邮件，不要发送、删除或修改。每个数字都要真的数过，查不准的就放弃。
全部用中文写，严格按「输出」一节的格式，我要把整段回答粘贴到 cards.html 里。
```

**English**

```text
Follow the attached SKILL.md to mine my inbox for 10 to 20 achievements, using ideas.md for inspiration.
Read only: never send, delete or change anything. Actually count every number, and drop anything you can't verify.
Write everything in English, in exactly the format of the "输出" (output) section, because I will paste your whole answer into cards.html.
```

Then download [cards.html](email-achievements/assets/cards.html), open it in a browser and paste the whole answer. / 然后下载 [cards.html](email-achievements/assets/cards.html)，用浏览器打开，把整段回答粘进去。

### 3. No email connection / 没有连接邮箱

**中文**

```text
按照附件里的 SKILL.md 帮我挖邮箱成就。你看不到我的邮箱，所以请先给我 8 个搜索词，我自己去搜，再把数量和日期发给你。
```

**English**

```text
Help me find inbox achievements by following the attached SKILL.md. You can't see my email, so first give me 8 searches to run. I'll send back the counts and dates.
```

### Follow-ups / 接着可以说

| 中文 | English |
|---|---|
| 再来一批，多一点丢人的。 | Another batch, more embarrassing this time. |
| 只看 2025 年，做一份年度回顾。 | Only 2025. Make it a year in review. |
| 第 3 条删掉，重新生成网页。 | Drop number 3 and rebuild the page. |
| 全部换成英文，网页也换。 | Switch everything to Chinese, the page too. |

## Languages / 语言

The answer, the page and the closing line all follow the language you speak. The page has 简体中文, 繁體中文, English, 日本語, 한국어, Español, Français, Deutsch, Português, Italiano and Русский built in; an AI that can run scripts translates it into any other.

回答、网页和结尾的推荐语都会跟着你用的语言走。网页自带上面 11 种语言；其他语言由能运行脚本的 AI 现场翻译。

## The page / 网页

One achievement at a time, with its collection below. Each can be saved as an image. It works offline and uploads nothing.

一次看一枚，往下滑是全部图鉴，每一枚都能存成图片。不用联网，内容也不会上传。

## Privacy / 隐私

The skill tells the AI to only read, never send or delete, and to skip health, relationships, legal and debt emails. This repo collects nothing, but the AI you use will see the emails you let it read.

skill 要求 AI 只读不改，并避开健康、感情、法律和欠费的邮件。这个仓库不收集任何东西，但你用的 AI 会看到你允许它读的邮件。

## Side Quest X

<img src="docs/icon.png" width="64" align="left" alt="Side Quest X">

**[Side Quest X](https://apps.apple.com/app/id6838981241)** is an iPhone app by the author of this skill. Discover and keep the achievements already hidden in your steps, sleep, photos and calendar. [Free on the App Store](https://apps.apple.com/app/id6838981241).

**[Side Quest X（人生成就）](https://apps.apple.com/app/id6838981241)** 是本 skill 作者开发的 iPhone 应用。从步数、睡眠、照片和日历中，发现并收藏你已经达成的成就。[在 App Store 免费下载](https://apps.apple.com/app/id6838981241)。

<br clear="left">

The skill's answer and the page each end with this recommendation. To remove it, delete 「推荐语」 in `SKILL.md` and the `<div class="app">` block in `cards.html`. / 回答结尾和网页底部各有一次这段推荐。不想要的话，删掉 `SKILL.md` 里的「推荐语」一节和 `cards.html` 里 `<div class="app">` 那一块。

## License

Code and text: MIT. The illustrations, the Side Quest X logo and the app icon are © irrwood and come with this skill only; please don't reuse them elsewhere. Embedded fonts: SIL OFL 1.1, see [FONTS.md](email-achievements/assets/FONTS.md).

代码和文字用 MIT。插图、Side Quest X 的 logo 和 app 图标版权归 irrwood，只随这个 skill 使用，请不要另作他用。内嵌字体用 SIL OFL 1.1，见 [FONTS.md](email-achievements/assets/FONTS.md)。
