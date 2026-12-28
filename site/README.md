# The generator page

`index.html` in the repo root is generated. Don't edit it by hand.

- `site.js`: pasting, private links and the copyable prompt
- `words.json`: the text for those parts, in 11 languages
- everything else comes from `email-achievements/assets/cards.html`

After changing any of them, run `python3 site/build.py` and commit the result, including `site/fonts/` and `site/art/`.

A link an AI writes by hand starts with `#t=`; its format is in `email-achievements/SKILL.md`. The picture-to-code table for it comes from `references/ideas.md`, so rebuild after adding an idea.

A `#c=` link (compressed, letters and digits only) holds at most 30 achievements. That number is `TOP` in `site.js`, `email-achievements/scripts/make_cards.py` and the snippet in `email-achievements/SKILL.md`.

Older links must keep opening: `#z=` (base64url) and `#t=` with `~` between the fields.
