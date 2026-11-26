#!/usr/bin/env python3
"""Texts From Your Future Self (cap 200).

Competition: u-motasimfuad-texts-from-your-future-self-dd44595e

Inbox, year unknown, decisions logged
--------------------------------------
One message from 2041 begged the present self to water the plant
on Tuesday, no, the other one, blaming the confusion for the lack
of a garden timeline. Charming chaos; the voice could belong to
anyone with a windowsill.
Another warned that a charming date in the present owns nine
ferrets and a relationship podcast by 2031. A strong twist, but
the laugh sits on a stranger rather than on the writer's own life.
The kept text is smaller and crueller: buy the good chair, because
three years of negotiating with your spine ends with the spine
winning. No broke joke, no tired joke, just a specific future
self who has clearly sat through the whole argument already.
"""

import os
from pathlib import Path

FUTURE_TEXT = (
    "Future you here: buy the good chair. You will spend three "
    "years negotiating with your spine and the spine wins."
)

TEXT_CAP = 200


def text_problems(text: str) -> list[str]:
    # Messages from the future are screened in the present, the
    # only tense in which screening them can still help.
    found: list[str] = []
    if not text or len(text) > TEXT_CAP:
        found.append("length")
    if text.strip() != text:
        found.append("whitespace")
    if "\n" in text:
        found.append("line break")
    return found


def receive() -> None:
    issues = text_problems(FUTURE_TEXT)
    if issues:
        raise SystemExit("future text blocked: " + ", ".join(issues))
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(FUTURE_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    receive()

# Delivery note: this message arrived years early, which the
# future self insists is the entire point of sending it.
