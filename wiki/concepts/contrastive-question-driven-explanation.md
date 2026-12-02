---
title: Question-driven and contrastive explanation
type: concept
tags: [explanation-structure, questions, contrastive, foil, miller, headings]
sources: [raw/explanation-structure/miller-2019-explanation-social-sciences.md, raw/explanation-structure/minto-pyramid-principle.md, raw/explanation-structure/loewenstein-1994-information-gap.md, raw/explanation-structure/diataxis-explanation.md]
updated: 2026-12-02
---
# Question-driven and contrastive explanation

An explanation is an answer. Its quality depends on which question it answers, and most failed
explanations answer a question the reader did not have. Tim Miller's survey of what philosophy and
psychology know about human explanation gives four properties
([note](../../raw/explanation-structure/miller-2019-explanation-social-sciences.md); abstract and
excerpts only):

1. **Contrastive.** People do not ask "why P?" but "why P *rather than Q*?". Q is the **foil**,
   usually unspoken.
2. **Selected.** People want one or two causes out of the many that exist - those that make the
   difference between P and Q.
3. **Causal rather than statistical.** "Because of mechanism M" satisfies more than "because it
   happens in 90% of cases".
4. **Social.** Explaining is a conversation, pitched at what the other person already believes.

## The foil decides the content

"Why is the sky blue?" has different good answers:

| Foil | The explanation must be about |
|---|---|
| ...rather than black, like on the Moon? | the atmosphere scattering light at all |
| ...rather than white, like the Sun's light? | scattering depending on wavelength |
| ...rather than violet, which scatters even more? | the Sun's spectrum and the eye's sensitivity |
| ...rather than red, like at sunset? | path length through the air |

(Own illustration.) A text that answers all four at once is the complete causal history that
nobody asked for; it reads as AAA ([And, But, Therefore](and-but-therefore.md)).

The foil is most often the reader's **expectation**. That is why
[misconceptions first](misconceptions-first.md) and "you would expect X, but..." openings work: they
make the foil explicit and then explain the difference.

## Practices

- **Write the question before the explanation**, in contrastive form. If the input text has no
  evident question, derive it: what would the intended reader have expected instead?
- **Draw the foil.** The contrastive form is a two-panel figure: what you would expect / what
  happens, or without the mechanism / with it. See [contrasting cases](contrasting-cases.md).
- **Select.** For each cause in the source, ask whether it distinguishes P from the foil. Causes
  common to both go to a second level ([progressive disclosure](progressive-disclosure.md)).
- **Question headings.** In a Minto tree every node provokes a question answered by the level below
  ([answer-first structures](answer-first-structures.md);
  [note](../../raw/explanation-structure/minto-pyramid-principle.md)). Writing that question as the
  section heading or slide title makes the chain visible and gives each section an information gap
  ([note](../../raw/explanation-structure/loewenstein-1994-information-gap.md)). Convention differs:
  consulting practice prefers statement headings; teaching material often prefers questions. A
  workable split (assumption): question as the heading, answer as the first sentence beneath it.
- **Anticipate the next question.** Since explanation is social and a page cannot converse, order
  sections by the question the previous answer raises. Where readers' follow-ups diverge, branch
  with [details on demand](details-on-demand.md).

## Question words as a classifier

The question the reader is asking is the most direct signal for
[explanation type](explanation-types-and-strategy-selection.md):

| Question | Type |
|---|---|
| What is X? What counts as X? | conceptual |
| How does X work? Why does X happen? | causal / mechanistic |
| What is X for? Why is it built this way? | functional |
| How do I do X? | procedural |
| What is X made of? How do the parts relate? | structural |
| How do X and Y differ? Which should I use? | comparative |
| How did X come about? | historical / genetic |
| Why should I believe X? | justificatory |

Diataxis makes a related cut at the level of whole documents - learn, do, look up, understand
([Diataxis](../entities/diataxis.md);
[note](../../raw/explanation-structure/diataxis-explanation.md)). For choosing a picture type from
the question, see [format selection by question](format-selection-by-question.md).

## Generating it from text

Step 1 of any pipeline: output `question`, `foil`, `reader`, `type`. Reject the run if the question
cannot be put contrastively. Then filter the source's content by relevance to the P-versus-Q
difference before any layout decision.
