---
title: "Tell don't just show: Explanatory narrative may improve recall more than exploratory interactivity in communicative visualization"
author: Abhraneel Sarma, Matthew Kay (University of Michigan)
year: 2018 (manuscript; year taken from the file name MTOP2018.pdf, venue not stated in the PDF) (unverified)
url: https://abhsarma.github.io/pubs/MTOP2018.pdf
type: paper
accessed: 2026-12-02
fetched: partial
---
Verification 2026-12-03: the PDF was re-read against the claims below. Confirmed verbatim in the abstract and
introduction: "~10 percentage points, 95% CI: [6.1, 14.3]"; exploratory interactivity "mean: 2.3 percentage
points, 95%CI: [-1.4, 6.0]"; Turkers; a ten-item True/False questionnaire; four professionally produced base
visualisations giving 16 designs; pre-registered primary analysis; the abstract calls the narrative effect "a
weak positive effect". Also confirmed: martini-glass design of the Nar+Int versions, Aisch [2] and Tse [47]
cited for readers not using interactive elements, and Aisch's trust argument cited as untested (footnote and
discussion). Correction: the results do not say narrative readers spent less time exploring; narrative "may
have a small positive effect on time spent" and likely did not increase non-trivial interactions (wide
intervals). The publication venue is still unknown: the PDF carries placeholder IEEE TVCG data
(unverified).

Access note: PDF read from the author's GitHub Pages repository
(raw.githubusercontent.com/abhsarma/abhsarma.github.io/master/pubs/MTOP2018.pdf). Read in full: abstract,
introduction, background (section 2), discussion (section 6), conclusion. Skimmed: study design (section 3).
Not read closely: method details, model specification, results figures (sections 4-5). The PDF is a
manuscript in IEEE TVCG template with placeholder publication data; whether and where it was published was
not checked.

## Summary
A pre-registered crowdsourced experiment that separates two things usually bundled in "interactive data
stories": explanatory narrative (textual messaging plus an author-prescribed sequence of steps) and
exploratory interactivity (controls that let the reader explore the data). Four professionally produced
communicative visualisations were each rebuilt in four versions (2 x 2: narrative yes/no, exploration
yes/no). Mechanical Turk participants then answered a ten-item true/false recall questionnaire. Narrative
raised recall modestly; exploratory interactivity made little or no practical difference.

## Key points
- Result for explanatory narrative: recall up by about 10 percentage points (95% CI 6.1 to 14.3).
- Result for exploratory interactivity: mean 2.3 percentage points (95% CI -1.4 to 6.0), i.e. likely little
  or no practical effect.
- The effect of narrative was fairly consistent in size and direction across the four base visualisations.
- Exploratory analysis: time spent correlated weakly and positively with recall; the number of interactions
  performed likely did not correlate with recall. The authors warn against using engagement metrics
  (time, clicks) as a proxy for learning.
- Definitions used: "story" = the set of facts; "narrative" = an author-defined sequence making those facts
  clear and compelling (after Bach et al.). Exploratory interactivity = non-trivial interaction that lets
  the reader seek information by changing the visual mapping; hover that only gives more precise values of
  what is already shown counts as trivial (after Ziemkiewicz and Kosara).
- The narrative + interactivity versions used a martini-glass structure: scrolling or steppers advance the
  narrative, followed by an exploratory section.
- Explicitly outside the tested category: interactivity for active learning, such as asking for a
  prediction and giving feedback (Kim et al.; NYT "You Draw It"), which earlier studies found improves
  recall and comprehension. The authors suggest communicative visualisation should emphasise this kind of
  interactivity over free exploration.
- Cost argument: exploratory interactivity that works across devices needs more design and engineering time
  and specialist staff; given the small benefit, the cost may not be justified when the goal is to convey a
  particular message. The authors offer this as a possible explanation for outlets such as the NYT and FT
  moving back towards static graphics, citing Aisch and Tse for the claim that a large share of readers do
  not use interactive elements.
- Benefits not measured: exploration may increase transparency and trust (attributed to Gregor Aisch); the
  paper notes this has not been tested empirically.
- Limitations stated: only factual recall (one cell of Bloom's revised taxonomy) was measured, not
  application or analysis; questions cover the author's intended message, not what readers discovered on
  their own; participants were Turkers.

## Short quotes
- "explanatory narratives may better facilitate recall than exploratory interactivity in communicative
  visualizations"
- "engagement is at best an imperfect proxy for learning"

## Why it matters for this wiki
It is the closest thing in this strand to controlled evidence for the newsroom rule "write the story, do
not hand over a dashboard". For generation it supports a default: an authored sequence with messaging
around a static or lightly animated graphic, with free exploration as an optional final section only.
It also draws the line that matters for the other strands: exploration did little, but prediction-and-
feedback interaction is a different category with its own positive evidence.
