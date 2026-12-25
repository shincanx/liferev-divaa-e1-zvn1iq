#!/usr/bin/env python3
"""Sequel Nobody Requested: a one-line review of my own life in 2026.

Craft notes, written before the final wording was locked:

The review frame comes first. Calling the year a sequel lets the
line borrow the language of film criticism without explaining the
metaphor, because every reader already knows the disappointment of
a follow-up that repeats the original with a bigger budget for
inconvenience. Nobody requested it sharpens the self-roast: even
the audience of one would have cancelled the subscription.

Same couch is the concrete anchor. A couch is where a year actually
happens in 2026, not on a mountain or in a boardroom, and its
stillness makes the passage of twelve months feel both true and
slightly embarrassing. The joke needs that furniture, because the
hero has visibly not travelled anywhere worth filming.

New passwords is the escalation, and it is deliberately small.
Instead of a new city, a new love, or a new calling, the only
visible production change is credential rotation. That bathos is
the specific 2026 texture: life admin now arrives as security
prompts, reset links, and codes that expire while you look for
your phone. The plural passwords suggests it kept happening.

The punchline turns on two-factor authentication, a phrase that
sounds technical until it is attached to feeling alive. Needing a
second proof of identity just to register an emotion makes the
hero sound locked out of his own account, which is the emotional
truth under the gag. Alive is the last word on purpose, so the
line ends on the stakes rather than on the gadget.

Rhythm read aloud matters here. The colon after requested gives a
critic's pause, the two short beats of couch and passwords set a
list the ear expects to grow grander, and then the longer final
clause refuses to hurry. That delay lets authentication land as
the absurd requirement, and alive closes in one clean breath.

Nothing in the line punches at anyone else. The couch, the
passwords, and the locked-out hero all belong to the writer, so
the goodwill stays intact while the specificity does the work.
"""

import os

# Revision after the first local run: requested replaces asked for,
# because requested sounds like a studio decision nobody made, and
# now needs puts the lockout in the present tense of 2026. Those
# two changes also stretch the opening beat so the couch lands
# after a fuller pause, and they bring the line to its final form.
ENTRY_TEXT = (
    "A sequel nobody requested: same couch, new passwords, and a "
    "hero who now needs two-factor authentication to feel alive."
)


def main() -> None:
    """Write the one-line review to the grader's output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
