<p align="center">
  <img src="assets/logo.png" alt="reap logo" width="160">
</p>

<h1 align="center">reap</h1>

<p align="center"><b>Kill the AI in your writing.</b><br>One skill that scrubs, rewrites and checks finished writing until it reads like you wrote it.</p>

<p align="center">
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20OpenCode%20%C2%B7%20Cursor%20%C2%B7%20Gemini%20CLI-c8102e" alt="Works with Claude Code, Codex, OpenCode, Cursor, Gemini CLI">
  <img src="https://img.shields.io/badge/license-MIT-555" alt="MIT license">
</p>

<p align="center">
  <a href="#before-and-after">Example</a> &nbsp;&middot;&nbsp;
  <a href="#how-it-works">How it works</a> &nbsp;&middot;&nbsp;
  <a href="#install">Install</a> &nbsp;&middot;&nbsp;
  <a href="#usage">Usage</a> &nbsp;&middot;&nbsp;
  <a href="#built-on">Built on</a>
</p>

---

AI writing gives itself away on three levels. Hidden characters and file metadata mark it before anyone reads a word. Stock phrases and even rhythm mark it sentence by sentence. Under both sits the structure: the tidy argument, the lesson spelled out, the ending that wraps everything up. Most humanizers only touch the middle layer.

reap goes after all three. It runs the best open-source skills for each layer in the order that works, installs the ones you're missing, and checks every step against your original. Your numbers, citations and quotes come out exactly as they went in.

reap is built to get past Turnitin, GPTZero, Originality.ai and the other popular AI detectors. It targets the hidden marks, the word patterns and the structure those tools look for.

## Before and after

Here's the kind of change reap makes. A paragraph from a lab report, straight out of a chatbot:

> In today's rapidly evolving landscape of machine learning, our model represents a pivotal step forward. It's not just accurate; it's a testament to robust design. The model achieved 91.4% accuracy on the test set (Lee, 2021; Kim, 2023), showcasing its ability to generalize, adapt, and excel. Ultimately, these results underscore the crucial role of careful preprocessing.

After `/reap`:

> The model reached 91.4% accuracy on the test set, close to what Lee (2021) and Kim (2023) report for similar data. Most of that gain came from preprocessing. Before we cleaned the labels, it stalled in the low 80s.

The 91.4%, both citations and the claim about preprocessing all survive. The filler, the "not just X" contrast, the list of three and the closing moral are gone. reap only adds a detail like the "low 80s" when it's already in your source. If it isn't, the sentence gets simpler instead.

## How it works

```mermaid
flowchart LR
    A[Your draft] --> B[Setup]
    B --> C[Scrub]
    C --> D[Reap]
    D --> E{Turnitout?}
    E -- yes --> F[Harvest] --> G[Repair] --> H[Verify]
    E -- no --> H
    H --> I[Final file]
```

| Stage | What happens |
| --- | --- |
| **Setup** | Checks for the skills reap uses and installs any that are missing. |
| **Scrub** | Strips zero-width characters, hidden marks, smart punctuation and AI metadata from the text and from the DOCX or PDF. Runs on every file, every time. |
| **Reap** | [humanizer](https://github.com/blader/humanizer) rewrites the word-level tells, then a StoryScope pass reworks the structure. Runs once, on the finished piece, so the meaning stays put. |
| **Harvest** | Optional. Exports a clean, paragraph-only `.txt` for you to run through Turnitout. |
| **Repair** | Fixes what Turnitout breaks and keeps the word choices it got right. |
| **Verify** | A fresh agent with no context reads the result against your original and flags any drift. reap fixes it, scrubs again and rebuilds your PDF or DOCX. |

### What each layer catches

| Layer | Examples | Handled by |
| --- | --- | --- |
| Hidden | zero-width spaces, BOMs, bidi marks, no-break spaces, C2PA and XMP metadata, generator tags | [watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) |
| Words | "delve", "pivotal", "testament", not-X-but-Y, groups of three, one-line closers, em dashes, bold labels | [humanizer](https://github.com/blader/humanizer) |
| Structure | the moral spelled out, one straight causal line, every loose end tied, vague "studies show" references | StoryScope pass |

### The Turnitout loop

If you also use Turnitout, reap handles both sides of it. It saves a copy, hands you a paragraph-only `.txt`, and waits. Paste the output back with `/reap repair` and it puts each paragraph back in place, then undoes the usual damage:

- filler like "broadly speaking", "in real-world scenarios" and "As, well,"
- sentences reordered so a pronoun points at the wrong thing
- lowercased names and acronyms
- `(Lee, 2021; Kim, 2023)` turned into `(Lee, 2021. Kim, 2023)`
- renamed headings, and metrics swapped for different ones (accuracy for precision)

Every number and citation is then checked against the saved copy.

## Install

With the [Skills CLI](https://skills.sh), for every agent at once:

```bash
npx skills add hyowonbernabe/reap --global --agent '*'
```

Or clone it into your agent's skills folder:

| Agent | Command |
| --- | --- |
| Claude Code | `git clone https://github.com/hyowonbernabe/reap ~/.claude/skills/reap` |
| Codex | `git clone https://github.com/hyowonbernabe/reap ~/.agents/skills/reap` |
| OpenCode | `git clone https://github.com/hyowonbernabe/reap ~/.config/opencode/skills/reap` |
| Cursor | `git clone https://github.com/hyowonbernabe/reap ~/.cursor/skills/reap` |
| Gemini CLI | `git clone https://github.com/hyowonbernabe/reap ~/.gemini/skills/reap` |

On Windows, `~` is your user folder (`$HOME` in PowerShell).

There's nothing else to set up. The first time you run reap, it installs humanizer, the watermarks-remover skills and the StoryScope skill next to itself.

## Usage

| Command | What it does |
| --- | --- |
| `/reap essay.docx` | The full run: setup, scrub, reap, then it asks about Turnitout. |
| `/reap scrub notes.md` | Scrub only. Safe to run as often as you like. |
| `/reap repair essay.docx` | Fix the Turnitout output you just handed back, then verify. |

In Codex, use `$reap` instead of `/reap`. In any other agent, just ask it to reap the file.

reap works on `.docx`, `.md`, `.txt`, `.tex` and `.html`, and rebuilds the PDF when there is one. Run it once the piece is finished. That's when it does its best work.

### What never changes

- numbers, units and dates
- citations and reference lists
- direct quotes
- required headings
- code, commands, paths, URLs and formulas
- table data

reap won't invent a fact, source or result to make a sentence sound better.

## Built on

reap brings these projects together and installs them for you. Go give them a star.

- **[humanizer](https://github.com/blader/humanizer)** by blader. The sentence-level rewrite, built on Wikipedia's guide to spotting AI writing. MIT.
- **[watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover)** by Guillaume Meyer. Its `clean-user-facing-text` and `remove-ai-marks` skills power the scrub. MIT.
- **[StoryScope](https://arxiv.org/abs/2604.03136)** by Russell et al. The research behind the structural pass. It found that narrative features alone separate human from AI fiction at 93.2% macro-F1, and that word-level editing barely moves that number. reap ships a skill built on its findings.

## License

[MIT](LICENSE)
