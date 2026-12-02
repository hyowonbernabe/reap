# StoryScope, in short

Fallback for when the `storyscope-narrative-tells` skill is not installed.

Source: Russell et al., "StoryScope: Investigating idiosyncrasies in AI fiction", [arXiv 2604.03136](https://arxiv.org/abs/2604.03136). Code and data: https://github.com/jenna-russell/storyscope

## What the paper found

- On about 61,600 long stories by one human author and five LLMs, a classifier using only narrative features (no style features at all) told human from AI at 93.2% macro-F1.
- Word-level editing barely moved it (95.5% before, 93.9% after rewriting clichés and redundant exposition). Fixing words does not fix structure.
- AI text over-explains its theme, renders feelings through the body and the weather, follows one straight causal line, and ends tidy. Human text names specific things, jumps in time, carries side threads and leaves some things open.
- It was measured on fiction. For essays and papers, treat it as a guide, not a measured fact.

## What to do after humanizer

1. Cut sentences that state the lesson or "what this shows" when the content already shows it.
2. Replace vague references ("studies show", "experts note") with the specific named sources the text already cites. Never add new ones.
3. Leave mixed or unresolved findings mixed. Do not force one tidy conclusion.
4. Where the form allows, start from a concrete case or result instead of background.
5. Name a feeling plainly now and then instead of describing a tight chest.
6. Vary paragraph shape: not every paragraph opens with a topic sentence and closes with a summary.
7. In papers, keep the required sections and headings exactly. Apply the above inside them.
