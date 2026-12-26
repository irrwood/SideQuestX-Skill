# The generator page

`index.html` in the repo root is generated. Don't edit it by hand.

- `site.js`: pasting, private links and the copyable prompt
- `words.json`: the text for those parts, in 11 languages
- everything else comes from `email-achievements/assets/cards.html`

After changing any of them, run `python3 site/build.py` and commit the result, including `site/fonts/` and `site/art/`.

A private link holds at most 30 achievements. That number is `TOP` in both `site.js` and `email-achievements/scripts/make_cards.py`.
