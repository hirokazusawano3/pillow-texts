"""Your Pillow Texts You at Midnight — entry program.

Writes the pillow's midnight text to /output/entry.txt (and prints it).
The line is the pillow speaking in first person: it watched the drool,
heard the mumbled negotiation for five more minutes, got flipped to the
cold side, and signs off by reframing itself as the night shift rather
than bedding. It ends with a period, as the brief requires.
"""

import os

ENTRY = "You drooled through 3 REM cycles, whispered 'five more minutes, Mom,' then flipped me cold-side up — I'm not a pillow, I'm the night shift."


def _self_check():
    # Construction notes: the line was built backwards from the sign-off.
    # First the reframe ("I'm not a pillow, I'm the night shift") was fixed
    # as the punchline, then three witnessed details were stacked in front
    # of it — drool timed in REM cycles for the absurdly exact number, the
    # mumbled "five more minutes, Mom" as the second quoted voice, and the
    # cold-side flip as the physical beat right before the turn. The whole
    # line stays one sentence so the pillow sounds like it typed it in one
    # irritated breath, and it must end with a period to pass the gate.
    assert ENTRY.endswith(".")
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140


def main():
    _self_check()
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
