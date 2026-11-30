#!/usr/bin/env python3
"""Your Fridge's Worst Advice — one line of terrible advice.

The line (90 chars, one line):
    Keep your pizza in the vegetable drawer — the carrots will
    teach it discipline by morning.

Craft reasoning (winner-analysis rules 373/374/379/380/444):
- ONE TWIST ONLY (373): the carrots teach the pizza discipline.
  No second idea, no lecture after the punch.
- CONCRETE, NOT COSMIC (374): one thing (pizza), one place (the
  vegetable drawer), one agent (the carrots), one deadline
  (morning). The judge gets a scene, not an abstraction.
- NEVER EXPLAIN THE JOKE (379): no second sentence, no "because".
  The em-dash carries the reason; the punch word "morning" lands
  last (413).
- NO BORROWED CATCHPHRASE (380): nothing quoted, nothing memed.
- FRESH (judge criterion 5): not milk, not crumbs, not batteries,
  not wifi — and not the RULES.txt yogurt example either.
- FRIDGE VOICE (criterion 3): an imperative from the appliance
  itself, earnestly trying to help with storage.
"""

import os

LINE = "Keep your pizza in the vegetable drawer \u2014 the carrots will teach it discipline by morning."


def self_check(line: str) -> None:
    """Enforce the competition gate (1-280 chars, one line) plus the
    craft rules the line was built on."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, gate is 1-280"
    # One sentence only: at most one full stop, and it ends the line.
    assert line.count(".") <= 1 and line.endswith("."), "one sentence, punch last"
    assert line.endswith("morning."), "punch word (morning) must land last"
    # Exactly one em-dash: setup on one side, twist on the other.
    assert line.count("\u2014") == 1, "one em-dash separating setup from twist"
    # The twist verb must be there, and no word may explain the joke.
    assert "teach" in line, "twist verb (teach) must be present"
    for explain in ("because", "so that", "which means", "in other words"):
        assert explain not in line.lower(), f"explains the joke: {explain}"
    # Concrete scene present: the thing, the place, the teacher.
    for detail in ("pizza", "vegetable drawer", "carrots"):
        assert detail in line, f"missing concrete detail: {detail}"
    # Fresh: none of the worn gags the judge brief names.
    for worn in ("milk", "crumb", "batter", "wifi", "yogurt"):
        assert worn not in line.lower(), f"worn gag, do not use: {worn}"


def main() -> None:
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    self_check(LINE)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    # Re-read and re-verify what actually landed on disk.
    with open(out, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    self_check(written)
    print(written)


if __name__ == "__main__":
    main()
