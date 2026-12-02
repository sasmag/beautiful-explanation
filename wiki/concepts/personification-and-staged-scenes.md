---
title: Personification and staged scenes (give the system a cast, then show a scene)
type: concept
tags: [static-visual-formats, comics, characters, personification, narrator, humour]
sources: [raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md, raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md, raw/static-visual-formats/mccloud-understanding-comics-secondary.md, raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md, raw/static-visual-formats/holmes-2023-policyviz-joyful-infographics.md]
updated: 2026-12-02
---
# Personification and staged scenes

A technique used by the most widely read illustrated explainers: turn the parts of an abstract system
into characters, then explain the system by showing the characters in a concrete situation.

## The two moves

**1. Cast.** [Julia Evans](../entities/julia-evans.md) takes a system and names its "main important
characters" - a laptop, a router, the operating system, a program; in Kubernetes the kubelet and the
API server - and draws each as a simple figure that can speak
([note](../../raw/static-visual-formats/evans-2017-how-to-teach-technical-concepts-with-cartoons.md)).
Choosing the cast is already an explanation: it says which three or four components matter and that
they talk to each other.

**2. Scene.** The characters are then put into one specific situation. Two programs and one mutex:
program 2 thinks "not my turn yet". Evans calls this "staging relevant scenarios" and lists it among
the three core skills of explaining with cartoons, next to using few words and breaking a topic into
key ideas.

[Tim Urban](../entities/tim-urban-wait-but-why.md) does the same with forces instead of components.
Procrastination is explained through characters in his head, because that is "way better than just
explaining the psychology"; when a concept involves characters he draws stick-figure people or
animals ([note](../../raw/static-visual-formats/urban-2018-first-round-parsing-complex-ideas.md)).

## Why it might work

- **Speech states intent.** A speech or thought bubble carries what a component is "trying" to do,
  which a box-and-arrow diagram cannot say.
- **A scene is a concrete case**, so the technique is a form of
  [concrete before abstract](concrete-before-abstract.md).
- **Simple figures.** McCloud is reported to argue that minimally detailed characters are easier to
  identify with ("masking"; second-hand -
  [note](../../raw/static-visual-formats/mccloud-understanding-comics-secondary.md)). Stick figures
  are also cheap and do not date.
- **Delight and memory.** Urban's claim: if readers smile, "it's gonna stick a lot better". This is a
  practitioner's belief. The learning-science strand's
  [coherence principle](coherence-and-seductive-details.md) warns that interesting but irrelevant
  material can hurt; the two are compatible only when the amusing element *is* the mechanism.

No controlled evidence for personification as such was found in this strand (open question).

## The narrator decision

Urban says choosing who carries the explanation is often the hardest part. His questions: who takes
the reader by the hand - the author or a character? Is the narrator visible? What voice and which
emotions? Is their job to show or to tell?

## Rules of use (derived)

- **Cast of three to five.** Each character is one component or force with one job (assumption on
  the number; Evans speaks of "3 main important characters").
- **Characters only say true things.** A bubble is a claim about the system. Evans's worried
  scheduler is a joke, but what it worries about is what the scheduler really does.
- **One scene, one idea.** A scene that tries to show several mechanisms becomes a strained analogy
  ([limited analogy and visual metaphor](limited-analogy-and-visual-metaphor.md)).
- **Do not let the costume carry extra meaning.** Giving the database a moustache implies nothing;
  giving it a crown implies a hierarchy that may not exist.
- **Match tone to subject and audience.** [Nigel Holmes](../entities/nigel-holmes.md): for grave
  subjects nothing may get in the way of the information
  ([note](../../raw/static-visual-formats/holmes-2023-policyviz-joyful-infographics.md)).
- **Depict people with care.** Holmes reports his early default figure was a white man and that
  readers objected. Neutral stick figures or non-human characters avoid the default.

## Failure modes

- **Anthropomorphic misconception**: the reader concludes the component "wants" or "decides"
  something. Flag where the character model stops holding ([flagged simplification](flagged-simplification.md)).
- **Mascot without function**: a character that only decorates. Removal test in
  [explanatory versus decorative illustration](explanatory-versus-decorative-illustration.md).
- **Tone mismatch**: playful characters on a dry text make readers feel misled (Evans's pattern 4,
  [note](../../raw/static-visual-formats/evans-2021-patterns-in-confusing-explanations.md)).

## Generating it from text

1. List the entities in the text that act (send, wait, decide, block, store).
2. Keep the few that the main point depends on; assign each a simple visual identity and a
   one-phrase role.
3. Find or construct the smallest situation in which the main point becomes visible - usually a
   conflict, a wait, or a hand-off.
4. Script it as 2 to 6 panels: who says or thinks what. Every line must paraphrase a statement in the
   source.
5. Add one caption stating the general rule the scene illustrates.

Fits static pages and slides directly; in interactive HTML the same cast can step through a scene
under reader control.

## Related

- [Comics grammar](comics-grammar-closure-and-transitions.md): subject-to-subject transitions.
- [Motivation, macro and micro](motivation-macro-and-micro.md).
