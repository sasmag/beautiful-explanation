---
title: "Accessible Visualization via Natural Language Descriptions: A Four-Level Model of Semantic Content"
author: Alan Lundgard, Arvind Satyanarayan (MIT CSAIL / MIT Visualization Group)
year: 2022 (IEEE TVCG 28(1), presented at IEEE VIS 2021; DOI 10.1109/TVCG.2021.3114770)
url: https://vis.mit.edu/pubs/vis-text-model.pdf
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Author's PDF read: abstract, introduction, the level definitions in section 4, participants (5.2), quantitative and
qualitative results (5.3-5.4) and discussion (6). The corpus-construction method (section 3) and the related-work
section were skimmed only. The paper proposes a four-level model of what sentences describing a chart actually
say, built by grounded-theory coding of 2,147 sentences written by over 120 online participants, then uses it to
compare what 30 blind and 90 sighted readers find useful (3,600 ranked descriptions).

## Key points
- **Level 1 - elemental and encoded properties**: chart type, title, axes, marks, encodings, colour mapping
  ("reads off" the construction). Trivially generated from a chart spec.
- **Level 2 - statistical concepts and relations**: extrema, means, correlations, point-wise comparisons
  ("reports" computable facts). Easy to generate from the data behind the chart.
- **Level 3 - perceptual and cognitive phenomena**: complex trends, patterns, exceptions, "what a reader sees"
  in natural-sounding language. Per the authors at or beyond the limit of automatic methods in 2021.
- **Level 4 - contextual and domain-specific insights**: social, political, causal context; explanations,
  speculation; depends on the reader's or author's knowledge.
- Corpus distribution: Level 1 9.1% (low because Level 1 sentences were pre-generated and given as a prompt), Level 2 35.1%, Level 3 42.9%, Level 4 12.9%.
- **Results.** Both groups prefer mid-level content but diverge at the ends. Sighted readers ranked Levels 3 and
  4 most useful, 1 and 2 least. Blind readers ranked **Levels 2 and 3 most useful, Levels 1 and 4 least**.
  Rankings did not differ by chart type, topic or difficulty.
- 63% (n=19) of blind readers said descriptions should not contain the author's interpretation, context or
  editorialising (Level 4); only 4% (n=4) of sighted readers said so, and 41% (n=37) of sighted readers wanted a
  description that "told a story".
- Level 1 rankings were bimodal: alone it is "almost useless" (BR9) but useful combined with Level 2/3. 40% (n=12)
  of blind readers said the best descriptions combine several levels; about 12% of all readers wanted maximal brevity.
- Some blind readers preferred Level 3 phrased in lay terms over bare statistics ("I want to know how a layperson
  sees it, not a statistician").
- Ethical point: automatic captioners can output "accurate but minimally informative" or wrong content to a
  trusting audience; a blind participant called platform auto-descriptions "more of a timewaster than useful".
- Design implication proposed by the authors: auto-generate Levels 1-2 (e.g. via ARIA from the chart spec), let
  humans author Level 3, and let readers customise which levels they receive.

## Short quotes (optional, each < 40 words)
- BR20: "I want the information to be simply laid out, not peppered with subjective commentary... I just prefer it to be straight facts, not presumptions or guesstimates."
- BR14: "I want to have the time and space to interpret the numbers for myself before I read the analysis."

## Why it matters for this wiki
Gives a generator a vocabulary and an order for figure descriptions: L1 frame, then L2 facts, then L3 pattern, with
L4 (the explanation's claim) kept separate and labelled. It also sets up a real conflict with explanation design,
where the headline claim (Level 4) is the point: the answer is to separate the description of the figure from the
author's argument rather than drop either. Used in [describing explanatory figures](../../wiki/concepts/describing-explanatory-figures.md).
