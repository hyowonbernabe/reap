"""Fallback scrub check for reap, used when the watermarks-remover tools are not around.

Lists invisible format characters (Unicode category Cf), no-break spaces,
em/en dashes and curly quotes, with line and column.
--strip removes only the Cf characters and writes the file back; it changes
nothing else, so it is safe to run as often as you like.
Exit code 1 means something was found.

    py scrub_check.py FILE [FILE ...] [--strip]
    py scrub_check.py --selftest
"""
import sys
import unicodedata

FLAG = {
    "\u00a0": "no-break space", "\u202f": "narrow no-break space", "\u2007": "figure space",
    "\u2014": "em dash", "\u2013": "en dash",
    "\u2018": "curly quote", "\u2019": "curly quote", "\u201c": "curly quote", "\u201d": "curly quote",
}


def findings(text):
    out = []
    for ln, line in enumerate(text.splitlines(), 1):
        for col, ch in enumerate(line, 1):
            if unicodedata.category(ch) == "Cf":
                out.append((ln, col, f"U+{ord(ch):04X}", unicodedata.name(ch, "format character")))
            elif ch in FLAG:
                out.append((ln, col, f"U+{ord(ch):04X}", FLAG[ch]))
    return out


def strip_invisible(text):
    return "".join(ch for ch in text if unicodedata.category(ch) != "Cf")


def main(args):
    if args == ["--selftest"]:
        t = "a\u200bb \u2014 \u201cq\u201d\u00a0x\ufeff"
        assert len(findings(t)) == 6, findings(t)
        assert strip_invisible(t) == "ab \u2014 \u201cq\u201d\u00a0x"
        print("selftest ok")
        return 0
    strip = "--strip" in args
    found = False
    for path in [a for a in args if a != "--strip"]:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        hits = findings(text)
        for ln, col, cp, name in hits:
            print(f"{path}:{ln}:{col} {cp} {name}")
        found = found or bool(hits)
        if strip:
            clean = strip_invisible(text)
            if clean != text:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(clean)
                print(f"{path}: removed {len(text) - len(clean)} invisible characters")
    if not found:
        print("clean")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
