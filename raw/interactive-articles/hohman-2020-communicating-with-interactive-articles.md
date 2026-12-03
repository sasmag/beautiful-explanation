---
title: Communicating with Interactive Articles
author: Fred Hohman, Matthew Conlen, Jeffrey Heer, Duen Horng (Polo) Chau
year: 2020
url: https://distill.pub/2020/communicating-with-interactive-articles/
type: paper
accessed: 2026-12-02
fetched: full
---
Access note (corrected 2026-12-03 by fact-check): the article was re-read on distill.pub itself; the quotes, DOI
10.23915/distill.00028, the corpus size, McKenna/Zhi/Kim findings and the NYT remark were checked and match. The
original note said distill.pub was unreachable and the text was read from
the article's public source repository
(https://raw.githubusercontent.com/distillpub/post--communicating-with-interactive-articles/master/public/index.html),
with markup stripped. Interactive figures, the summary table ("2") and the reference list were not rendered,
so citations appear below by author name only where the body text names them. DOI 10.23915/distill.00028
is taken from a search result, not from the page itself.

## Summary
A survey-style Distill article that connects the practice of interactive articles (Distill, NYT, The
Pudding, explorable explanations) to research in education, HCI, information visualization and
journalism. It draws on "a corpus of over sixty interactive articles", organises the benefits into five
affordances, then spends the second half on why such articles are rare (authoring cost, tooling, incentives,
archival, accessibility), the authors' experience running The Parametric Press, and open research
questions, above all the thin empirical evidence that readers use and benefit from interactivity.

## Key points
- Framing: lineage from Kay's Dynabook and Engelbart's augmentation through hypertext to explorable
  explanations; mainstream platforms (WordPress, Medium) favour ease of use over dynamic features.
- The medium has many names: explorable explanations, explorable multiverse analyses, explainables,
  exploranations, interactive fiction/non-fiction, active essays, newsgames, interactive textbooks.
- Interaction techniques named up front: details-on-demand, belief elicitation, play, models and simulations.
- **Affordance 1 – Connecting people and data.** Aesthetically pleasing content improves attitude and time
  spent; both predict learning. Animation is contested in general but shown effective for state transitions,
  uncertainty, causality and narrative (Muybridge horse; Hawkins "Climate Spirals"). Unit visualisations
  (one mark per person, NYT "Punishing Reach of Racism for Black Boys") remind readers the data are people;
  person-shaped glyphs do not add empathy, photographs help interest and memory. Scrollytelling vs
  stepper: McKenna et al. found readers prefer either to static, with no engagement difference between
  them; Zhi et al. found comprehension better with slideshow than vertical scroll; both desktop only.
  Games ("Uber Game", "Cutthroat Capitalism", "Parable of the Polygons").
- **Affordance 2 – Making systems playful.** In-browser sandboxes and simulations remove setup cost; reader
  changes parameters and watches the system respond (Boids; "How You Will Die"; "On Particle Physics";
  t-SNE/UMAP explainers; in-browser ML models). Multiple representations of one idea (algebraic and
  geometric definition of a circle). Mayer's Multimedia Principle and Redundancy Principle, with
  3Blue1Brown and Primer as exemplars; "Visualizing Quaternions" as narrated video the viewer can grab.
- **Affordance 3 – Prompting self-reflection.** Self-explanation improves learning; prompts can ask for a
  prediction before revealing data (NYT "You Draw It"; Kim et al. showed improved recall; showing others'
  guesses did not clearly help recall). Testing effect: low-stakes quizzes with feedback; spaced
  repetition embedded in prose (Quantum Country).
- **Affordance 4 – Personalizing reading.** Use reader location or input ("How Much Hotter Is Your
  Hometown", "Find Out If Your Job Will Be Automated"); personalised spatial analogies; non-linear
  stories; segmenting (Mayer) with play/pause/scrub so readers set the pace ("A Visual Introduction to
  Machine Learning").
- **Affordance 5 – Reducing cognitive load.** Details-on-demand in five places: data visualisation
  (Shneiderman's mantra; tooltips), illustration (tap a region of a diagram), mathematical notation
  (hover an equation term to highlight its meaning; "Colorized Math Equations"; Setosa "Image Kernels"),
  text (StretchText, variable level-of-detail slider) and link previews (Wikipedia hover cards).
- **Authoring challenges.** Bespoke diagrams built from scratch; effort "closer to building a website
  than writing a blog post"; needs editorial + design + programming skills, usually a team; tools such as
  Idyll reduce programming tedium but give no design guidance; web tech rot threatens longevity; mobile
  adaptation; accessibility is an open problem; academic incentives do not reward it.
- **Not everything should be interactive**: worst case it distracts or goes unused.
- **Critical reflections (Parametric Press).** Accepted idea pitches and co-developed over four months;
  authors learned the skill through practice, feedback and iteration; real constraints beyond effective
  encodings: house style, page weight, mobile legibility, implementation time. Archival via WARC files.
- **Evidence gap.** Limited empirical evaluation; publishers do not share metrics; lab studies may not
  generalise. The NYT provided one of the few data points (only a fraction of readers interact with non-static content)
  and suggested designers move away from interactivity; other work found many readers, even on mobile,
  want interaction when it is core to the article's message. Authors call for research on when
  interactivity is worth its cost.

## Short quotes (optional, each < 40 words)
- "The act of creating a successful interactive article is closer to building a website than writing a blog
  post, often taking significantly more time and effort than a static article, or even an academic
  publication."
- "It is also important to remember that not everything needs to be interactive."
- "Only after readers make their prediction are they shown the actual data."
- "More research is needed in order to identify the cases in which interactivity is worth the cost of
  creation."

## Why it matters for this wiki
The closest thing to a research-backed taxonomy for the target format "interactive HTML page". Each
affordance maps to a small set of concrete, generatable widgets (parameter sandbox, predict-then-reveal,
hover-linked equation, level-of-detail slider, stepper). It also states the main bottleneck, authoring
cost, which is exactly what LLM generation changes, and the main caution: interactivity must be core to
the message or it is wasted.
