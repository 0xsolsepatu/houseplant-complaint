"""Houseplant's One-Line Complaint entry.

Writes one deterministic text message to /output/entry.txt.
The line was chosen by pairwise mock judging against rival drafts:
a three-beat escalation (neglect, naming the dust, engagement) with
a petty final snub, so the week without water is felt in the joke
itself rather than explained around it.
"""

import os

LINE = (
    "No water for a week. I've named the dust. "
    "We're engaged. You're not invited."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
