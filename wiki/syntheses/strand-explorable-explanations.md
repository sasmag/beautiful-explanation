---
title: "Strand overview: explorable explanations"
type: synthesis
tags: [strand-overview, explorable-explanations, interactive-html, open-questions]
sources: [raw/explorable-explanations/victor-explorable-explanations.md, raw/explorable-explanations/victor-ladder-of-abstraction.md, raw/explorable-explanations/victor-learnable-programming.md, raw/explorable-explanations/victor-magic-ink.md, raw/explorable-explanations/victor-tangle.md, raw/explorable-explanations/case-explorable-explanations-design-patterns-2014.md, raw/explorable-explanations/case-i-do-and-i-understand.md, raw/explorable-explanations/case-neurotic-neurons-design-patterns.md, raw/explorable-explanations/case-how-i-make-explorable-explanations.md, raw/explorable-explanations/case-4-more-design-patterns.md, raw/explorable-explanations/case-how-to-explain-things-real-good.md, raw/explorable-explanations/case-hart-parable-of-the-polygons.md, raw/explorable-explanations/case-evolution-of-trust.md, raw/explorable-explanations/explorables-hub.md, raw/explorable-explanations/nielsen-thought-as-a-technology.md, raw/explorable-explanations/hohman-communicating-with-interactive-articles.md, raw/explorable-explanations/matuschak-nielsen-transformative-tools-for-thought.md, raw/explorable-explanations/matuschak-why-books-dont-work.md, raw/explorable-explanations/matuschak-orbit-readme.md]
updated: 2026-12-02
---
# Strand overview: explorable explanations

What the explorable-explanations canon - [Bret Victor](../entities/bret-victor.md),
[Nicky Case](../entities/nicky-case.md), [Michael Nielsen](../entities/michael-nielsen.md) and Andy
Matuschak, the [explorabl.es](../entities/explorabl-es.md) community - teaches about making
explanations, and how much of it we were able to verify.

## Coverage and reliability
The first research session had no access to worrydream.com, blog.ncase.me, numinous.productions,
andymatuschak.org or quantum.country and read from public source repositories instead. A fact-check pass
(2026-12-02) with open network access re-read the Victor essays, the mnemonic-medium and books essays,
Nielsen's essay, Hohman et al. (with references) and Case's posts against the live pages, and corrected the
ladder-of-abstraction page.

| Source group | How it was read | Trust |
|---|---|---|
| Nicky Case: six process posts/talk, text of two explorables | full text from Case's repositories | high |
| [Tangle](../entities/tangle.md) docs; Nielsen "Thought as a Technology"; Hohman et al. ([Distill](../entities/distill-pub.md)) | full text from repositories (figures/demos unseen; Hohman citations stripped) | high for text |
| Victor: *Explorable Explanations*, *Ladder of Abstraction*, *Learnable Programming*, *Tangle*, *Ten Brighter Ideas* | primary text re-read in the fact-check pass | high for text |
| Victor: *Magic Ink* | primary text, key sections checked (not the long demonstrations) | medium-high |
| Matuschak & Nielsen: mnemonic medium essay; Matuschak "Why books don't work" | primary text fetched, claims checked, not read cover to cover | medium |
| Victor: *Media for Thinking the Unthinkable*, *Scientific Communication As Sequential Art*; Quantum Country itself | not read | none |

None of the interactives was operated; observations about them come from their text and their
authors' descriptions.

## What the strand teaches
1. **The aim is a reader who thinks, not a reader who clicks.** Victor's "active reading", Case's
   "learning requires thinking", Matuschak's critique of transmission all say that an explanation
   succeeds when the reader questions, predicts and tests. Interaction is one means; a well-placed
   question is another ([Explorable explanation](../concepts/explorable-explanation.md)).
2. **Concrete first, abstraction built in front of the reader.** One handled example, then one new
   element at a time, then views of many cases at once, with the way back down kept open
   ([Ladder of abstraction](../concepts/ladder-of-abstraction.md)).
3. **An explanation has a plot.** Question -> concrete experience -> chain of BUT/THEREFORE ->
   open sandbox -> takeaways ([Explorable narrative structure](../concepts/explorable-narrative-structure.md)).
4. **Let the reader derive the surprising claim** by running rules, or at least commit to a guess
   before seeing it ([Proving it to yourself](../concepts/proving-it-to-yourself.md),
   [Prediction before reveal](../concepts/prediction-before-reveal.md)).
5. **Choose the representation before decorating it.** Show what experts privately picture and the
   principle that organises the subject ([Reify hidden representations](../concepts/reify-hidden-representations.md)).
6. **Show state and flow; hide nothing that matters** ([Learnable Programming principles](../concepts/learnable-programming-principles.md)).
7. **Interaction is a cost and must buy thinking** ([Interaction as a cost](../concepts/interaction-as-a-cost.md)).
8. **Beauty here is mostly restraint and responsiveness**: few words between panels, one instruction
   per widget, immediate and generous feedback ("juice"), consistent mechanics, clarity over
   cleverness. None of the sources treats visual styling as the main lever (assumption drawn from
   what they choose to write about).

## Strongest transferable techniques
Ranked by how well documented they are and how directly an LLM could apply them to a text.

| Technique | Needs from the text | Interactive | Static | Slides |
|---|---|---|---|---|
| Show, then tell (picture/example/analogy before definition) | one concrete instance per concept | yes | yes | yes |
| BUT/THEREFORE chain | the causal or problem-solution order of ideas | yes | yes | yes |
| Hook = what made the author care; needs no prerequisites | a puzzle, story or surprising fact | yes | yes | yes |
| Prediction before reveal | a claim with a definite, non-obvious answer | input + reveal | question, then answer | question slide, reveal slide |
| [Reactive document](../concepts/reactive-document.md) | quantities and the formula linking them; thresholds | native | 2-3 scenarios side by side | scenario per build |
| One new element per panel; isolate then combine | the list of mechanics/variables | yes | figure sequence | slide sequence |
| Reader performs the rule by hand, then automation | a rule simple enough to do manually | yes | worked example | worked example |
| Slider becomes axis (trail, overlay, small multiples) | parameters and an outcome measure | linked views | native | native |
| Three views of time: step, scrub, lay out | an ordered process with visible state | all three | laid out | stepped builds |
| Sandbox last, optional | a model whose controls were all introduced | yes | no | no |
| Labels at point of use; details on demand | terms, sources, caveats | hover/expand | margin notes | speaker notes |
| Plain names in the main line, jargon in notes | technical terms with everyday equivalents | yes | yes | yes |
| Explicit takeaways + stated limits of the model | conclusions and caveats | yes | yes | yes |
| Review prompts after sections ([Mnemonic medium](../concepts/mnemonic-medium.md)) | key points per section | embeddable | check-yourself box | recap slide |

Editorial process rules that travel with them (Case): cut the draft by 10%; test from the outline
stage; have testers interrupt at the first unclear moment and then summarise and apply.

## Disagreements between sources
- **Minimise interaction vs always be interactive.** Victor (*Magic Ink*): interaction is a burden;
  infer context and show information. Case (Neurotic Neurons): keep something interactive at all
  times; too few options feels like "an obtuse animation". Largely reconciled by distinguishing
  navigation from thinking, but the value of always-available, mostly unused interaction is
  contested ([Interaction as a cost](../concepts/interaction-as-a-cost.md)).
- **Understanding now vs remembering later.** Explorables aim at insight in the moment; Matuschak
  and Nielsen argue (as far as we could read) that without deliberate review the insight does not
  last. Case's 2022 talk moves toward the second view by insisting on testing recall and transfer.
- **Free exploration vs guidance.** Victor's vision lets the reader roam and challenge the author;
  Case's practice gates content, scripts the path, and puts the sandbox last because readers
  "could drown". Playtests (Earth: A Primer) favoured gating.
- **Visual by default vs representation-agnostic.** The genre is overwhelmingly graphical; Nielsen
  warns against visualisation "for the sake of visualization" and counts a Lisp notation as a valid
  new representation.
- **Does it work at all?** Practitioners report strong reactions; Hohman et al. state the empirical
  evaluation is limited and relay a newsroom finding that few readers interact. See also the
  production-side account in [Cost of interactivity](../concepts/cost-of-interactivity.md).
- **Tools vs judgement.** Tangle and Idyll make the mechanics easy; Hohman et al. observe that the
  tools carry no knowledge of *where* interaction helps. Case's "no plug-and-chug formulas" agrees.

## Open questions
1. Read what is still unread: Victor's *Media for Thinking the Unthinkable* and *Scientific
   Communication As Sequential Art*, Nielsen's "Reinventing Explanation" (its URLs return 404; a
   search summary dates it January 2014), the full mnemonic-medium essay, Quantum Country itself.
2. Which topics have no model to explore? The canon's exemplars are systems with parameters. What is
   the explorable-grade treatment of a concept, a history, a legal rule, an organisational practice?
   Role play and prediction are the only patterns offered.
3. Can an LLM reliably recover the *model* behind a text (formulas, rules) without inventing one?
   This is the precondition for reactive documents and simulations.
4. How much of the benefit survives in static form? The ladder's upper rungs and the BUT-chain do
   (assumption); the "proved it to myself" effect may not.
5. Is there evidence comparing explorables with well-made static explanations on recall and
   transfer? Hohman et al.'s reference list is now available (e.g. Kim, Reinecke and Hullman, CHI 2017 on
   prediction; McKenna et al. 2017 and Zhi et al. 2019 on scroll vs stepper); read those studies.
6. Can generation include a stand-in for playtesting - e.g. simulated readers who must summarise and
   apply - given that every documented process depends on tests with people?
7. Adaptive, non-linear explorables that respond to the reader's prior knowledge are on Case's 2017
   wish list as untried; an LLM-generated explanation could do this per reader. No source describes
   how.
8. Mine the 180-entry explorabl.es catalogue for recurring structures; so far only two works were
   torn down ([Parable of the Polygons](../entities/parable-of-the-polygons.md),
   [The Evolution of Trust](../entities/evolution-of-trust.md)).
