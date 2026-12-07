# Reelmind

![Reelmind: from summary to method](banner.svg)

**Turn the reels you save into methods you will actually use, not summaries you will never read.**

Most people save hundreds of short videos and apply almost none of them. Reelmind is an open method (plus a Claude skill and a small OCR tool) that extracts the *mechanism* from a video: why it works, the steps, and when to use it. Then it checks the result with four quality tests and, across many videos, shows you what you keep collecting without acting on.

> **Status: early.** Reelmind is brand new. No stars, no users, no guarantees yet. It works for its author, and now it is open so others can try, break and improve it.

## Try it in your browser

Open the **Prompt Builder** (`index.html`, live via this repo's GitHub Pages link in the sidebar). Paste the text of one or more videos, press *Build prompt*, and copy the result into Claude or any AI chat. It runs entirely in your browser and uploads nothing. Tap *Load invented example* to see it in action.

## Why not just summarise?

A summary says what someone talked about. A method says what you do differently tomorrow.

| Summary | Reelmind extraction |
|---|---|
| "The creator explains morning routines" | **Principle:** why it works. **Protocol:** numbered steps. **Trigger:** the situation to use it in. **Effort:** minutes to first try |

If a video contains no method, Reelmind says so. It never invents one.

## What is inside

| File | What it does |
|---|---|
| `index.html` | Prompt Builder: paste video text, get a ready-to-use prompt (runs in the browser) |
| `banner.svg` | README banner |
| `SKILL.md` | The method as a Claude skill: extraction format, four quality tests, cross-analysis, safety rules |
| `reelmind_ocr.py` | Optional: cleans on-screen text from video frames (confidence filter and watermark removal) |
| `test_ocr_filter.py` | Tests for the OCR cleaner |
| `privacy_check.sh` | Run before every push: finds e-mails, keys, cookies, tokens and media files |
| `sample-output.md` | A fully invented example of the output format |
| `CHANGELOG.md` | What changed in each version |

## The four quality tests

1. **Falsifiability:** can you check whether it worked? If not, it is motivation, not method.
2. **Tool or encouragement:** is there an instruction you can execute tomorrow?
3. **Reach is not quality:** viral videos get stricter checks, not kinder ones. (Hypothesis from a small personal sample, not a study.)
4. **Mark uncertainty:** contradictions and gaps go into a table with confidence, never smoothed over in prose.

## Cross-analysis: the real value

From about ten videos on, Reelmind looks across them:

- **Consensus:** what independent sources agree on
- **Contradiction:** where they disagree (more valuable than consensus, because it forces a decision)
- **Distribution:** how your collection spreads over life areas versus your stated goals
- **Repetition:** what you save again and again without applying

## Quick start (no code, no scraping)

1. Create a Claude Project (or add the skill) and paste in `SKILL.md`.
2. Send it the **text** of a video: caption, transcript, or screenshots of the on-screen text.
3. Ask: *"Apply Reelmind to this."*

That is the whole core. The method works on text you provide yourself.

Not using Claude? Paste the contents of `SKILL.md` into any AI chat as the first message. It is plain instructions and works the same way.

**Stay up to date:** Click **Watch → Custom → Releases** on this repo to get notified about new versions. Changes are listed in `CHANGELOG.md`.

## Optional: local OCR for on-screen text

Needs `ffmpeg` and `tesseract` installed.

```bash
ffmpeg -v error -i video.mp4 \
  -vf "fps=1,mpdecimate=hi=64*12:lo=64*5:frac=0.33,format=gray,eq=contrast=1.4" \
  -vsync vfr frames/f%04d.png
python3 reelmind_ocr.py frames/
python3 test_ocr_filter.py   # run the tests
```

What the tool does: keeps only words Tesseract is confident about (otherwise the background image turns into word salad), groups words into lines, and removes static overlays such as handles and logos by fuzzy clustering.

## Privacy by design

- **Everything runs locally.** No server, no account, no paid API, nothing is uploaded by this repo.
- **No personal data in the repo.** Examples are invented.
- **Your outputs stay yours.** Your extracted knowledge, downloaded media and cookies must never be committed. Keep them in a folder outside the repo, or add them to `.gitignore`.
- **Run `bash privacy_check.sh` before every push.**

## Legal and platform note

Platforms restrict automated access to their content, and downloaded videos are usually protected by copyright. Reelmind's core method needs none of that: it works on text you supply. If you build your own retrieval on top, you are responsible for complying with the platform's terms and the law. Never use someone else's login or cookies, and do not redistribute downloaded media. Reelmind will not help you get around blocked access.

## Roadmap

- [ ] More worked examples (invent your own, keep them synthetic)
- [ ] Carousel and story support
- [ ] Export of confirmed methods to a plain-text knowledge base
- [ ] Better evaluation: how often do extracted protocols actually get applied?

## Contributing

Issues and pull requests are welcome, especially: a better watermark filter, more languages for the OCR step, and real-world failure cases (with all personal data removed).

## License

MIT, see `LICENSE`.
