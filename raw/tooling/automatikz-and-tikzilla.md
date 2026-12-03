---
title: AutomaTikZ (ICLR 2024) and TikZilla (2026) - text-to-TikZ
author: Belouadi, Lauscher, Eger (AutomaTikZ); Greisinger, Eger (TikZilla)
year: 2026
url: https://arxiv.org/abs/2310.00367
type: paper
accessed: 2026-12-02
fetched: partial
---
## Summary
Abstract and parts of intro/related work of both papers (TikZilla: arxiv.org/abs/2603.03072).

## Key points
- AutomaTikZ: TikZ as intermediate representation for scientific vector figures because it offers "human-oriented, high-level commands"; DaTikZ, 120k TikZ drawings with captions; fine-tuned LLaMA/CLiMA beat GPT-4 and Claude 2 on similarity to human figures; GPT-4 and Claude 2 "tend to generate more simplistic figures".
- TikZilla (ICLR 2026, Greisinger and Eger; confirmed by search 2026-12-03): DaTikZ-V4 (more than 4x larger; over 2M samples per a summary, unverified), Qwen 3B/8B with SFT then RL using an inverse-graphics image encoder reward; human evaluation with over 1,000 judgments: +1.5-2 points over base on a 5-point scale, +0.5 over GPT-4o, matches GPT-5 on image-based evaluation (authors' claims; 3.46 vs 3.48 per a third-party summary; 9 annotators per appendix summary).
- Failure modes named for SFT-only models: "looping, irrelevant content, and incorrect spatial relations"; low compilation rates; lack of visual feedback.
- Generic similarity metrics (CLIPScore, DreamSim) correlate poorly with human judgments of scientific figures and invite reward hacking.

## Why it matters for this wiki
Best evidence that coordinate-heavy languages (TikZ, raw SVG by analogy - assumption) fail on spatial relations unless fed rendered feedback; also an argument for higher-level relation languages.
