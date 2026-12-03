---
title: Distributional convergence and the "AI look"
type: concept
tags: [ai-look, prompting, design-defaults, skills]
sources: [raw/aesthetics/explanation-site-css-survey.md, raw/llm-generated-explanations/anthropic-frontend-design-blog.md, raw/llm-generated-explanations/anthropic-frontend-design-skill.md, raw/llm-generated-explanations/anthropic-artifact-and-canvas-skills.md, raw/llm-generated-explanations/napkin-and-gamma-tools.md, raw/other-traditions-and-critiques/doshi-hauser-2024-ai-homogenisation.md, raw/other-traditions-and-critiques/bastani-2025-guardrails.md, raw/exemplar-teardowns/ciechanowski-mechanical-watch.md, raw/exemplar-teardowns/red-blob-and-distill-gaussian-processes.md, raw/exemplar-teardowns/explainer-blogs-samwho-load-balancing.md, raw/exemplar-teardowns/data-journalism-pudding-wiki-death.md]
updated: 2026-12-03
---
# Distributional convergence and the "AI look"

**Claim.** Without steering, an LLM picks the highest-probability design choice in every dimension, so outputs share a recognisable look: Inter or system fonts, purple-on-white gradients, uniform rounded cards, fade-in on everything. Anthropic calls this "distributional convergence" ([blog](../../raw/llm-generated-explanations/anthropic-frontend-design-blog.md)). Gamma's own guides concede the same for common deck types ([tools](../../raw/llm-generated-explanations/napkin-and-gamma-tools.md), vendor claim).

**Why it matters for explanations.** A generic look is also a generic *structure*: the same hero, the same three cards, the same numbered steps. For explanation, convergence harms in a second way - the chosen form may not fit the content (see [format selection by question](format-selection-by-question.md), [visual form decision rules](visual-form-decision-rules.md)).

**What works, per the sources.**
1. *Name the defaults and ban them*, with concrete alternatives (frontend-design list of "tells").
2. *Write at the right altitude* - neither hex codes nor "make it beautiful".
3. *Ground in the subject*: use the brief's real content and vocabulary; open with the subject's most characteristic element.
4. *Make structure carry information*: numbering only for real sequences, dividers only where they separate something ([skill](../../raw/llm-generated-explanations/anthropic-frontend-design-skill.md)). This lines up with [explanatory vs decorative illustration](explanatory-versus-decorative-illustration.md) and [data-ink](data-ink-and-chartjunk.md).
5. *Spend boldness in one place*; check with "remove one accessory".
6. *Supply specific input.* [Gamma and Napkin](../entities/napkin-ai-and-gamma.md) outputs get more specific when the text is specific.

**Warning: bans become defaults.** The blog itself says Claude converges again on new picks (Space Grotesk). The skill's own list of tells includes a cream background with terracotta accent, and notes #D97757 is Anthropic's own accent (confirmed on re-read). A fixed avoid-list therefore needs rotating or a plan/review step that forces a deliberate choice (assumption: the rotation need is inferred from these two facts).

**Open.** Whether "distinctive" improves *learning* is untested in these sources; see [open questions](../syntheses/strand-llm-generated-explanations.md).

## Observed counter-examples (aesthetics strand)
The admired sites each make one non-default typographic choice and keep a small flat palette with named roles; see [teardowns](../syntheses/explanation-site-design-teardowns.md) and the token approach in [explanation design tokens](explanation-design-tokens.md).

Browser measurements (2026-12-03, [exemplar teardowns](../syntheses/exemplar-teardowns.md)) complicate the list of tells. Ciechanowski sets his headings in Inter 600. Distill's 2019 template uses a system sans stack for the body. samwho frames every figure with a 1 px hairline and a 16 px radius, and Pudding's Wiki death sets its scroll steps on soft-shadowed cards. None of the 16 raw notes records a gradient background (not checked systematically). So a single tell (font, radius, card) does not make the look. That the combination and its uniformity across every block do is our reading (assumption). For the generator's defaults, avoid the named tells anyway, because they are what an unsteered model converges to: the proposed default token set keeps Plex for headings instead of Inter ([page system from tokens](../patterns/page-system-from-tokens.md#default-token-set-derived-from-the-teardowns)).

## Evidence from outside design: homogenisation and deskilling (strand: other traditions and critiques)
The only controlled evidence found on convergence is not about visual design: Doshi and Hauser (2024) report that short stories written with GPT-4 ideas were rated more novel and useful but more similar to one another than human-only stories (293 writers, one model, one prompt). A second experiment (Bastani et al. 2025, via a write-up) found that unguarded chat help improved practice scores and lowered later exam scores in maths, while a hint-based tutor did not. Neither studied explanations or figures; transfer is an assumption. Implication for the "AI look": convergence across *documents* is a collective cost not visible in a single output, so rotate or seed choices per document and review outputs side by side. See [critiques of the explainer canon](critiques-of-the-explainer-canon.md) section 6.
