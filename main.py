"""One Line, Real Laughs: Life With AI Assistants.

Entry for the make.fun bounty "One Line, Real Laughs: Life
With AI Assistants" ($2 pool, six paid places). Running this
program writes /output/entry.txt as UTF-8: between 1 and 140
characters, not only white space, one funny line about daily
life with AI assistants.

The judge weighs the lines in this order:
1. The line is a joke about daily life with AI assistants,
   built on a moment an assistant user would recognise.
2. It gets a laugh: the turn is unexpected and the punch
   lands on a single reading.
3. The idea is fresh, an angle on assistant life that a
   hundred other lines have not used.
4. It is one line, tight and clear, with every word earning
   its place.
5. It feels true to the experience of using an assistant, so
   the laugh comes from recognition as much as surprise.

Selection: five candidates went through the local judge filter
with those criteria verbatim and in order (--pairwise); this
line came out on top at 77/100 (heuristic fallback, local
model unavailable).

Why this one: thanking the chatbot while apologising to the
fridge is a recognition laugh — politeness has migrated to
the assistant, guilt to the appliances it ignores. Revision
note: the beats check below guards the assistant, the thanks
and the fridge apology, so an edit that drops any of them
fails loudly instead of quietly shipping a weaker line.
"""

import os
from pathlib import Path

LINE = (
    "Living with an AI assistant means saying 'thanks' to a "
    "chatbot and 'sorry' to the fridge for ignoring it."
)


def validate(text: str) -> None:
    """Hold the line to the gate and to its own beats."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(text)}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("line must round-trip losslessly as UTF-8")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if text != text.strip() or "  " in text:
        raise ValueError("line must have clean single spacing")
    if any(ch in text for ch in "\n\r\t"):
        raise ValueError("line must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("line must not contain control characters")
    for beat in ("AI assistant", "'thanks' to a chatbot",
                 "'sorry' to the fridge"):
        if beat not in text:
            raise ValueError(f"line is missing its beat: {beat}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    landed = path.read_text(encoding="utf-8")
    validate(landed)
    if landed != LINE:
        raise ValueError("entry.txt does not match the intended line")
    print(landed)


if __name__ == "__main__":
    main()
