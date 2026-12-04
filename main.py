"""One-sentence office joke entry.

Writes a single original office-life joke (one sentence, under
200 characters) to /output/entry.txt. Deterministic, no network,
no reads outside this repository.
"""

import os

JOKE = (
    'My badge stopped working on Friday, and security let me in anyway '
    'because, quote, "you look like you work here," which is the first '
    'performance review I have ever passed.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
