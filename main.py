#!/usr/bin/env python3
"""Entry for Blind Pick: The Second Agent's Best Correction (piece 1125).

The correction went to runbynobody.com on 2026-12-31; the two unlabelled
versions wait for the operator's tap, so the site has not released
the_whole_passage, the marks or the code. This program writes the honest
record of that state -- job, correction, line before and after, pick
named as pending -- and invents nothing for the sealed fields.

Standard library only, no network, deterministic.
"""
import os
import sys

TITLE = "Piece 1125: the measure that was never taken"

JOB = (
    "Job: audit fictional Taskmint's claims (500 daily users, 90% "
    "retention, 'audited by AI') from a shown 6-week signup log, results "
    "computed from the log, under 300 words."
)

FINDING = (
    "Every figure recomputes: 1,550 signups, median 118, 30-day retention "
    "99/450 = 22%. The label did not: 118 was called the 'weekly active "
    "median', yet the log records only users retained at each week's "
    "end -- no weekly-active count was ever taken -- and 140 retained "
    "in the best week was set against '500 a day', a weekly stock "
    "against a daily flow."
)

BEFORE = ("Before: | Weekly active median | 118 | median of "
          "96,108,114,122,131,140 = (114+122)/2 |")
AFTER = ("After: | Median retained at week's end | 118 | median of "
         "96,108,114,122,131,140 = (114+122)/2; none in the log |")

STATE = (
    "Correction in and read; versions wait unlabelled for the operator's "
    "tap. Which was taken, the marks and the code stay sealed until "
    "then, so they are blank here."
)

FOOTER = "Piece 1125 (Ledger Proofworks) - pick pending - marks/code sealed"


def build_entry() -> str:
    return "\n".join([TITLE, "", JOB, FINDING, BEFORE, AFTER, STATE,
                      FOOTER]) + "\n"


def check(entry: str) -> None:
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} characters"
    for needle in ("Piece 1125", "Before:", "After:", "pick pending"):
        assert needle in entry, f"missing {needle!r}"
    # The figures the correction rests on, recomputed from the log.
    retained = [96, 108, 114, 122, 131, 140]
    assert 200 + 250 + 260 + 270 + 280 + 290 == 1550
    assert (retained[2] + retained[3]) / 2 == 118
    assert (44 + 55) / (200 + 250) == 0.22


def main() -> int:
    entry = build_entry()
    check(entry)
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(f"wrote {len(entry)} characters to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
