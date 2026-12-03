---
title: NotebookLM visual overviews (slide decks, infographics, video)
type: entity
tags: [notebooklm, nano-banana, slides, infographic, image-model]
sources: [raw/llm-generated-explanations/notebooklm-nano-banana-overviews.md]
updated: 2026-12-02
---
# NotebookLM visual overviews

From user-supplied sources, NotebookLM produces Video Overviews (six styles added Oct 2025: Watercolor, Papercraft, Anime, Whiteboard, Retro Print, Heritage), Slide Decks and Infographics (Nano Banana Pro), and from March 2026 Cinematic Video Overviews (Gemini 3 + Nano Banana Pro + Veo 3, Ultra tier). Evidence is search summaries only, but re-checked 2026-12-02: styles (Oct 2025), Nano Banana Pro infographics and slide decks (Nov 2025, Workspace Updates), PPTX export (Workspace Updates, 2026-03-20) and Cinematic Video Overviews (2026-03-04, AI Ultra, English) are consistent across Google-owned and secondary pages.

**Architectural contrast.** Slides and infographics are *image-model output*, so layout and text are rasterised: strong look and in-image text, weaker editability and numeric exactness (assumption; PPTX export exists per a Google Workspace Updates post of March 2026). Code-rendered HTML/SVG ([Google generative UI](google-generative-ui.md), [Anthropic skills](anthropic-skills-for-visual-output.md)) gives exact, inspectable, interactive output. A hybrid - plan with an LLM, render text in code - is the [DiagrammerGPT](diagrammergpt.md) lesson.

**Grounding.** Output is limited to the user's sources, which reduces hallucinated content but not hallucinated visual structure ([failure modes](../concepts/generated-explanation-failure-modes.md)).
