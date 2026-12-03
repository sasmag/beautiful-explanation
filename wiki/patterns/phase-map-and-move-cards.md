---
title: Phase map and move cards
type: pattern
tags: [action-knowledge, interpersonal, conversation-model, reference, cards, job-aid, all-formats]
sources: [raw/interpersonal-skills/vitaltalk-quick-guides.md, raw/interpersonal-skills/baile-2000-spikes-breaking-bad-news.md, raw/interpersonal-skills/iversen-2020-calgary-cambridge-observation-codebook.md, raw/how-to-exemplars/manske-2019-four-components-of-nvc.md, raw/interpersonal-skills/loewenstein-thompson-gentner-1999-analogical-encoding-negotiation.md, raw/skill-learning-science/taylor-russ-eft-chan-2005-behavior-modeling-training.md, raw/interpersonal-skills/heritage-2007-some-vs-any-unmet-concerns.md, raw/how-to-exemplars/wikihow-writers-guide.md, raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md]
updated: 2026-12-03
---
# Phase map and move cards

Merges "Phase map with sample lines" and "Move bank" (interpersonal strand) and "Move card with key distinction"
(how-to exemplars strand).

## Intent
Give a conversation model, or any judgement-heavy procedure, a compact reference layer. The **phase map** shows the
conversation as ordered phases; each phase has one goal, one sample line in quotation marks marked as an
illustration, and one or two cautions. Each **move card** names one move (a way of responding, asking or stating)
and gives a one-line definition, three to five properties, a **key distinction** from the thing it is commonly
confused with, one or two sample lines and a usage note (when, how strongly, what to avoid).

## When to use / when not
- Use for conversation models (corrective feedback, delivering bad news, a conflict talk, a performance review),
  facilitation formats (a retrospective, an OKR check-in) and coaching question sets.
- A phase map looks like a step list but is not one: its phases are goals reached with judgement, not fixed actions.
  Use [do-see-fix steps](do-see-fix-step.md) for fixed actions.
- Not as the whole lesson. Naming a strategy alone did nothing in one experiment, and mnemonics have no evidence as
  packaging (Evidence); the reference layer needs a model, a contrast and practice
  ([rules, model, rehearse](rules-model-rehearse.md)).
- Not presented as *the* validated protocol: different protocols for the same conversation coexist without
  behavioural evidence of superiority (Evidence). State whose model it is.

## How it works
1. **Phases** in order, three to six, each named by its goal ("Understand what they already know"), not by a
   technique.
2. **Per phase**: one sample line in quotation marks with "for example"; one or two cautions as short imperatives
   ("After the headline, stop and wait."). The cautions carry the judgement, the line carries the form.
3. **Move cards** in one fixed format, so the set reads as a family: name; definition in one line; three to five
   properties; **key distinction** ("observation vs observation mixed with evaluation"), which is the near-miss
   non-example of [examples and non-examples](../concepts/examples-and-non-examples.md); sample lines; usage note.
4. **One vocabulary**: each move and phase carries the same ID as the matching items in the
   [behaviour checklist](behaviour-checklist.md), so the card, the model labels and the scoring use the same words.
5. **Specificity lint**: no card or caution that could appear in a guide to a different task ("stay calm",
   "listen actively"); rewrite it as a line one could say or a cue one could observe.
6. **Warrant line**: source of the model and its evidence status ("practitioner protocol; evaluated by self-rated
   confidence").
7. An acronym may label the phases; it is never the content.

## Exemplars
- VitalTalk's *Serious News* talking map (GUIDE): heading per step, "What you say:" with one or two sample lines,
  then two or three imperative notes (https://www.vitaltalk.org/guides/serious-news/); and its NURSE table, one
  example line and one usage note per move (https://www.vitaltalk.org/guides/responding-to-emotion-respecting/)
  ([note](../../raw/interpersonal-skills/vitaltalk-quick-guides.md)).
- SPIKES (Baile et al. 2000), each step as a goal plus one or two sample sentences (https://doi.org/10.1634/theoncologist.5-4-302;
  [note](../../raw/interpersonal-skills/baile-2000-spikes-breaking-bad-news.md)).
- The 4 Components of Nonviolent Communication handout, one card per component with a "Key Distinction"
  (https://www.nonviolentcommunication.com/pdf_files/4_components_of_NVC.pdf;
  [note](../../raw/how-to-exemplars/manske-2019-four-components-of-nvc.md)).
- The Calgary-Cambridge guide's six domains in consultation order, broken into micro-skills, as coded by Iversen et
  al. 2020 (https://doi.org/10.1186/s12909-020-02050-3; [note](../../raw/interpersonal-skills/iversen-2020-calgary-cambridge-observation-codebook.md)).

## Evidence
- **For the form itself: practice only.** SPIKES' own evaluation is pre-post self-rated confidence; the authors say
  the protocol is not fully derived from empirical data ([note](../../raw/interpersonal-skills/baile-2000-spikes-breaking-bad-news.md)).
- **Contradiction: protocols differ.** SPIKES has an invitation step and a warning shot; GUIDE has neither and uses
  a headline followed by a stop ([VitalTalk note](../../raw/interpersonal-skills/vitaltalk-quick-guides.md)). Neither
  has behavioural evidence of superiority.
- **Labels alone do not transfer.** Giving a negotiation strategy a name ("bet") made no difference to its use
  (30% vs 32%), while comparing two cases did (48% vs 16%)
  ([Loewenstein et al. 1999](../../raw/interpersonal-skills/loewenstein-thompson-gentner-1999-analogical-encoding-negotiation.md)).
- **Rules over scripts** (behaviour modelling, via a practitioner summary citing Decker 1980) vs **exact wording
  matters** (conversation analysis: "some" vs "any", Heritage et al. 2007). Compatible if the cautions carry the
  rules and the sample lines illustrate (assumption)
  ([Taylor et al.](../../raw/skill-learning-science/taylor-russ-eft-chan-2005-behavior-modeling-training.md),
  [Heritage](../../raw/interpersonal-skills/heritage-2007-some-vs-any-unmet-concerns.md)).
- **Key distinction** converges with the non-example research summarised in
  [examples and non-examples](../concepts/examples-and-non-examples.md) (near misses prevent over-generalisation).
- **Specificity is the hard part** in admired how-to practice: wikiHow bans generic steps; Julia Evans needed six
  months of daily sessions to turn high-level debugging advice into specific actions
  ([wikiHow](../../raw/how-to-exemplars/wikihow-writers-guide.md), [Evans 2022](../../raw/how-to-exemplars/evans-2022-pocket-guide-to-debugging.md)).
- Micro-skills can be defined observably and rated reliably (Calgary-Cambridge codebook, inter-rater ICC 0.74), but
  some items ("checks understanding", "attends to timekeeping") stayed below 0.5
  ([Iversen et al.](../../raw/interpersonal-skills/iversen-2020-calgary-cambridge-observation-codebook.md)).

## Generating it from text
Extract the conversation type, the phases with their goals, and per phase the moves the source names. For each move
fill `{id, name, definition, properties[], key_distinction: {vs, difference}, sample_lines[], usage_note, source}`.
Lint: sample lines labelled as illustrations; a line that is not in the source is marked as constructed; no
word-level effect claimed without a source; every caution passes the specificity test; IDs match the checklist.
When the source gives a protocol, say whose; when two protocols conflict, show both or name the one chosen and why.

## Fits
- Interactive HTML: a stepper over phases with the cards for that phase; filterable move cards; a printable card
  view.
- Static: one-page talking map; a card sheet; the map works as the job aid in a [lesson plus job aid](lesson-plus-job-aid.md).
- Slides: a map slide, one slide per phase, the map again as recap; the cards as a handout.

## Related patterns
[Observable behaviour checklist](behaviour-checklist.md) · [Good and weak model pair](good-and-weak-model-pair.md) ·
[Lesson plus job aid](lesson-plus-job-aid.md) · [Swimlane and step list](swimlane-and-step-list.md) ·
[Contrasting cases](contrasting-cases.md) · [One-page explainer](one-page-explainer.md)
