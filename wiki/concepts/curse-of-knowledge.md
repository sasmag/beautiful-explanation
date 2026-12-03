---
title: Curse of knowledge
type: concept
tags: [explanation-structure, audience, jargon, pinker, heath, failure-modes]
sources: [raw/explanation-structure/pinker-2014-curse-of-knowledge.md, raw/explanation-structure/curse-of-knowledge-camerer-newton-birch.md, raw/explanation-structure/heath-2007-made-to-stick.md, raw/explanation-structure/rozenblit-keil-2002-illusion-of-explanatory-depth.md, raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md]
updated: 2026-12-03
---
# Curse of knowledge

Once you know something, it is hard to imagine not knowing it.
[Steven Pinker](../entities/steven-pinker.md) defines the curse as "the failure to understand that
other people don't know what we know" and calls it the single best explanation he knows of why good
people write bad prose
([note](../../raw/explanation-structure/pinker-2014-curse-of-knowledge.md)).
[Chip and Dan Heath](../entities/chip-and-dan-heath.md) make it the villain of *Made to Stick*
([note](../../raw/explanation-structure/heath-2007-made-to-stick.md)). Both books were seen only
through summaries and reports.

## The demonstration

Elizabeth Newton's 1990 tapping study, as retold by the Heaths: one person taps the rhythm of a
well-known song on a table, another names the song. Listeners got 3 of 120 (2.5%). Tappers had
predicted about half. The tapper hears the melody in their head while tapping; the listener hears
knocking. These figures come only from secondary retellings. On 2026-12-03 Wikipedia's account
(also secondary) confirmed the design and the overestimate but gave no numbers; Newton's Stanford
dissertation (1990) could not be fetched, so the numbers remain unverified.

## Origin and evidence base

The term comes from economics: Camerer, Loewenstein and Weber (Journal of Political Economy 1989)
showed in experimental markets that better-informed agents could not ignore their extra information
when predicting less-informed agents (description from Wikipedia; the paper itself was not obtained).
The best-known adult perspective-taking demonstration in psychology, Birch and Bloom's 2007 false-belief
task, was re-estimated in seven large-sample experiments by Ryskin and Brown-Schmidt (2014): the effect
was in the same direction but "less than half" the original size
([note](../../raw/explanation-structure/curse-of-knowledge-camerer-newton-birch.md)). So the
concept is secure but the size of any single laboratory effect is not; advice here rests on the concept
and on Pinker's craft account, not on measured effect sizes.

## Two mechanisms (Pinker)

- **Chunking.** Expertise packs many ideas into one named unit. The name then feels like a simple
  word to the expert and is opaque to everyone else. Chunks include terms, abbreviations, symbols,
  and conventional diagrams.
- **Functional fixity** (Pinker's use of this term was not confirmed in a re-check, unverified). Experts refer to things by the role they play in the expert's work ("the
  stimulus", "the upstream service", "the control") rather than by what they concretely are ("a
  picture of a face", "the login server", "the group that got sugar pills").

Because of both, "keep the reader in mind" is not enough: if you have forgotten that others may not
know something, you do not think to check.

## Symptoms in a source text

| Symptom | Mechanism | Repair |
|---|---|---|
| undefined term, abbreviation or symbol | chunking | a few words of gloss at first use ("Arabidopsis, a flowering mustard plant") |
| step missing between two sentences ("it follows that") | chunking of a procedure | write out the intermediate step |
| role-names instead of things | functional fixity | say what it physically is, then the role |
| no example, only the general statement | abstraction feels sufficient to the expert | add an instance one level down ([concrete before abstract](concrete-before-abstract.md)) |
| conventional diagram with no reading instructions | chunked notation | legend, or build it up ([progressive construction](progressive-construction.md)) |
| the point is never stated | the expert sees it as obvious | [answer first](answer-first-structures.md) |

## Remedies, by reliability

1. **A real outside reader.** Show a draft to someone from the intended audience (reported from
   Pinker). Nothing else measures the gap directly.
2. **A named imagined reader.** Pinker: an intelligent person who happens not to know the field.
   Write the assumed knowledge down before writing the explanation
   ([audience-specific explanation](audience-specific-explanation.md)).
3. **Mechanical unpacking.** List every term, symbol and abbreviation; for each, decide: define,
   replace with plain words, or drop.
4. **Distance.** Reread after a pause (attribution to Pinker unverified).

## What it means for an LLM generator (assumption)

An LLM has its own version of the curse: it knows the field's vocabulary and will reproduce the
expert register of the input. Remedy 3 is fully automatable and should be a fixed step: build a
term inventory with "does the stated reader know this?" for each entry. Remedy 1 can be approximated
by a second model call that is given only the output and the reader description and asked what it
could not follow - an approximation whose validity is an open question.

## Limits and counterweights

- Unpacking everything talks down to readers who do know; explicit support can even hurt experts
  ([expertise reversal effect](expertise-reversal-effect.md)). The fix is a stated audience or
  [levels](levels-of-explanation.md), not maximal explanation.
- The curse concerns what the *explainer* fails to see in the reader. Its mirror image, what
  explainers and readers fail to see in themselves, is the
  [illusion of explanatory depth](illusion-of-explanatory-depth.md).

## For action knowledge (added 2026-12-03)

The procedural counterpart is **expert omission**: experts teaching a procedure leave out most decision steps and
rarely describe *how* an action is done, because automated skill is hard to notice and verbalise
([Sullivan et al. 2014](../../raw/decision-and-tacit-knowledge/sullivan-et-al-2014-expert-omissions-in-teaching.md),
abstract). Remedies and evidence: [cognitive task analysis and expert omission](cognitive-task-analysis-and-expert-omission.md).
