---
title: Unit pictogram chart
type: pattern
tags: [visual-form, isotype, counts, quantity, static, slides]
sources: [raw/static-visual-formats/isotype-wikipedia.md, raw/information-design/bateman-2010-useful-junk-and-few-2011.md, raw/other-traditions-and-critiques/inbar-2007-bateman-2010-few-2011-chartjunk-debate.md, raw/static-visual-formats/holmes-2023-policyviz-joyful-infographics.md]
updated: 2026-12-02
---
# Unit pictogram chart

Merges "Unit pictogram chart (Isotype)" and "Pictogram as data-ink".

## Intent
Show counts as repeated same-size pictograms of the subject, each worth a fixed stated amount, on a common
baseline, with the message as title, so the depiction itself carries the quantity without non-data
decoration.

## When to use / when not
- Use for a few counts that a general audience should remember ("how many of what?"), especially a single
  message.
- Not for precise comparison of many values or for lookup charts; use sorted bars.
- Never scale one icon by value: the reader cannot tell whether to compare height or area.

## How it works
1. Choose a unit and state it in words ("each figure = 1 million people").
2. Flat, simplified pictograms, no perspective, designed to be repeatable; one icon per category.
3. Repeat icons in rows on a common baseline; partial icons only if clearly cut.
4. Title states the message; direct labels with the numbers.

## Exemplars
- Isotype (Vienna, from the mid-1920s, Otto Neurath, Marie Neurath as "transformer", Gerd Arntz's
  pictograms) (https://en.wikipedia.org/wiki/Isotype_(picture_language)).
- [Nigel Holmes](../entities/nigel-holmes.md)'s friendly infographics (https://policyviz.com/podcast/episode-243-nigel-holmes/).

## Evidence
- Isotype's rules and motto ("To remember simplified pictures is better than to forget accurate figures")
  via Wikipedia only ([Isotype](../entities/isotype.md)).
- Area vs length distortion of scaled icons ([graphical integrity and proportional ink](../concepts/graphical-integrity-and-proportional-ink.md)).
- Bateman et al. 2010: embellished charts remembered better in a small study; Few: only for narrow
  single-message cases ([data-ink and chartjunk](../concepts/data-ink-and-chartjunk.md),
  [critiques of the explainer canon](../concepts/critiques-of-the-explainer-canon.md)). Evidence thin.

## Generating it from text
From a count claim, compute icon counts from the unit (round explicitly and state rounding), pick a plain
icon of the subject from a small consistent set, lay out in code. Lint: no scaled icons, unit stated, total
consistent with the source number.

## Fits
Static and slides: native. Interactive: hover an icon row for exact values.

## Related patterns
[Form from the question](form-from-the-question.md) · [Annotate the finding](annotate-the-finding.md) ·
[One-page explainer](one-page-explainer.md)
