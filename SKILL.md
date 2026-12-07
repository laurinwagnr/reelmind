---
name: reelmind
description: Turns saved short videos (Reels, TikToks, Shorts) into applicable methods instead of summaries. Use when the user shares video text (caption, transcript, screenshots) or asks what their saved content says, contradicts, or reveals about their attention.
---

# Reelmind

Reelmind turns saved short-form videos into **methods you can apply**, not summaries.
A summary says what someone talked about. A method says what you will do differently tomorrow.
Only the second is worth keeping.

## When to use

- The user pastes captions, transcripts, screenshots or on-screen text from a reel, TikTok or short.
- The user asks to evaluate several saved videos at once.
- The user asks what their collection says about their goals or habits.

## Input: bring your own text

The method works on **text the user provides**. It never needs a login, cookies or scraping.
Accepted input, in order of usefulness:

1. Transcript (own transcription, or auto captions)
2. Caption text
3. Screenshots of on-screen text

If the user provides only a link and no text, say so and ask for text or screenshots.
Never ask for passwords or cookies and never suggest workarounds for blocked access.

## The three sources

No single source carries a video. In a small personal sample, the caption alone was
usable for roughly one video in three; audio failed on music-only clips and garbled
technical terms; OCR returned fragments without sentence structure. Combined, they
fill each other's gaps: on-screen text corrects terms the transcript misheard, and the
transcript supplies the structure that OCR loses.

If all three together are thin, say so. Do not invent content.

## Extraction: mechanism, not summary

For each video, produce:

- **Principle** – the core mechanism in one sentence. Why does it work?
- **Protocol** – numbered steps, concrete enough to execute
- **Trigger** – the situation in which to apply it (a situation, not a clock time)
- **Area** – e.g. BODY · MONEY · BUSINESS · LEARNING · DAILY LIFE · RELATIONSHIPS · TRAVEL · BUILD
- **Effort** – minutes until the first application
- **Source** – caption, transcript or OCR; plus creator and engagement if known

If a video yields no protocol, say that openly. Do not make one up.

## Four quality tests

**1. Falsifiability.** Can you check whether it worked? "Tick off five levers" can be
checked. "Become the person you want to be" cannot: if it fails, the mindset simply
wasn't deep enough. Label unfalsifiable advice as *motivation*, not as *method*.

**2. Tool or encouragement?** Does it contain an instruction someone can carry out
tomorrow? Much motivational content consists of encouragement. It may appear in the
output, clearly labelled.

**3. Reach is not a quality signal.** In a small personal sample, the most precise
how-tos had the fewest likes and the biggest videos contained no executable
instruction. This is a hypothesis, not a study. The plausible reason: a how-to demands
work, a motivational line only demands agreement, and agreement scales. For viral
videos, check more strictly, not more kindly.

**4. Mark uncertainty instead of smoothing it.** If sources contradict each other or a
detail is incomplete, show it in a table with a confidence level rather than resolving
it in prose. Prose hides how thin the source was. Name missing doses, missing sources
and missing context explicitly.

## Cross-analysis (from about ten videos)

This is the real lever. Extracting from one video is easy; patterns across many are not.

- **Consensus** – what do several independent sources agree on?
- **Contradiction** – where do they disagree? More valuable than consensus, because it
  forces a decision. For each contradiction, check which variant is falsifiable and
  recommend that one as the working model.
- **Distribution** – how do the videos spread across life areas? Compare with the
  user's stated goals. A gap between what they collect and what they want is a finding.
- **Repetition** – what do they save again and again without applying? This is the most
  uncomfortable and most useful analysis. State it kindly, with data, and always as an
  observation about the collection, never as a diagnosis of the person.

## Health and safety

- Never turn supplement, medication or health claims from videos into recommendations.
  Mark them as what they are: keywords without dose or source.
- For protocols with a physical-risk component (breath holds, fasting, cold exposure,
  intense exertion) add the missing safety warning yourself if the video has none.
  Example: never hold your breath in or near water.

## Updating a personal knowledge base

Only items that meet **both** conditions are stored:

1. Concrete enough to act on
2. Confirmed by the user. Nothing enters unreviewed.

## Output format

Two files:

- `knowledge.md` – the individual extractions, sorted by area, each with principle,
  protocol, trigger, source and engagement.
- `cross-analysis.md` – consensus, contradictions, distribution, repetition. Only
  meaningful with several videos.

In the reply itself: methods first, encouragement last and clearly labelled. Direct,
without filler, sorted by applicability rather than by order of input.

## Known limits

Videos without speech, caption or on-screen text cannot be evaluated; they rarely
contain knowledge anyway. OCR is weaker when text sits over moving video. Carousels and
stories are not covered. Platforms can change access at any time. If retrieval breaks,
say so instead of searching for workarounds.
