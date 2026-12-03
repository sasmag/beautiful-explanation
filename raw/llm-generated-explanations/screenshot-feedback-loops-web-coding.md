---
title: "Screenshot/VLM feedback loops for web generation (ReLook, WebGen-Agent, Vision-Guided Iterative Refinement)"
author: various
year: 2025-2026
url: https://arxiv.org/html/2510.11498v1 ; https://arxiv.org/html/2509.22644v1 ; https://arxiv.org/abs/2604.05839
type: paper
accessed: 2026-12-02
fetched: search-snippets-only
---
## Summary
Three papers where the generating agent renders the page, screenshots it and gets a VLM critique. Only search summaries read.

## Key points
- ReLook (ACL 2026 long papers, pp. 25471-25485; confirmed via search): multimodal critic scores screenshots and suggests fixes; zero reward for invalid renders to prevent reward hacking; names text-only failure modes: layout drift, interaction breakage, aesthetic inconsistency.
- WebGen-Agent: VLM gives description + appearance score per screenshot, with backtracking and best-step selection.
- Vision-Guided Iterative Refinement (ICLR 2026 workshop): critic-in-loop beats single-pass; most critiques concern aesthetics and functionality; fine-tuning recovered only ~25% of the gain (the ~25% figure could not be confirmed; unverified). Search summaries: up to 17.8% performance increase over three refinement cycles on WebDev Arena prompts; LoRA distillation said to internalise "a significant portion" of the gain; one summary says code quality can stagnate or regress slightly. Authors: Sansford et al., arXiv 2604.05839, ICLR 2026 workshop.
- A visual-prompting paper (2412.16829) ties each critique to a bounding box on the screenshot.
- DesignPref / UI benchmarks: general multimodal models show only moderate alignment with human design preferences (search summary).

## Why it matters for this wiki
Evidence base for render -> look -> fix loops, and a caution that the judge is imperfect.
