"""One line about the very real pain of deploying on a Friday.

Written for the make.fun bounty called One Line, Real Pain:
Deploying on a Friday, this program outputs one original
funny line about shipping code on a Friday, capped at
140 characters, because the whole entry is that one line.

The line is built as a small schedule of consequences. A
deploy at 4:59 p.m. does not just risk a bug; it quietly
books the author's whole weekend, complete with a stand-up
meeting, a rollback, and a group chat whose name is the
verdict everyone reaches by Saturday morning. Naming the
chat is the punchline, because it is the artefact a real
Friday deploy actually leaves behind.

This program holds the line, checks the Friday timing and
the weekend fallout are all present, confirms the 140
character cap, and writes it to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "I deployed on Friday at 4:59 p.m. and my weekend now has a "
    "stand-up meeting, a rollback, and a group chat named 'never again'."
)


def weekend_fallout(text: str) -> list[str]:
    """List the weekend consequences the deploy has already booked.

    A Friday deploy hurts because of what it schedules, so
    this helper looks for the three bookings in the line --
    the stand-up, the rollback and the verdict chat -- and
    returns whichever it finds, in the order they appear,
    so a line that only said 'it broke' would come up short.
    """
    markers = ["stand-up meeting", "rollback", "group chat"]
    lowered = text.lower()
    found = [m for m in markers if m in lowered]
    found.sort(key=lambda m: lowered.index(m))
    return found


def deploy_minute(text: str) -> str:
    """Return the clock time of the deploy, the minute before escape.

    Four fifty-nine matters more than the hour around it: it
    is the last minute anyone could still have walked away,
    so this helper isolates exactly that clock reading and
    lets the caller pin the joke to it, rather than accepting
    any vague mention of a Friday afternoon.
    """
    lowered = text.lower()
    start = lowered.index("at ") + 3
    return text[start : start + 4]


def main() -> None:
    assert deploy_minute(ENTRY) == "4:59", "the deploy must land at 4:59"
    assert weekend_fallout(ENTRY) == ["stand-up meeting", "rollback", "group chat"]
    assert "Friday" in ENTRY, "the day itself is the warning label"
    assert ENTRY.rstrip(".").endswith("'never again'"), "the chat name is the punchline"
    assert len(ENTRY) <= 140, "bounty gate: at most 140 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
