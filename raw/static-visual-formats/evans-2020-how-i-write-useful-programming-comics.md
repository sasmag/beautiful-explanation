---
title: "How I write useful programming comics"
author: Julia Evans
year: 2020
url: https://jvns.ca/blog/2020/12/05/how-i-write-useful-programming-comics/
type: article
accessed: 2026-12-02
fetched: full
---
## Summary
Short post, read in full. Evans says drawing is not the hard part of her one-page comics; choosing
the content is. She sorts her comics into three types and says where the content for each comes from.

## Key points
- Tools are incidental: she calls herself very bad at drawing and says well-loved comics were made by
  photographing a notebook with a phone.
- Type 1, the *Surprising/Hidden Fact*: e.g. SELECT queries are not executed in the order written; a
  git branch is a pointer to a commit; cookies let a server store information in the browser. Two
  subtypes: facts about something you can do, and facts that explain why something behaves as it does.
- Type 2, the *List of Important Things about X*: every Linux networking tool she knows, the most
  important HTTP request headers, grep's arguments. The comics people print and put on the wall are
  mostly lists. The value is in the selection: grep has many options, she uses nine, and each takes a
  few words. Topics are very specific.
- Type 3, the *Relatable Story* (taking on hard projects, getting better at debugging); she says she
  cannot yet describe how this type works.
- Sources of surprising facts: (1) things she herself learned recently and was surprised by;
  (2) "hard mode" - things she has known for years but which surprise people new to the topic. The
  way to find these is to explain the topic to someone who does not know it and watch where they
  react.
- She only makes comics about topics she knows well, because short is harder than long: a
  1200-word post can be written while still confused; naming "the 3 most important surprising facts"
  cannot.

## Short quotes (optional, each < 40 words)
- "it's not just 'a list of facts about X' (anyone can make a list!) but a list of the most important
  facts about X."
- "I find writing short things a LOT harder than writing long things."

## Why it matters for this wiki
Gives two content templates for a one-page explainer that an LLM can fill from text (the one
surprising fact; the curated list) and names the real bottleneck: selection requires understanding.
