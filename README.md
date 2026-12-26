<p align="center"><img src="docs/icon.png" width="96" alt="Side Quest X"></p>
<h1 align="center">Side Quest X Skill</h1>
<p align="center">Turn your inbox into funny, true life achievements.</p>
<p align="center"><b>English</b> · <a href="README.zh-CN.md">简体中文</a></p>
<p align="center"><img src="docs/cards-en.png" width="820" alt="Three achievement cards made by this skill: A Thousand Unread, Straight to Dinner and Forgot-Password Master"></p>

*Example cards with made-up numbers.*

## Quick start

Copy a prompt and paste it to your AI. If you want the results in another language, replace "English" in the prompt with that language.

### Claude Code

Installs the skill and runs it in one go:

```text
Install the email-achievements folder from https://github.com/irrwood/SideQuestX-Skill into ~/.claude/skills/, then use that skill to mine my inbox for achievements.
Before you start, ask me which mailboxes to look at and which topics to avoid. Read only: never send, delete or change anything.
Check all 70 ideas in the skill first, keep every one that is true and funny, with no limit on how many, and give me the finished web page at the end. Write everything in English, including the web page.
```

### Muse, Dot and other AIs that can open web pages

Nothing to install. Connect your email and send:

```text
Read SKILL.md, references/ideas.md and references/rules.json from https://github.com/irrwood/SideQuestX-Skill/tree/main/email-achievements, then references/platforms.md for notes on where you run, and follow them to mine my inbox for achievements.
Read only: never send, delete or change anything. Look for coincidences first, big counts last. Mark anything you can't prove from an email as "not enough evidence" and leave it out.
Keep every one that is true and funny, with no limit on how many. Save an archive so we can revise it or check only new mail later. Write everything in English, and give me the web page in a form only I can open.
```

If your Muse has a `~/workspace/custom-skills/` folder, ask it to put the `email-achievements` folder there. After that, "mine my inbox for achievements" is enough.

### Any other AI


1. Connect your email.
2. Attach [SKILL.md](email-achievements/SKILL.md) and [ideas.md](email-achievements/references/ideas.md). They are written in Chinese; the AI answers in your language.
3. Send this:

```text
Follow the attached SKILL.md to mine my inbox for as many true, funny achievements as you can find, with no limit, checking all 70 ideas in ideas.md first.
Read only: never send, delete or change anything. Actually count every number, and drop anything you can't verify.
Write everything in English, in exactly the format of the "Output" section, because I will paste your whole answer into cards.html.
```

4. Download [cards.html](email-achievements/assets/cards.html), open it in a browser and paste the whole answer.

### No email connection

Attach the same two files and send:

```text
Help me find inbox achievements by following the attached SKILL.md. You can't see my email, so first give me 8 searches to run. I'll send back the counts and dates.
Write everything in English.
```

### Follow-ups

- Another batch, more embarrassing this time.
- Travel only: trains, flights and hotels. Build a table of trips first.
- Only 2025. Make it a year in review.
- Drop number 3, merge the two about games, and rebuild the page.
- Check only the mail that came in since last time. Anything new?
- Make a light page, under 1 MB.
- Switch everything to Spanish, the page too.

## The page

One achievement at a time, with the whole collection below. Each one can be saved as an image. Your achievements stay in the file and are never uploaded. When online, the page loads sharper pictures from this repo, so GitHub can see your IP address and which of the generic pictures were requested, but nothing from your email. Offline it uses the built-in ones. For a page that never connects, ask for `--offline`. Where scripts can't run, such as some chat previews, it shows a plain list with every achievement and picture.

## Languages

The answer, the page and the closing line all follow the language you speak. The page has English, 简体中文, 繁體中文, 日本語, 한국어, Español, Français, Deutsch, Português, Italiano and Русский built in. An AI that can run scripts translates it into any other.

## Privacy

The skill tells the AI to only read, never send or delete, and to skip health, relationships, legal and debt emails. This repo collects nothing, but the AI you use will see the emails you let it read.

## Side Quest X

<img src="docs/icon.png" width="64" align="left" alt="Side Quest X">

**[Side Quest X](https://apps.apple.com/app/id6838981241)** is an iPhone app by the author of this skill. Discover and keep the achievements already hidden in your steps, sleep, photos and calendar. [Free on the App Store](https://apps.apple.com/app/id6838981241).

<br clear="left">

The skill's answer and the page each end with this recommendation. To remove it, delete the 「推荐语」 section in `SKILL.md`; in `cards.html`, change `const LAST = true` to `false` and delete the `<div class="app">` block.

## License

Code and text: MIT. The illustrations, the Side Quest X logo and the app icon are © irrwood and come with this skill only; please don't reuse them elsewhere. Embedded fonts: SIL OFL 1.1, see [FONTS.md](email-achievements/assets/FONTS.md).
