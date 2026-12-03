"""One Sentence, One Unpopular Truth - make.fun entry.

Writes a single brutally honest line about everyday life to
/output/entry.txt.

Drafting notes (candidates scored against the judge brief's five
criteria, most important first: one-sentence truth, rings true
instantly, says what people rarely admit, tight plain wording,
fresh):
- "Most people check their phone not because something happened, but
  because nothing did." (86 chars) Fresh and true, but the
  not-because/but-because construction spends words explaining
  itself, and phone addiction is a truth people already admit.
- "Nobody checks the news to stay informed; they check it to confirm
  what they already believe." (92 chars) A real unpopular truth,
  but the echo-chamber idea is well worn and the line is long.
- "Everyone says they'd help a stranger, until it costs them a
  parking spot." (73 chars) Concrete and funny, but the sting is
  a joke about selfishness rather than a truth people half know.
- "Your 'busy' is mostly notifications you chose to receive."
  (57 chars) Short and sharp, but it reads as an observation
  about habits, not a truth people refuse to admit.
- Chosen: "Nobody wants advice; they want someone to agree the
  other person was wrong." (75 chars, 13 words) It wins on the
  brief's third criterion, the one the judge weighs after instant
  recognition: it names the unflattering thing people almost never
  say out loud, that most requests for advice are requests for
  validation. Plain words, one sentence, no explaining, and the
  hardest word, "wrong", lands last.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# One sentence, one unpopular truth. The semicolon keeps it a single
# sentence; the period closes it like a sentence, not a text fragment.
LINE = "Nobody wants advice; they want someone to agree the other person was wrong."


def validate(line: str) -> None:
    """Guard the gates the judge checks before anything is written."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a period")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
