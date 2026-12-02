---
title: "How to teach technical concepts with cartoons"
author: Julia Evans
year: 2017
url: https://jvns.ca/teach-tech-with-cartoons/
type: article
accessed: 2026-12-02
fetched: full
---
## Summary
Text read in full (images not viewed; their content inferred from captions and surrounding text).
Evans lists the tactics she uses to turn computer concepts into one-page cartoons, and argues that
the skill is cartooning (selection, staging, brevity), not drawing.

## Key points
- The three skills she names: use very few words (a mutex cartoon has "maybe 60 words"); break the
  topic down into its key ideas; stage relevant scenarios (pick the example that shows the idea).
- Tactics:
  - *Personify the characters*: turn a system into a cast that talk to each other (kubelet and API
    server; a laptop, a router, an operating system, a program). Doing so marks which components
    matter and that they communicate.
  - *Show a scene*: once the cast exists, show them interacting in a concrete situation (two programs
    and one mutex; program 2 thinks "not my turn yet").
  - *Make a list*: lists of tools, attributes, steps, strategies. Lists have an obvious structure, do
    not claim to be exhaustive, and the reader usually knows some items and learns the rest.
  - *Make a diagram*: memory fragmentation, the fields of a UDP packet; arrows and colour mark what
    matters, and less important fields are greyed out.
  - *Make a joke*: computers are confusing and that is funny (a worried scheduler).
  - *Just write some text*: sometimes a handwritten paragraph is enough.
  - *Paste some computer output*: real strace output, then annotate it.
  - *Trace icons/logos* to make up for limited drawing skill.
- Layout: she shows several page structures - a list, a list of many small things, numbered step
  panels, a conventional comic grid, and an unstructured page - and judges the unstructured one hard
  to follow. Panels split the page and make reading order clear.
- Clear versus fun: drawings can make a topic clearer or merely more fun. Her test on a Kubernetes
  picture book: if the drawings were removed, would the document still carry the same information?
  There the answer was yes, and the book left out etcd, the one fact she needed to understand
  Kubernetes. Drawing a shark for Wireshark is her example of fun-only illustration.

## Short quotes (optional, each < 40 words)
- "Taking a complicated computer system and breaking down 'ok, these are 3 main important characters
  in this system' is incredibly useful."
- "just making something a cartoon doesn't necessarily mean it teaches what people need to know"

## Why it matters for this wiki
A practitioner's vocabulary of page-level building blocks (cast, scene, list, diagram, annotated
output, joke) plus a removal test for decorative illustration. All of them can be driven from text.
