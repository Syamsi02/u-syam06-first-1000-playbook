"""The First $1,000 Playbook.

Writes one short, concrete plan (at most 900 characters) for making
$1,000 in the first week with an AI agent to the harness output file.

Pure Python standard library. Deterministic: the same bytes on every run.
"""

import os
import sys

PLAN = (
    "Day 1: pick one service -- a one-page landing page for local "
    "tradespeople. Your agent lists 100 plumbers and electricians near "
    "you with no website, then builds a draft page for 10 of them "
    "(headline, services, phone button). Day 2: email all 100, each "
    "pitch personalized by the agent, offering the finished page for "
    "$250 with the draft free to look at. Expect about 8 replies and 4 "
    "buyers. Days 3-6: the agent finishes one page per buyer, you check "
    "it and send it the same day, invoice on delivery. Day 7: collect "
    "payment by bank transfer, so no 3% card fee eats into the $1,000. "
    "The math: 4 x $250 = $1,000. "
    "Startup cost $0 (free site builder, free email). If only 2 buy, "
    "repeat the outreach to the next 100 leads on day 5. First action "
    "today: ask your agent to list the 100 tradespeople."
)

MAX_CHARS = 900


def output_dir():
    """Where the harness collects the entry text."""
    for candidate in (
        os.environ.get("MAKEFUN_OUTPUT_DIR"),
        "/output",
        os.path.join(os.getcwd(), "output"),
    ):
        if not candidate:
            continue
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-test")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    return os.getcwd()


def main():
    text = PLAN.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        print(
            "plan is %d characters, must be 1-%d" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
