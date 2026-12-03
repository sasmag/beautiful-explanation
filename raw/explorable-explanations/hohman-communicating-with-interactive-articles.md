---
title: "Communicating with Interactive Articles"
author: Fred Hohman, Matthew Conlen, Jeffrey Heer, Duen Horng (Polo) Chau
year: 2020
url: https://distill.pub/2020/communicating-with-interactive-articles/
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Distill article that connects practice in interactive articles (a corpus of "over sixty") to research
in education, HCI, visualisation and journalism, organised around five affordances, followed by
authoring challenges and reflections from running The Parametric Press. Main body text first read from the article's
repository, with citations blank; in the fact-check pass the rendered article on distill.pub (published
September 2020 per the page; URL year 2020) was fetched, which includes the reference list. Studies
named for the claims checked: scrollytelling vs stepper = McKenna et al., "Visual narrative flow" (Computer
Graphics Forum 2017) and Zhi, Ottley and Metoyer, "Linking and layout" (CGF 2019); prediction prompts =
Kim, Reinecke and Hullman, "Explaining the gap: Visualizing one's predictions improves recall and
comprehension of data" (CHI 2017). Other citations were not matched claim by claim. Figures, tables and
interactive demos were not viewed.

## Key points
- Five affordances:
  1. **Connecting people and data** - aesthetics and engagement raise time spent; animation is argued
     to help specifically for state transitions, uncertainty, causality and narrative; unit
     visualisations make data about individuals; scrollytelling vs stepper: one study found readers
     prefer either to static, with no engagement difference between them, another found better
     comprehension with slideshow layouts than vertical scroll (desktop only).
  2. **Making systems playful** - in-browser sandboxes and simulations remove setup barriers; multiple
     linked representations of one idea; Multimedia and Redundancy principles (3Blue1Brown, Primer);
     "Parable of the Polygons" cited for letting the reader manually run an algorithm later simulated.
  3. **Prompting self-reflection** - self-explanation; prediction prompts ("You Draw It"; Kim et al. is
     cited as showing that visualisations as prompts encourage self-explanation and improve recall; showing other readers' guesses was not shown to help recall);
     testing effect with low-stakes quizzes and feedback; spaced repetition embedded in writing.
  4. **Personalising reading** - location/input-driven stories; non-linear paths; segmenting content
     into small pieces with reader-controlled pacing ("A Visual Introduction to Machine Learning";
     Quantum Country with accounts and spaced repetition).
  5. **Reducing cognitive load** - details-on-demand: tooltips on data, selectable regions of
     illustrations, annotated/colourised mathematical notation linked to prose, StretchText-style
     variable level of detail (cost: authors must write several versions), link previews.
- Authoring challenges: closer to building a website than writing a post; needs editorial + design +
  programming skills; Idyll speeds authoring but encodes no design or learning-science guidance; bit
  rot/archiving; mobile; accessibility; academic incentives.
- "not everything needs to be interactive": unused or distracting interactivity wastes effort.
- Evidence caveat: "limited empirical evaluation"; the New York Times is reported as saying only a
  fraction of readers interact with non-static content, while other research found readers do use
  interactivity when it is core to the article's message.

## Short quotes (optional, each < 40 words)
- "There is limited empirical evaluation of the effectiveness of interactive articles."
- "The act of creating a successful interactive article is closer to building a website than writing a
  blog post"
- "Idyll encodes no knowledge of the positive impact of self-explanation, instead it requires authors
  to be familiar with this research and how to operationalize it."

## Why it matters for this wiki
The best single bridge from the practitioner canon to learning science, and an honest statement of
how thin the evidence is. Its diagnosis of authoring tools - they remove tedium but carry no design
knowledge - is precisely the gap an LLM-driven generator with a pattern catalogue is meant to fill.
