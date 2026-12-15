"""One Line, Real Pain: Deploying on a Friday.

Writes one line, at most 140 characters, to entry.txt in the output
directory: the Friday-deploy joke.

Craft, from this bounty's judge brief (humor first, then originality,
recognisability and concision; a familiar deployment joke or stock
phrasing loses) and the pattern of strong one-line entries in similar
dev-humor bounties, whose visible leaderboard titles favour a concrete
incident and a closing reversal over a generic complaint: the deploy is
timed at 4:58, five minutes later Rollback has a specific click count,
and the twist reframes the emergency button as the best feature, missing
from the release notes. No stock "never deploy on Friday" moral.
"""

import os
from pathlib import Path

MAX_CHARS = 140

ENTRY = (
    "I deployed Friday at 4:58; by 5:03 Rollback had 214 clicks, "
    "and my manager asked why our best feature wasn't in the release notes."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    # Concision, per the brief: the joke lands inside one short sentence.
    if len(entry.split()) > 28:
        raise ValueError("entry must stay tight")
    # Recognisable at once: a Friday deploy at a concrete clock time.
    for detail in ("deployed Friday at 4:58", "by 5:03", "214 clicks"):
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    # The incident, not a stock moral: Rollback is the thing people used.
    if "Rollback had 214 clicks" not in entry:
        raise ValueError("entry must keep the rollback incident")
    # The reversal lands last: the emergency button becomes the feature.
    if not entry.endswith("wasn't in the release notes."):
        raise ValueError("entry must end on the release-notes twist")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

