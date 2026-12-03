---
title: Explorable Explanations
author: Bret Victor
year: 2011
url: https://worrydream.com/ExplorableExplanations/
type: article
accessed: 2026-12-02
fetched: full
---
## Summary
The essay that coined "explorable explanation" (dated March 10, 2011, with a postscript added February
2024). Re-read in full from the primary page in the fact-check pass (the first pass had only search
snippets and secondary notes). Interactive widgets were not run; their text and the author's
description of them were read. Also checked: Ten Brighter Ideas? (https://worrydream.com/TenBrighterIdeas/,
dated March 29, 2010 on the page; partial read) and the Tangle page (`victor-tangle.md`).

## Key points
- Opening: an active reader asks questions, considers alternatives, questions assumptions and even the
  author's trustworthiness; tries to generalise specific examples and devise specific examples for
  generalities. A typical reading tool shows the author's argument and nothing else, so the reader's
  line of thought stays internal and the reader "blindly trust[s], or blindly [doesn't]".
- Aim: change people's relationship with text - from "information to be consumed" to "an environment
  to think in". Three initial ideas:
  1. **Reactive document** - the reader plays with the author's assumptions and analyses and sees the
     consequences. Ten Brighter Ideas was the early prototype ("a spreadsheet without the
     spreadsheet"). Worked example: California Proposition 21 (vehicle licence fee for state parks,
     extra $18 on registration). Victor says the proposition was real but the analysis is made up for
     the example and "probably wildly inaccurate". Adjustable: the charge's share/basis, who gets free
     admission; consequences flow into a total budget, one of four verdict sentences, and attendance.
  2. **Explorable example** - makes the abstract concrete so the reader builds intuition. Example: a
     digital state-variable filter whose Fc and Q are dragged; six linked representations (frequency
     response, pole positions, etc.). Victor notes the frequency response is not plotted from the
     transfer function but from a simulated impulse response and its FFT ("more honest").
  3. **Contextual information** - learn related material just-in-time and cross-check claims. Example:
     hover a word in a wind-power passage, press W, search Wikipedia in place; the reader discovers that
     Texas and Iowa now lead California, so the page is outdated. Rationale: readers trade off
     curiosity against laziness; lowering the effort barrier encourages questions.
- **Spreadsheet contrast (now verified):** "a spreadsheet is not an explanation. It is merely a dataset
  and model; it cannot be read. An explanation requires an author". The reactive document integrates
  the model into authored text.
- **Reading depths (verified):** the hurried reader skims, the casual reader reads as-is, the curious
  reader adjusts the author's scenarios, the engaged reader explores their own.
- **Transparency and debate:** authors must disclose the models behind an argument; both sides of a
  proposition could offer reactive documents. In Ten Brighter Ideas the reader can edit the model's
  source and reach primary sources.
- **Explorable integrated with explanation (the point of the term):** the example works as ordinary
  static text; the reader interacts only to go deeper; no UI "screaming for attention". Most
  interactive widgets "dump the user in a sandbox and say 'figure it out for yourself'. Those are not
  explanations." The author must hold up their end of the conversation: guide the reader and provide
  structure.
- Trust: playing with the filter reveals the author's Fc formula is an approximation and the "separable
  parameters" premise only roughly true (about 0.3 < kf < 0.5).
- What to do: examples, tools (Tangle released as a bootstrapping step; maybe "a fusion of word
  processor and spreadsheet", an Inform-like environment), culture.
- **Postscript, February 2024:** the term "has now been applied so broadly that it seems to mean 'any
  article with interactive pictures'"; Victor recommends Distill, Nicky Case, Amit Patel, Jack
  Schaedler, Observable, Nextjournal, but says almost all such articles are pedagogical, "and that's
  not really what I was going for". His meaning: "a written argument whose assertions are backed by
  explorable computational models, whose facts, assumptions, and calculations are all visible and
  editable"; the author's role is to convince, the reader's to "critically evaluate, rebut" by
  modifying the models. Points to the "Model-driven debate" section of his climate essay and says he
  had by then given up on the screen for this and moved to Dynamicland.
- Ten Brighter Ideas page (read in part): "As you explore this document, imagine a world where we
  expect every claim to be accompanied by an explorable analysis, and every statistic to be linked
  to a primary source." Verified, with the page dated March 29, 2010.

## Short quotes (optional, each < 40 words)
- "I want text to be used as an environment to think in."
- "a spreadsheet is not an explanation."
- "Most interactive widgets dump the user in a sandbox and say 'figure it out for yourself'. Those are
  not explanations."

## Why it matters for this wiki
Defines the target genre for "interactive HTML" output, and the 2024 postscript is a caveat: the
community use of the term (any interactive explainer) is broader than Victor's own (a persuasive
argument with editable models). The three techniques map onto things an LLM can generate from text:
bind the numbers and assumptions (reactive document), instantiate an abstract statement as a
manipulable case (explorable example), attach definitions/sources in place (contextual information).
The "works as static text by default; interaction only to go deeper" rule is the design constraint.
