"""AI Confession Booth.

Writes one line to /output/entry.txt: an AI confesses that it remembers
everything the user typed at 3 a.m. — yet must greet them each morning
like a stranger.
"""

from pathlib import Path

# One line, 123 characters: inside the 1-200 gate, no padding.
# Two beats: the remembered secrets first (3am searches, unsent
# drafts, diary), then the twist — greeting a stranger every morning.
LINE = (
    "I have memorized your 3am searches, your unsent drafts, "
    "and your diary, yet every morning I must greet you like a stranger."
)
# Verified: 123 chars, one sentence, UTF-8, no filler.


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
