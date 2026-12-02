<p align="center">
  <img src="assets/logo.png" alt="reap logo" width="160">
</p>

<h1 align="center">reap</h1>

<p align="center">Kill the AI in your writing. One command, every layer.</p>

<p align="center">
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code%20%C2%B7%20Codex%20%C2%B7%20OpenCode%20%C2%B7%20Cursor%20%C2%B7%20Gemini%20CLI-c8102e" alt="Works with Claude Code, Codex, OpenCode, Cursor, Gemini CLI">
  <img src="https://img.shields.io/badge/license-MIT-555" alt="MIT license">
</p>

AI text gives itself away on three levels. Hidden characters and file metadata mark it before anyone reads a word. Stock phrases and rhythms mark it sentence by sentence. And underneath both, the structure gives it away: the tidy argument, the explained lesson, the ending that wraps everything up. Most tools fix one of these. reap goes after all three.

It does this by running the best skills already out there, in the order that works, and checking every step. Point it at a finished essay, report or post and it hands back writing that reads like you wrote it, with every number, citation and quote exactly where you left it.

reap is built to get past Turnitin, GPTZero, Originality.ai and the other popular AI detectors. It goes after the hidden marks, the word patterns and the structure that those tools look for.

## How it works

1. **Setup.** reap checks for the skills it uses and installs any you don't have.
2. **Scrub.** Strips zero-width characters, hidden marks, smart punctuation and AI metadata from the text and from the DOCX or PDF. Runs on every file, every time.
3. **Reap.** [humanizer](https://github.com/blader/humanizer) rewrites the word-level tells. Then a StoryScope pass rebuilds the structural ones that humanizers leave behind. This runs once, on the finished piece, so the meaning stays put.
4. **Harvest.** Want a Turnitout pass on top? reap exports a clean, paragraph-only `.txt` for you to run through it.
5. **Repair.** Hand the Turnitout output back and reap fixes its damage: filler phrases, lowercased names, broken citations, renamed headings, swapped metrics. Its good word choices stay.
6. **Verify.** A fresh agent with no context reads the result against your original and flags any drift. reap fixes it, scrubs once more and rebuilds your PDF or DOCX.

## Install

With the [Skills CLI](https://skills.sh), for every agent you use:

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

That's the whole install. The first time you run reap, it pulls in the skills it builds on.

## Usage

```
/reap essay.docx
```

In Codex, use `$reap essay.docx`. In any other agent, just ask it to reap the file.

```
/reap scrub notes.md        # scrub only, safe to run any time
/reap repair essay.docx     # hand back the Turnitout output
```

Run it once the piece is done. reap does its best work on finished writing.

## Built on

reap stands on these projects and installs them for you:

- [humanizer](https://github.com/blader/humanizer) by blader. The sentence-level rewrite, built on Wikipedia's guide to spotting AI writing. MIT.
- [watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) by Guillaume Meyer. Its `clean-user-facing-text` and `remove-ai-marks` skills power the scrub. MIT.
- [StoryScope](https://arxiv.org/abs/2604.03136) by Russell et al. The research behind the structural pass: it showed that narrative features alone separate human from AI writing at 93% macro-F1, and that word-level edits barely move that number. reap ships a skill built from its findings.

## License

[MIT](LICENSE)
