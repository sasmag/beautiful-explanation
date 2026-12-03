---
title: 3Blue1Brown - manim colour constants and site CSS
author: Grant Sanderson (3b1b/manim), site by 3Blue1Brown
year: n.d.
url: https://github.com/3b1b/manim/blob/master/manimlib/default_config.yml ; https://www.3blue1brown.com/
type: docs
accessed: 2026-12-02
fetched: partial
---
## Summary
Read (and re-checked on a second pass, 2026-12-02, all hex values, buffs and background against the raw file) `default_config.yml` (colour table, sizes, background) from 3b1b/manim and the ManimCommunity colour constants, plus a regex summary of the CSS of the 3blue1brown.com home page. Did not watch videos or open lesson pages (a lesson URL guess returned 404).

## Key points
- Colour system = five graded shades per hue, letters A (lightest) to E (darkest): BLUE_A #C7E9F1, B #9CDCEB, C #58C4DD, D #29ABCA, E #1C758A (3b1b) ; GREEN_C #83C167; YELLOW_D #F4D345; GOLD_C #F0AC5F; RED_C #FC6255; TEAL_C #5CD0B3; PURPLE_C #9A72AC; MAROON_C #C55F73; greys from #DDDDDD (A) to #222222 (E); pink #D147BD; orange #FF862F. Note 3b1b YELLOW_C is pure #FFFF00. ManimCommunity values differ slightly (e.g. BLUE_E #236B8E, YELLOW_C #F7D96F).
- Default background `#333333` (config `camera.background_color`), default stroke #DDDDDD, default fill #888888, mobject default white. So the signature look is saturated-but-soft pastels on dark grey, not pure black.
- Spacing constants: small_buff 0.1, med_small 0.25, med_large 0.5, large 1.0 (frame units); default edge buff 0.5, object-to-object 0.25. A fixed scale of four gaps.
- Convention (assumption from usage, not read in these files): one colour per mathematical object that persists across scenes; the code makes this easy via named constants and `set_color_by_tex` style helpers (not verified here).
- Site (3blue1brown.com) CSS: Source Serif 4 Variable (serif), Figtree Variable (sans), Sometype Mono Variable; widths in rem (30, 55, 70, 95rem); few hard-coded colours (#38761d, #c00, #00879c) besides #fff. Font families and rem widths re-verified in the served root CSS on the second pass.

## Short quotes (optional, each < 40 words)
none

## Why it matters for this wiki
The A-E shade ladder per hue plus a dark-grey ground is a ready token model for semantic colour coding; the same hue can mean the same concept in text, equation and figure. Existing entity: [grant-sanderson-3blue1brown](../../wiki/entities/grant-sanderson-3blue1brown.md).
