<p align="center"><img src="docs/icon.png" width="96" alt="Side Quest X"></p>
<h1 align="center">Side Quest X Skill</h1>
<p align="center">Turn your inbox into funny, true life achievements.</p>
<p align="center"><b>English</b> · <a href="README.zh-CN.md">简体中文</a></p>
<p align="center"><img src="docs/cards-en.png" width="820" alt="Three achievement cards made by this skill: A Thousand Unread, Straight to Dinner and Forgot-Password Master"></p>

*Example cards with made-up numbers.*

## Quick start

**1. Send this to an AI that can read your email and open web pages:**

```text
Read email-achievements/SKILL.md in https://github.com/irrwood/SideQuestX-Skill and follow it to mine my inbox for achievements.
Before you start, ask me which mailboxes to look at and which topics to avoid. Read only: never send, delete or change anything.
Keep every one that is true and funny, with no limit on how many. Write everything in English.
Don't build a web page. Follow the section "给用户一个链接 / Link" to give me the achievements as one link I can tap, with the full text in a code block below it.
```

**2. Tap the link it gives you.** Your cards open right away.

If the link doesn't open, or you have more achievements than it holds (10 to 30), paste the text from the answer into the [generator](https://irrwood.github.io/SideQuestX-Skill/) to see them all.

Want another language? Open the generator: it gives you the prompt in the language of your browser, from the 11 built in. For any other language, change "English" in the prompt.

### If it doesn't fit your AI

- **It can't open web pages**: attach [SKILL.md](email-achievements/SKILL.md), [ideas.md](email-achievements/references/ideas.md) and [rules.json](email-achievements/references/rules.json), and replace the first line with "Follow the attached SKILL.md to mine my inbox for achievements."
- **It can't read your email**: add "You can't see my email, so first give me 8 searches to run. I'll send back the counts and dates."
- **Claude Code**: add "First install the email-achievements folder into ~/.claude/skills/." After that, "mine my inbox for achievements" is enough.
- **The link breaks off halfway**: tell it "The link must not contain spaces, emoji or non-English characters. Redo it as SKILL.md says." Or paste the broken link into the generator as it is.
- **You want an offline file**: replace the last line with "Make the web page with the skill's own template, assets/cards.html. Don't design your own or change its style. Give me the HTML file."

### Follow-ups

- Another batch, more embarrassing this time.
- Travel only: trains, flights and hotels. Build a table of trips first.
- Only 2025. Make it a year in review.
- Drop number 3, merge the two about games, and rebuild the page.
- Check only the mail that came in since last time. Anything new?
- Make a light page, under 1 MB.
- Switch everything to Spanish, the page too.

## The page

One achievement at a time, with the whole collection below. Each one can be saved as an image. Your achievements stay on your device and are never uploaded. A private link keeps them after the `#`, a part browsers don't send to the server, but anyone who has the link can read it. The page loads its fonts and pictures from GitHub, so GitHub can see your IP address and which of the generic pictures were requested, but nothing from your email. An HTML file made by your AI also works offline; for one that never connects, ask for `--offline`. Where scripts can't run, such as some chat previews, it shows a plain list with every achievement and picture.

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
