<p align="center">
  <img src="assets/logo.png" alt="reap logo" width="160">
</p>

<h1 align="center">reap</h1>

<p align="center">A Claude Code skill that cleans up finished writing in a fixed order before you hand it in or publish it.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Claude%20Code-skill-c8102e" alt="Claude Code skill">
  <img src="https://img.shields.io/badge/license-MIT-555" alt="MIT license">
</p>

## What it does

reap doesn't rewrite much itself. It runs a few skills you already have, always in the same order, and checks their work.

1. **Scrub.** Removes invisible characters, watermark characters and AI metadata from every file it touches. This step changes no words, so it runs every time, on drafts too.
2. **Reap.** Runs [humanizer](https://github.com/blader/humanizer), then a StoryScope-based pass for structural tells. Once, when the writing is done. Running rewriters on every draft slowly shifts the meaning.
3. **Harvest.** Optional. Saves a copy and exports the body paragraphs as a plain `.txt` so you can put them through Turnitout yourself.
4. **Repair.** Fixes what Turnitout broke (added filler, lowercased names, mangled citations, renamed headings, swapped metrics) and keeps the rest of its wording.
5. **Verify.** A fresh subagent compares the result to the saved copy and flags meaning changes and hard-to-read sentences. Then one more scrub, and the PDF or DOCX gets rebuilt.

Numbers, citations, quotes, required headings and code stay exactly as they were. Every stage checks this.

## Install

```powershell
git clone https://github.com/hyowonbernabe/reap "$HOME\.claude\skills\reap"
```

On macOS or Linux the folder is `~/.claude/skills/reap`. Claude Code picks it up without a restart.

reap expects these skills next to it in `~/.claude/skills/`:

- `humanizer` from [blader/humanizer](https://github.com/blader/humanizer). Clone it into `~/.claude/skills/humanizer`.
- `clean-user-facing-text` and `remove-ai-marks` from [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover). Its README has an install script. `remove-ai-marks` also needs the repo's local service running (`make serve`, or `py service/scripts/server.py --host 127.0.0.1 --port 8765` on Windows). Without it, reap still scrubs plain text but not PDF or DOCX metadata.
- `storyscope-narrative-tells`, a short skill built from the StoryScope paper. If you don't have it, reap uses its own summary in `references/storyscope.md`.

If a skill is missing, reap tells you and uses a built-in summary for that stage.

## Usage

In Claude Code:

```
/reap essay.docx
```

That runs scrub and reap, then asks if you want a Turnitout pass. Other forms:

```
/reap scrub notes.md        # scrub only, safe any time
/reap repair essay.docx     # you're handing back Turnitout output
```

Run `/reap` when the piece is finished, not on every draft.

## The Turnitout step

This part is optional and manual. reap never touches Turnitout. It saves `essay.pre-turnitout.docx`, writes `essay.turnitout.txt` with only the body paragraphs (no cover page, tables, figures or references), and stops. You paste that into Turnitout and give the output back with `/reap repair`. reap then puts the paragraphs back in place, repairs them against the saved copy and checks every number and citation. The checklist is in [references/turnitout-repair.md](references/turnitout-repair.md).

## Limits

- No detector score is promised, for Turnitin, GPTZero or anything else. reap reports what it changed.
- It won't invent facts, sources, quotes or results. A sentence that needs a missing detail gets simpler, or you get asked.
- The StoryScope findings were measured on long fiction. For essays and papers they're a guide.
- Some schools and publishers have rules about tools like these. Check yours.

## Credits

- [blader/humanizer](https://github.com/blader/humanizer) (MIT) for the sentence-level pass.
- [guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) (MIT) for `clean-user-facing-text` and `remove-ai-marks`.
- StoryScope: Russell et al., "StoryScope: Investigating idiosyncrasies in AI fiction", [arXiv 2604.03136](https://arxiv.org/abs/2604.03136).

## License

[MIT](LICENSE)
