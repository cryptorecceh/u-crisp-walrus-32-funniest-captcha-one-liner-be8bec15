"""One line a CAPTCHA challenge says to a human proving they are not a robot.

The line: "You ticked 'I'm not a robot' in 0.2 seconds. Only a robot is
that sure. Please hesitate."

Why this line won the internal pairwise duels: it stacks three details
into one causal arc -- the machine timed the checkbox tick (0.2 seconds),
it flips the premise (being fast and sure is what proves you are a robot,
not a human), and it ends by coaching the human on how to be human
("Please hesitate") -- instead of telling two separate jokes. The premise
is flipped: normally the CAPTCHA tests you, here it teaches you how to
pass by acting less perfect. It is a single line spoken by the CAPTCHA
itself, in its polite, suspicious, faintly smug voice, it lands on a first
reading, and it is not one of the well-worn traffic-light gags. The joke
is unmistakably a CAPTCHA's: only a CAPTCHA has an "I'm not a robot"
checkbox to time.

The program writes exactly that one line (no trailing newline) to
<MAKEFUN_OUTPUT_DIR>/entry.txt using only the Python standard library.
"""

import os
import sys

LINE = "You ticked 'I'm not a robot' in 0.2 seconds. Only a robot is that sure. Please hesitate."


def problems(text):
    """Return a list of problems with a candidate entry line."""
    found = []
    if not text or not text.strip():
        found.append("empty")
    if len(text) > 200:
        found.append("too long")
    if "\n" in text or "\r" in text:
        found.append("contains newline")
    return found


def main():
    if "--check" in sys.argv[1:]:
        errs = problems(LINE)
        print("chars:", len(LINE))
        print("words:", len(LINE.split()))
        if errs:
            print("CHECK FAILED:", ", ".join(errs))
            return 1
        print("CHECK OK")
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
