---
title: "Strand overview: foundations of information and visualisation design"
type: synthesis
tags: [information-design, strand-overview, encoding, chart-selection, minimalism, decision-rules]
sources: [raw/information-design/wilke-2019-fundamentals-of-data-visualization.md, raw/information-design/uw-visualization-curriculum-marks-encoding.md, raw/information-design/draco-soft-constraints.md, raw/information-design/holtz-from-data-to-viz.md, raw/information-design/tufte-css.md, raw/information-design/tufte-principles-secondary.md, raw/information-design/li-friends-dont-let-friends.md, raw/information-design/cleveland-mcgill-1984-and-heer-bostock-2010.md, raw/information-design/munzner-nested-model-and-vad.md, raw/information-design/shneiderman-1996-the-eyes-have-it.md, raw/information-design/bertin-1967-and-mackinlay-1986-secondary.md, raw/information-design/bateman-2010-useful-junk-and-few-2011.md, raw/information-design/few-graph-selection-matrix.md, raw/information-design/cairo-how-charts-lie-secondary.md, raw/information-design/preattentive-and-gestalt-secondary.md, raw/information-design/meirelles-2013-design-for-information.md]
updated: 2026-12-02
---
# Strand overview: foundations of information and visualisation design

This strand covers the canon behind "how to draw information well": Tufte, Bertin, Cleveland and McGill,
Munzner, Shneiderman, Few, Cairo, Ware and the Gestalt principles, Meirelles, and the chart-chooser
frameworks. The brief was to extract decision rules: given this kind of content, which visual form.

## Source quality, stated first

The research sandbox could reach GitHub only. The canon of this field lives in printed books and on
university and personal sites, none of which could be opened. So the strand has two tiers:

- **Read from primary files** (in full or substantial part): Wilke's "Fundamentals of Data Visualization"
  (book source), the UW visualization curriculum notebooks, Draco's constraint and weight files, the From
  Data to Viz repository (decision-tree labels and caveat texts), the [Tufte CSS](../entities/tufte-css.md) page, Li's "Friends Don't
  Let Friends Make Bad Graphs", and a third-party distillation of Tufte's principles.
- **Known only from search summaries**: Tufte's books, Bertin, Cleveland and McGill 1984, Heer and Bostock
  2010, Mackinlay 1986, Munzner 2009 and 2014, Shneiderman 1996, Few's matrix and articles, Cairo's books,
  Healey's and Ware's perception material, Bateman et al. 2010, Meirelles 2013.

Consequence: the *structure* of each canonical idea is recorded with reasonable confidence because several
independent summaries agree, but exact wordings, numbers and tables from the second tier are marked
(unverified) on the pages. Hosts that would lift most of these marks: edwardtufte.com, cs.ubc.ca,
perceptualedge.com, csc2.ncsu.edu, homes.cs.washington.edu, clauswilke.com, data-to-viz.com.
No exemplar graphic was viewed; figures in the sources that were read were not rendered.

## What this strand teaches

**1. Form is the last decision, not the first.** Munzner's
[nested model](../concepts/nested-model-of-visualization-design.md) orders the decisions: reader and
purpose, then the abstract structure of the content and the reader's task, then the visual idiom, then the
rendering. An error at a higher level cannot be repaired at a lower one. Wilke's "figure for the generals",
Cairo's five ways charts lie (four of them about content), and Draco's taking the task as an input all say
the same thing. For generation from text this argues for an explicit, inspectable intermediate step
between reading the text and drawing anything.

**2. A visual form is a set of channel assignments, and channels differ in what they can say.** Position
can show anything; length and area show magnitude; lightness shows order; hue and shape only show
difference. Put the comparison that matters on an aligned position scale, and let no visible variation be
meaningless ([visual encoding channels](../concepts/visual-encoding-channels.md),
[graphical perception ranking](../concepts/graphical-perception-ranking.md)). This is the most
mechanisable knowledge in the whole wiki so far.

**3. Choosing a form needs four questions in sequence**: what structure does the content have (hierarchy,
network, time, space, text, quantities); what relationship is asserted; what shape do the data have; which
candidate survives the constraints. No single chooser asks all four
([visual form decision rules](../concepts/visual-form-decision-rules.md)).

**4. Clarity comes from hierarchy, not from emptiness.** The durable part of Tufte is less "remove ink"
than "rank the ink": focus data, labels, context, scaffolding, each visibly at its own level, with strong
contrast spent on one thing ([layering and separation](../concepts/layering-and-separation.md),
[preattentive pop-out and Gestalt grouping](../concepts/preattentive-pop-out-and-gestalt-grouping.md)).

**5. Comparison is the engine.** "Compared to what?" Almost every strong technique here is a way to put
two things the reader must compare into one eye-span on one scale: sorted bars, small multiples with
shared axes, grey context behind a highlighted series, labels on the marks, notes beside the text.

**6. Honesty has mechanical tests.** Extent proportional to value from a true zero; area not radius; no
perspective; identical scales across panels
([graphical integrity and proportional ink](../concepts/graphical-integrity-and-proportional-ink.md)).

**7. The page is part of the explanation.** Tufte's page design (main column, margin for secondary
material, figures at the point of use, shallow hierarchy, prose instead of bullets) is a complete layout
model for static and HTML explanations ([text-figure integration](../concepts/text-figure-integration.md)).

**8. This knowledge has already been made machine-usable once.** From Bertin's table through Mackinlay's
APT to Draco's weighted constraints, the field has a tradition of writing design rules for software
([design knowledge as constraints](../concepts/design-knowledge-as-constraints.md)). That tradition stops
at statistical charts.

## Strongest transferable techniques

Ordered by how directly an LLM pipeline can apply them (ordering is ours; assumption).

1. **Type the content, then look up the channel.** Nominal, ordinal, quantitative, temporal; position
   first; one non-positional channel at most.
2. **Relationship-to-form table** with switch conditions (Few's matrix plus Wilke's directory plus From
   Data to Viz's branches).
3. **One accent colour on grey.** Extract the focus and the comparison set from the sentence; colour the
   focus only.
4. **Direct labels, no legend**; sorted categories; time left to right.
5. **Small multiples with shared scales and a meaningful order**, optionally with all series repeated in
   grey in each panel.
6. **Zero baseline for anything with extent; free axis for dots and lines.**
7. **Subtract, then add back with a reason**: begin minimal, restore a baseline, light grid or frame only
   for a reading task; add depiction of the subject when recall matters.
8. **Overview first, then authored zooms, details in the margin or on demand**
   ([visual information-seeking mantra](../concepts/visual-information-seeking-mantra.md)).
9. **Simplified version before the full figure** (Wilke), which doubles as a build sequence for slides.
10. **A lint pass** over the chart specification using the rule list on the constraints page.

## Disagreements between sources

| Question | Position A | Position B | Status on this wiki |
|---|---|---|---|
| How minimal? | Tufte: maximise data-ink, erase the rest | Wilke: only "within reason", over-minimal figures float and confuse; Bateman et al.: embellished charts remembered better | Recorded on [data-ink and chartjunk](../concepts/data-ink-and-chartjunk.md); working rule: minimal first, add back with a reason |
| Redundancy | Tufte: erase redundant data-ink | Wilke, UW: encode redundantly (colour + shape + label) for robustness; Few: redundant embellishment can help | Unresolved; proposed reading: redundancy across channels yes, repetition within a channel no (assumption) |
| Pie charts | Li, From Data to Viz, (Few): avoid | Wilke, FT: fine for simple fractions of one whole | Depends on the reader's task; rule on [graphical perception ranking](../concepts/graphical-perception-ranking.md) |
| Is the perception ranking a law? | Cleveland-McGill, Heer-Bostock: ranking replicated | "Risks of Ranking" and others: averages hide individuals; other tasks rank differently | Use as tie-breaker for magnitude comparison only |
| Truncated axes | "never cut" as a general slogan | position/length distinction: bars never, dots and lines may | Resolved by the distinction; From Data to Viz still calls it controversial |
| Start from message or from data? | FT, Few: relationship first | From Data to Viz: data format first | For text-driven generation: relationship first, data shape as filter (assumption) |
| Overview first? | Shneiderman's mantra | exploration-era advice; narrative strands on this wiki favour an authored path; search-first alternatives exist (unverified) | Keep the overview, author the zoom |
| Strength of grouping cues | Ware (as reported): connection beats proximity, colour, shape | one study: little added effect of connection | Unresolved; avoid conflicting cues |
| Bertin's property table | several secondary tables | they disagree in cells for texture, orientation, size | Unresolved until the original is read |

A cross-strand tension worth keeping visible: this strand's default is **static, dense, comparative**
graphics for a reader who studies them; the explorable and interactive-article strands default to
**sequenced, manipulable** ones. Tufte's "to clarify, add detail" and the learning-science strand's
warnings about cognitive load and seductive details pull in different directions for novices. The
[expertise reversal effect](../concepts/expertise-reversal-effect.md) is the likely reconciliation: density
suits readers who already hold the schema (assumption).

## What this strand does not cover

- **Explanatory diagrams of mechanisms and concepts.** Everything formal here concerns quantitative
  charts. Bertin and Meirelles have material on networks and trees that was not reachable.
- **Typography and colour design in depth.** Only the fragments that surfaced through Tufte CSS, Wilke
  and the caveat lists. Wilke's colour chapters exist in the reachable repository and were not read.
- **Accessibility** beyond redundant coding.
- **Evidence.** Much of the canon is expert judgment. Experimental support in the sources read is limited
  to the graphical-perception line and one small chartjunk study.

## Open questions

1. Can the Draco approach (hard and soft constraints over a declarative specification) be extended to
   diagrams, page layout and sequencing? What would the specification vocabulary be?
2. Is there a usable "relationship vocabulary" for non-quantitative content, analogous to Few's seven:
   contains, causes, precedes, transforms into, depends on, is a kind of?
3. Does layering by grey-plus-accent hold up for novice readers, or do they need the context removed
   entirely at first (progressive construction) and added later?
4. When is topic-relevant illustration worth its cost? The chartjunk studies are small; the
   seductive-details literature points the other way for decorative material.
5. What are Tufte's actual sparkline rules, Bertin's actual table, Munzner's actual channel ranking and
   rules of thumb, Cleveland and McGill's actual error figures? All need a session with wider network
   access or the books.
6. How should the perception ranking be weighed against memorability and against familiarity of form for
   a general audience?

## Pages from this strand

Concepts: [visual encoding channels](../concepts/visual-encoding-channels.md),
[graphical perception ranking](../concepts/graphical-perception-ranking.md),
[visual form decision rules](../concepts/visual-form-decision-rules.md),
[data-ink and chartjunk](../concepts/data-ink-and-chartjunk.md),
[graphical integrity and proportional ink](../concepts/graphical-integrity-and-proportional-ink.md),
[small multiples](../concepts/small-multiples.md),
[layering and separation](../concepts/layering-and-separation.md),
[preattentive pop-out and Gestalt grouping](../concepts/preattentive-pop-out-and-gestalt-grouping.md),
[nested model of visualization design](../concepts/nested-model-of-visualization-design.md),
[visual information-seeking mantra](../concepts/visual-information-seeking-mantra.md),
[text-figure integration](../concepts/text-figure-integration.md),
[design knowledge as constraints](../concepts/design-knowledge-as-constraints.md).

Entities: [Edward Tufte](../entities/edward-tufte.md), [Jacques Bertin](../entities/jacques-bertin.md),
[Tamara Munzner](../entities/tamara-munzner.md), [Ben Shneiderman](../entities/ben-shneiderman.md),
[Stephen Few](../entities/stephen-few.md), [Alberto Cairo](../entities/alberto-cairo.md),
[Isabel Meirelles](../entities/isabel-meirelles.md), [Claus Wilke](../entities/claus-wilke.md),
[Draco](../entities/draco.md), [From Data to Viz](../entities/from-data-to-viz.md).

Extended: [details on demand](../concepts/details-on-demand.md) and
[chart choice by relationship](../concepts/chart-choice-by-relationship.md) (cross-links added).
