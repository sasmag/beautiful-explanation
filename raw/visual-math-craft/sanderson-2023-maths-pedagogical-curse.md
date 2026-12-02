---
title: "Math's pedagogical curse (JPBM Communications Award lecture, Joint Mathematics Meetings; slide title 'Raising the ceiling and lowering the floor of math exposition')"
author: Grant Sanderson (3Blue1Brown)
year: 2023
url: https://raw.githubusercontent.com/3b1b/captions/main/2023/maths-pedagogical-curse/english/transcript.txt
type: talk
accessed: 2026-12-02
fetched: full
---
## Summary
Transcript (about 13,600 words) of Sanderson's award lecture to an audience of mathematicians, read
in full from the 3b1b/captions repository, including the introduction and the Q&A. The video and slides were not viewed. The transcript is a
caption file: proper names are sometimes misspelt ("Isaiah Chuang" for Isaac Chuang, "Manu Kapoor"
for Manu Kapur, "Wurtle" for Wordle), so quotes below are transcript wording, not checked audio.
The year folder is 2023; the lecture date itself was not checked (unverified).

Thesis: mathematics has an exact, checkable test for when a text is *rigorous* and therefore
"done"; pedagogical clarity has no such test, so authors stop at rigour. Proposal: write down a
checklist for pedagogy that has the same binary, itch-scratching character, and treat a piece as
unfinished until it passes.

## Key points
- **Popularisation and education feed each other.** Material made as a classroom supplement often
  reaches more people than material made to be popular, because people "just want to learn" and do
  not want to be talked down to; they want the sense of looking at the authentic material.
- **"I thought I liked math until..."** is the failure he wants to explain (set theory class, linear
  algebra class).
- **Midas analogy.** Exactness is math's gift: unambiguous definitions, every object defined before
  use, every claim justified - "like a compiler checking code". The catch: once that checklist is
  satisfied the author feels done, while clarity is messy and has no completion point. He stresses
  rigour and clarity are not opposed; the best authors achieve both.
- **Worked critique: Poisson summation formula** in a textbook he recommends. The proof (a function
  with poles at the integers, a contour integral) is elegant but "handed down from on high".
  Missing pedagogical questions: what is the formula saying, why expect it, where would you meet it?
  His sketch: the left side is a very coarse Riemann sum; the zeroth Fourier term on the right is
  the integral; the other terms are corrections - so smooth functions need less correction.
- **Candidate checklist items** (stated as yes/no questions):
  1. Does each definition have a motivating example - before, not after, the theorem?
  2. Do the proofs feel rediscoverable?
  3. Does it feel personal - a person talking with some emotion?
  4. Are there diagrams; if something should be illustrated, is it?
  Then the three he develops:
  5. **Are the core ideas given diagrams?**
  6. **Are abstractions preceded with concrete examples?**
  7. **Does the lesson start with some kind of motivating question?**
  Added in Q&A: 8. Do you have a compelling reason to believe the audience in front of you cares?
  And a "zeroth law": there is a cool thing to show, usually a slightly different perspective.
- **Diagrams as discovery (zeta function example).** The video on the Riemann zeta function came
  from playing with a visualisation, not from a script. Each term of the sum is a vector; adding an
  imaginary part to the input rotates each term without changing its length, so the sum becomes a
  spiral. Mapping a grid of the whole right half-plane through the function produced an image with
  an abrupt edge that "is just sort of screaming at you" to be continued - which became the framing
  for analytic continuation. He had studied the function and did not know what the picture would
  look like. The picture also raises questions for experts (where is the edge, is it straight?).
- **Visuals need not be expensive.** A pencil sketch counts. Anecdote: Michael Nielsen wrote text,
  his co-author flagged "this needs a diagram" and filled them in - a two-person forcing function.
- **Concrete before abstract (difference of squares).** Class A: factor 35, then 143, then 3,599;
  notice each is one less than a square and the factors straddle the root; draw a 6x6 grid, remove a
  corner, rearrange into a rectangle; generalise to x^2 - y^2 = (x+y)(x-y). Class B: state the
  formula, verify by expansion, hand out a worksheet. B starts with "the most powerful thing"
  because it is quickest to verify. A populates the mind with instances one layer of abstraction
  lower (algebra -> numerals -> quantities) so the abstraction "articulates a pattern that already
  existed". Abstraction remains the goal. He admits every first draft of his violates this, because
  experts think from the abstraction down.
- **Layers of abstraction** as an explicit planning tool: quantities -> numerals -> algebra ->
  functions -> vector spaces -> ... For any target layer, first give data from the layer below.
  Example for abstract vector spaces: 3x3 magic squares (what is the dimension, what is a basis?).
- **Problem before instruction.** Cites Manu Kapur, "Productive Failure in Learning Math": two
  groups of students, same two hours, order flipped (problem solving then instruction vs. the
  reverse); topic standard deviation; prompt: design measures to decide which of two basketball
  players is more consistent. As Sanderson reports it: no real difference on procedural items;
  conceptual understanding "like two standard deviations higher" and transfer "like one standard
  deviation higher" for problem-first; that group also found the instruction more effortful. He
  adds a grain-of-salt caveat. Hard to do in video (viewers rarely pause); a textbook can at least
  put the right question first and tell the reader to stop and think.
- **Q&A.**
  - Avoid "obviously" and "clearly"; tell learners epiphany is rare.
  - On "truth, nothing but the truth, but never the whole truth": be honest about hand-waving; he
    credits the Feynman Lectures with calling out simplifications as they happen.
  - **Discovery fiction** (he attributes the name to "a friend"): a made-up sequence of flawed idea
    -> fix -> new flaw -> fix that motivates otherwise arbitrary constructs; it need not match
    history; most of the lesson then describes things that are wrong, which is fine if flagged.
  - When the topic is assigned rather than chosen: take the important formula and, **starting from
    the innermost part**, ask "how would you draw this?", then how the drawing changes as a
    parameter is tweaked. His Fourier transform video was made this way without a prior insight.
    Only affordable for the important formulas.
  - Unmotivated audiences: connect to a pre-existing interest (his Wordle video as a vehicle for
    information theory); and clarity itself generates interest.

## Short quotes (optional, each < 40 words)
- "what I would love to see or would love to feel is a sense of how I might have discovered that myself."
- "I try to ask are abstractions preceded with concrete examples."
- "the allure of something that's like exact in the sense that rigor is exact is so tempting that it can sometimes mean we lose sight of the other forms of completion that are just as worthy."
- "what would you draw if you had to communicate non-linguistically with someone to convey the idea."

## Why it matters for this wiki
The most directly usable source in this strand: explanation quality restated as a set of binary
checks that a generator (or a reviewer pass) can run over a draft, each with a worked example, plus
a procedure for deriving a visual from a formula when no insight is available.
