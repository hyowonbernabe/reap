---
name: storyscope-narrative-tells
description: Find and fix the structural (narrative-level) signs of AI writing that survive surface humanizing, based on StoryScope (Russell et al., arXiv 2604.03136). Use alongside humanizer when finalizing fiction, essays, reflections, reports or papers that must read as human-written, when a text still feels AI-made after word-level cleanup, or when the user mentions StoryScope, narrative tells, over-explaining, or tidy AI structure.
---

# StoryScope narrative tells

Source: Russell et al., "StoryScope: Investigating idiosyncrasies in AI fiction" (arXiv 2604.03136v6). Code and data: https://github.com/jenna-russell/storyscope

## What the paper found (keep these facts straight)

- 61,608 stories (~4,750 words avg) written to 10,272 prompts by one human author and five LLMs (Claude Sonnet 4.6, GPT-5.4, Gemini 3 Flash, DeepSeek V3.2, Kimi K2.5).
- 304 interpretable narrative features across 10 NarraBench dimensions: agents, social network, events, plot, structure, setting, time, revelation, perspective, style.
- Narrative features alone, with all style features removed, separate human from AI at 93.2% macro-F1 (96.0% with style). Six-way attribution: 68.4% (77.3% with style).
- Surface editing barely helps: after LAMP span-level rewriting of clichés, purple prose and redundant exposition, the narrative detector still scored 93.9% (vs 95.5% unedited). **Word-level humanizing does not remove structural tells.** Changing them takes structural rewrites.
- AI stories cluster together; human stories are rarer and more spread out (rarity percentile 0.71 vs 0.49). The human story was the rarest of six versions 57.8% of the time.
- Scope caveat: measured on long-form fiction. For essays and papers, treat the findings as analogies, not measured facts.

## The 30 core features (human vs AI means; AI averaged over five models)

AI-elevated, thematic over-determination:
- Thematic explicitness and moralizing (3.28 vs 3.94 on 1-5); moral/philosophical weighting (3.26 vs 3.68); thematic unity (4.41 vs 4.74).
- Narrator explicitly comments on the theme: 52% vs 77%.
- Dialogue used for philosophical debate: 34% vs 59%.
- References are vague "implicit echoes": 50% vs 72%.

AI-elevated, sensory and embodied performativity:
- Emotion shown through the body (tight chest, cold sweat): 38% vs 81%. Explicit emotion labels ("she felt afraid"): 29% human vs 8% AI.
- Setting mirrors inner states (3.58 vs 4.07); environment/nature emphasis (2.83 vs 3.21); smell imagery 57% vs 82%; sensory density and depth of interior access both higher for AI.

AI-elevated, structural streamlining:
- One continuous causal chain (3.92 vs 4.20); no subplots 57% vs 79%.
- Resolution driven by the protagonist's own choice 46% vs 69%; resolved through internal understanding or acceptance 27% vs 47%.
- Main character introduced by external description 30% vs 52%; finer spatial detail and clearer opening grounding; more build-up before the threat.

Human-elevated:
- Names specific texts, authors, places, brands: 47% vs 24%; balanced mix of explicit and implicit references 37% vs 16%.
- Breaks the fourth wall (0.67 vs 0.39) and addresses the reader directly (0.28 vs 0.07).
- Temporal complexity: chronological discontinuity, flashbacks/flash-forwards, nonlinear framing to delay a reveal, revelations that force re-reading earlier parts.
- Diversity: more locations, more dialogue relative to narration, subplots that parallel the theme (42% vs 21%), morally ambivalent protagonist (59% vs 38%).

Model fingerprints worth knowing (Claude is the most distinctive AI): Claude keeps event escalation flat, has the most uniform voice, honors conventions rather than subverting them (62%), favors epilogues and quiet endings, avoids dream sequences. GPT uses gossip/rumor as plot (64%), frames stories as looking back years later, leaves reconciliations ambiguous. Gemini gives the tidiest endings, long denouements, bleak settings, external character description. DeepSeek front-loads context. Kimi is the generic center.

## How to use it when revising

Run this after `humanizer` (which fixes word- and sentence-level tells). Humanizer cannot fix these.

1. **Stop over-explaining.** Delete sentences that state the lesson, moral, or "what this shows" when the content already shows it. One explicit takeaway per piece at most, and only where the genre needs one.
2. **Name real things.** Swap vague allusions ("as researchers have noted", "classic stories") for specific named sources, places, people, products. Never invent them: only names the source material or the user supplied.
3. **Allow loose ends and mixed feelings.** Keep a finding or ending partly unresolved where it honestly is. Let the subject, protagonist or recommendation be morally or practically mixed instead of tidy.
4. **Break the single straight line.** Where the form allows, open on a later point and circle back, add a side thread that echoes the main one, or delay a key fact so it re-frames what came before. Fiction: flashbacks, time jumps. Essays: start from the result or a concrete case, not the background.
5. **Name feelings plainly** sometimes ("I was annoyed") instead of always rendering them through the body or the weather. Cut setting-as-mood-mirror and smell/sensory padding.
6. **Talk to the reader** occasionally where the register permits (an aside, a direct "you").
7. **Vary escalation and voice.** Avoid the even, restrained, everything-wraps-quietly arc. Let intensity rise unevenly and the voice shift a little between sections.
8. **More dialogue / more voices** in fiction; in nonfiction, quote or paraphrase actual people and sources with their names.

## Applying it to academic or school writing

The required structure of a paper (intro, method, results, conclusion) is fixed, so do not break it. Apply the spirit inside sections:
- Cut narrator-style commentary that restates what a table or paragraph already said ("This shows that...", "Taken together, these highlight...").
- Keep specific, named citations instead of "studies show". Do not add citations that are not in the source list.
- Report disagreements and mixed results as mixed; do not force a single tidy story.
- Vary paragraph openings; not every paragraph should start with a topic sentence and end with a summary.
- Never change numbers, citations, quotes, or required headings.

## Limits

- The paper's detector is a research model on fiction, not a commercial checker like Turnitin or GPTZero. Do not promise a detection score.
- Content must stay true to the source. Structural edits must not invent events, sources, or findings.
