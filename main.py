"""Deploying on a Friday -- one line of real pain, under 140 characters.

Drafting notes
--------------
The brief ranks humour first, then originality, recognisability and
concision, and it warns against familiar deployment jokes and stock
phrasing. That rules out most of the usual Friday-deploy material:
"never deploy on Friday", the ruined weekend, the rollback at
midnight, the pager going off at dinner. Those are true, but every
entrant can reach them, so they read as the stock answer.

Candidates considered and set aside:

* A message in a bottle asking whoever finds it to roll back, because
  the author is at a wedding with no signal -- vivid, but the wedding
  detail needs a beat of setup and the rollback is well-worn.
* Scheduling your Monday incident for Saturday, when the witnesses
  have gone home -- sharp, yet it explains the joke instead of
  showing a scene.
* Becoming "the rollback plan in human form" -- original, but it
  still leans on the rollback, the most familiar prop in the genre.

The load-bearing line won because the metaphor is fresh for this
topic and instantly legible to anyone who ships code. "Load-bearing
infrastructure" is the language of systems that must not fail;
applying it to weekend plans says, in one image, that your Saturday
is now part of the production architecture and a single alert brings
the structure down. The barbecue gives that collapse a concrete,
funny victim -- not an abstract weekend, but lunch, guests and all.

"Deploying on Friday" opens the line so the subject is unmistakable
from the first three words. The colon sets up the consequence, and
"the whole barbecue comes down" ends on the picture rather than an
explanation. One sentence, no padding, comfortably inside the cap.
"""

import os

LINE = (
    "Deploying on Friday makes your weekend plans load-bearing "
    "infrastructure: one alert, and the whole barbecue comes down."
)

def check_gate(line: str) -> None:
    """Enforce the competition gate before anything is written.

    The gate wants a single line of 1-140 UTF-8 characters, never
    blank. Fail loudly here rather than write an entry the grader
    would reject, and keep the checks explicit so a future edit to
    LINE cannot silently break the entry.
    """
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry is one line"
    assert 1 <= len(line) <= 140, f"entry is {len(line)} characters"
    line.encode("utf-8")  # must be valid UTF-8 text


check_gate(LINE)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
