"""Office joke entry: one sentence, one file, no surprises.

The program has a single job — put one original office-life joke,
exactly one sentence and under 200 characters, into /output/entry.txt
so the judge can read it. Nothing is fetched from the network,
nothing is read from disk, and the output is identical on every run.
"""

from pathlib import Path

ENTRY_PATH = Path("/output/entry.txt")

# The joke itself: one original office-life sentence, 170 characters.
# Keep this string byte-exact — any change alters the entry's hash.
JOKE = (
    "My badge stopped working on Friday, and security let me in anyway "
    'because, quote, "you look like you work here," which is the first '
    "performance review I have ever passed."
)


def write_entry() -> None:
    """Create /output if needed, then write the joke with no newline."""
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
