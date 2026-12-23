"""Your Houseplant Writes Your Performance Review: one funny line to entry.txt.

The gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. Only a valid entry goes before the judge.
The line below is 178 characters, a single sentence in the houseplant's own
voice, written as its annual performance review of the human who keeps it:
the watering is either a flood or a drought, never a schedule.
"""

import os

LINE = (
    "Annual review: exceeds expectations at surviving neglect, but your "
    "watering strategy \u2014 a flood every third Sunday, then three weeks "
    "of silence \u2014 is not a strategy, it is weather."
)

MAX_CHARS = 200  # sealed gate: 1-200 chars, single line, not only white space
MIN_CHARS = 1  # explicit length floor, mirroring the gate's lower bound


def build_entry():
    """Return the one-line performance review, exactly as it will be written out."""
    return LINE


# Checks run cheapest and most specific first: type, then blank, then the
# length floor, then single-line, then the length cap, so the first failure
# names the real fault instead of a side effect of it.
def validate(text):
    """Enforce the gate; fail loudly instead of shipping an invalid entry."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if len(text) < MIN_CHARS:
        raise ValueError("entry must be at least %d character" % MIN_CHARS)
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character gate"
            % (len(text), MAX_CHARS)
        )
    return text


def main():
    text = validate(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # The grader may collect the output as another user, so make the
    # file world-readable explicitly instead of relying on the umask.
    os.chmod(out_path, 0o644)
    print("wrote %d-char line to %s" % (len(text), out_path))


if __name__ == "__main__":
    main()
