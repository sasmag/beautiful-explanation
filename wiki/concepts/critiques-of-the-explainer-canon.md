---
title: Critiques of the explainer canon (and what rule changes they imply)
type: concept
tags: [critique, counter-evidence, evaluation, fluency, minimalism, scrollytelling, llm, homogenisation]
sources: [raw/other-traditions-and-critiques/matuschak-why-books-dont-work.md, raw/other-traditions-and-critiques/matuschak-nielsen-2019-tools-for-thought.md, raw/other-traditions-and-critiques/carpenter-2013-fluency-illusion.md, raw/other-traditions-and-critiques/kosara-2016-scrollytelling-scourge.md, raw/other-traditions-and-critiques/inbar-2007-bateman-2010-few-2011-chartjunk-debate.md, raw/other-traditions-and-critiques/kurzgesagt-can-you-trust-video.md, raw/other-traditions-and-critiques/doshi-hauser-2024-ai-homogenisation.md, raw/other-traditions-and-critiques/bastani-2025-guardrails.md, raw/other-traditions-and-critiques/modality-publication-bias-search-snippets.md, raw/other-traditions-and-critiques/educational-manga-search-snippets.md]
updated: 2026-12-03
---
# Critiques of the explainer canon

The wiki's other pages mostly report what the admired makers and the learning-science literature recommend. This page collects published pushback. Each entry gives the **claim**, the **evidence type**, the **pages it bears on** and the **rule change it implies**. Evidence types: *opinion* (reasoned argument, examples), *self-report* (maker's own account), *preference study*, *controlled experiment*, *meta-research*. Coverage is uneven: the sources were read to the depth stated in each raw note; several items rest on summaries and are marked.

## 1. Books and static explanations leave the work to the reader
- **Claim.** Explanatory books, like lectures, assume knowledge passes from text to reader; readers must supply the strategy choice, monitoring and feedback, which competes with the content (Andy Matuschak).
- **Evidence.** Opinion plus cited metacognition literature; he says he found no formal study of how much readers absorb ([note](../../raw/other-traditions-and-critiques/matuschak-why-books-dont-work.md)). His proposed fix, the mnemonic medium, is itself unproven: in the later essay with [Michael Nielsen](../entities/michael-nielsen.md) the authors ask whether it has "blockers that make this an irredeemably bad or at best mediocre idea?", retract one finding after a data-analysis error, and note users do not write their own cards ([note](../../raw/other-traditions-and-critiques/matuschak-nielsen-2019-tools-for-thought.md)).
- **Bears on.** [Mnemonic medium](mnemonic-medium.md), [retrieval practice](retrieval-practice-and-desirable-difficulties.md), [self-explanation](self-explanation.md), every "beautiful explanation" page that stops at the explanation.
- **Rule change.** A generated explanation intended for learning should end with at least one retrieval or self-explanation prompt (qualifies "explain clearly" to "explain, then make the reader reconstruct"). Not supported by outcome data in these sources, only by argument.

## 2. Fluency makes explanations feel better than they teach
- **Claim.** Learners read smooth delivery as evidence of learning. In two experiments (42 and 70 undergraduates) the same short lecture delivered fluently versus disfluently produced much higher predicted test scores but equal actual scores (Carpenter, Wilford, Kornell, Mullaney 2013).
- **Evidence.** Controlled experiment; I saw a digest, not the paper; replications are reported only in search snippets ([note](../../raw/other-traditions-and-critiques/carpenter-2013-fluency-illusion.md)). Caveat from the digest: short video lecture.
- **Bears on.** [Illusion of explanatory depth](illusion-of-explanatory-depth.md), [Derek Muller](../entities/derek-muller-veritasium.md), [explanation quality rubrics](explanation-quality-rubrics.md), [evaluating generated explanations](evaluating-generated-explanations.md).
- **Rule change.** Do not accept "readers found it clear" as evidence that an explanation works; add a delayed, no-help test item set to the evaluation recipe. A rubric score for polish should not be summed with comprehension.
- **Gap.** I found no study in this pass that tests YouTube explainers against text on learning outcomes; the newer video-learning literature on explainers remains unread.

## 3. Minimalism is not what viewers prefer or remember
- **Claims.** (a) Inbar, Tractinsky and Meyer (2007): 87 students preferred a standard bar graph over Tufte's minimalist version of the same data, with the caveat of unfamiliarity. (b) Bateman et al. (2010): Holmes-style embellished charts were read as accurately and recalled better after 2-3 weeks (20 participants, 14 charts). (c) Few (2011) replies that the stimuli were atypical (one-sentence messages, a gifted illustrator, metaphor-tied decoration), the plain charts were badly designed (outline-only bars, no zero line, a pie chart), 20 students is too few, and memory helps only if the message is the right one ([note](../../raw/other-traditions-and-critiques/inbar-2007-bateman-2010-few-2011-chartjunk-debate.md)).
- **Evidence.** Preference study; small controlled experiment; expert methodological critique. Only the Inbar abstract was read.
- **Bears on.** [Data-ink and chartjunk](data-ink-and-chartjunk.md), [explanatory versus decorative illustration](explanatory-versus-decorative-illustration.md), [Edward Tufte](../entities/edward-tufte.md), [Stephen Few](../entities/stephen-few.md).
- **Rule change.** Qualify "maximise data-ink" to: strip non-data ink for charts used for *lookup and comparison*; allow decoration that carries the message metaphorically when the goal is *recall of a single message* and there is no precise reading task. Never justify mascots or ornament that do not carry the message by citing Bateman.

## 4. Scroll-driven stories: opinion versus opinion
- **Claim.** Kosara (25 May 2016): scrollytelling is "awkward, brittle", mismatched to discrete steps, hides length and position, allows scroll-jacking, and puts text over graphics so readers miss one or the other; use a stepper. Commenters disagree (scrolling is natural; the failures are execution; reportedly "no-one interacts with steppers") ([note](../../raw/other-traditions-and-critiques/kosara-2016-scrollytelling-scourge.md)).
- **Evidence.** Opinion with named examples on both sides; no systematic test in the post or the comments seen.
- **Bears on.** [Scrollytelling](scrollytelling.md), [scroller vs stepper](scroller-vs-stepper.md), [accessible interactive figures](accessible-interactive-figures.md).
- **Rule change.** None forced. Record that the choice is contested; where steps are discrete and navigation matters (deck-like content), default to a stepper with visible position and direct access; use scroll only for continuous change.

## 5. Explainer producers get it wrong, and say so
- **Claim.** In "Can You Trust Kurzgesagt Videos?" the studio says two of its most successful videos were flawed: a refugee-crisis video was biased and made in a single afternoon; an addiction video relied on one source and presented a contested view as settled. New practice: expert review twice by different people, opinions labelled as opinions, sources linked.
- **Evidence.** Self-report, read via a third-party summary page; the upload date is uncertain ([note](../../raw/other-traditions-and-critiques/kurzgesagt-can-you-trust-video.md)). A search result also mentioned a Leiden thesis finding 49% of analysed popular-science YouTube videos gave no primary source; not read, (unverified).
- **Bears on.** [Kurzgesagt](../entities/kurzgesagt.md), [source sheets and method sections](source-sheets-and-method-sections.md), [flagged simplification](flagged-simplification.md).
- **Rule change.** For any generated explanation that makes factual claims: attach source links, mark opinion as opinion, and treat single-source claims as flagged. Speed and a strong stance are risk signals, not signs of quality.

## 6. Generated explanations may homogenise and may deskill
- **Claims.** (a) In a 293-writer experiment, stories written with GPT-4 ideas were rated more novel (+5.4% with one idea, +8.1% with five) and more useful, but were more similar to one another than human-only stories; the authors call this a collective-diversity risk (Doshi and Hauser 2024, Science Advances) ([note](../../raw/other-traditions-and-critiques/doshi-hauser-2024-ai-homogenisation.md)). (b) In a field experiment with nearly 1,000 Turkish high-school pupils, unguarded GPT access raised practice performance by 48% but lowered exam scores by 17% against control; a hint-based tutor raised practice by 127% and left exam scores about equal to control (Bastani et al., PNAS 2025, via a Wharton write-up; paper not read) ([note](../../raw/other-traditions-and-critiques/bastani-2025-guardrails.md)).
- **Evidence.** Controlled experiments; (a) concerns creative writing, not explanation; (b) concerns tutoring in maths. Transfer to visual explanation is an assumption.
- **Bears on.** [Distributional convergence and the AI look](distributional-convergence-and-the-ai-look.md), [generated explanation failure modes](generated-explanation-failure-modes.md), [evaluating generated explanations](evaluating-generated-explanations.md), [LLM mirror of human production](llm-mirror-of-human-production.md).
- **Rule change.** (1) Diversity should be an explicit goal: seed layout and metaphor choices per document rather than rely on the default, and compare outputs across documents, not only within one. (2) Evaluate with a no-help post-test, since help-time performance is the wrong target. (3) Design learner-facing generation so that it withholds the answer where the aim is learning (hints before solutions).

## 7. Effect sizes in multimedia learning may be inflated
- **Claim (weak).** Snippets of meta-analyses on modality and redundancy report high heterogeneity and, in one case, an effect that falls from g = .38 to g = .20 after a publication-bias adjustment; which principle is not identified ([note](../../raw/other-traditions-and-critiques/modality-publication-bias-search-snippets.md)).
- **Evidence.** Meta-research; none opened.
- **Bears on.** [Cognitive theory of multimedia learning](cognitive-theory-of-multimedia-learning.md), [Richard Mayer](../entities/richard-mayer.md), [signaling and contiguity](signaling-and-contiguity.md).
- **Rule change.** Provisional: cite effect sizes from Mayer-style principles as upper bounds; keep the rules, but weight them below domain-specific evidence. Needs a real read before any wiki rule is demoted.

## 8. Story wrappers and comics: no clear gain
Search summaries of three small studies found no comprehension advantage of comics or manga over text ([note](../../raw/other-traditions-and-critiques/educational-manga-search-snippets.md); unverified). Bears on [personification and staged scenes](personification-and-staged-scenes.md) and [comics grammar](comics-grammar-closure-and-transitions.md). Rule change: keep narrative wrappers optional and cheap, and justify each by a function (attention, memory, context), not by assumed learning gain.

## Not found
- A specific published critique of 3Blue1Brown-style explanation as entertainment rather than learning. The nearest items are Muller's work (already in the wiki) and Matuschak and Nielsen's suspicion about high-affect videos, which is stated as a suspicion.
- A response to Kosara by the NYT or Pudding teams beyond comments seen (other pages hold Tse and Goldenberg).
- Newer studies on YouTube explainers and learning outcomes (not located in this pass).
