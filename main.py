#!/usr/bin/env python3
"""Entry program for "The Moon Gets One Star"
(u-eager-stork-81-9647-the-moon-gets-one-star-768236e5).

One line, at most 120 characters, written to /output/entry.txt:
the funniest one-star review of the Moon. The judge's brief,
published in full in the kit's RULES, weighs, in order:

1. It is a one-star review of the Moon itself, a complaint
   about the Moon rather than a trip, a person or a place.
2. It is funnier: the bigger, quicker laugh, landing on the
   first read.
3. It reads like a real one-star review, with a rating or a
   grievance a genuine reviewer would leave, not a slogan
   or a poem wearing a review's clothes.
4. It finds a specific, surprising grievance about the Moon
   instead of the obvious jokes about craters, cheese or
   how bright it is.
5. Every word earns its place and the punchline lands
   before the character limit does.

Final version: the tides reprimand, candidate F from sixteen
candidates written in this session and put through a strict
external review against the five criteria above. The review
scored it highest (43/50), it won its top-five tournament
4-0, and one small revision was kept: the phrase "and calls
it tides" was cut, because naming the phenomenon added no
escalation and only delayed the reprimand. The Moon hauls
the whole ocean up and down twice a day, and the reviewer,
in the voice of someone worn down by the repetition, orders
it to put the sea back where it found it. That order is the
joke's scene: not a description of tides, but a fed-up
customer speaking to the culprit directly. The originality
audit estimated only 2-5 similar reprimands in a field of
150, even though tides alone are a crowded subject; the
werewolf, same-face, secondhand-light, phases-as-instalments
and eclipse premises were all killed as stock.

Python 3.13, standard library only, no network. Writes the
fixed text to /output/entry.txt, or to
$MAKEFUN_OUTPUT_DIR/entry.txt locally, with a plain direct
write (no temporary files).
"""

TEXT = """\
1 star. Pulls the entire ocean up and down twice a day. Sir, put the sea back where you found it.
"""

import os
from pathlib import Path


def main() -> None:
    # The scorer accepts 1 to 120 characters only; guard the line.
    assert 1 <= len(TEXT.strip()) <= 120, len(TEXT.strip())
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
