#!/usr/bin/env python3
"""The Fridge Texts at 3am: one line from the fridge. v2.

Gate: program writes /output/entry.txt, UTF-8, 1-160 chars,
not only whitespace.

Round 1 ranked v1 3228 of 4697 (win rate 446390). v1 read
"3:02 AM. You've checked four times tonight. Nothing new
has appeared, and the cake is not growing back." Diagnosis:
the timestamp and the explanatory middle sentence spent the
opening on setup, so the laugh arrived third, flattened.
The board around v1 was full of single-image fridge jokes
(cheese by the handful, leftover rice), so v2 keeps the
repeat-check scene but changes the voice and the punch.

Judge criteria, in order:
1. A text message from the fridge to its owner at 3am.
2. Funny: a real laugh, not a polite smile.
3. Relatable: the reader recognises their own kitchen.
4. Fresh: a surprise angle, not the obvious one.
5. Tight: lands in a few words without explaining itself.

v2 design: write it as an actual text. Lowercase, a "hey",
the fridge introducing itself like a contact the owner
forgot they had (1). "4th visit tonight" is the relatable
sting, now in four words (3, 5). The fresh angle is the
gaming word "respawned": the owner is treating the fridge
like a game world where loot regenerates, and the fridge
deadpans that the mechanic does not exist here (4, 2).
"the cake is still dead" keeps v1's best image but as a
flat obituary, funnier than "not growing back". The closer
"go to sleep" is the fridge caring, which no complainer
fridge does, and it lands the 3am hour without a timestamp
(1, 2). Every sentence earns its place; nothing explains
the joke after it lands (5).

Alternatives benched:
- "3:02 AM. Check #4 tonight: food doesn't respawn. The
  cake is still gone, and the cheese is still just cheese."
  Two laughs, but the cheese beat is the board's most
  crowded image and the timestamp repeats v1's flat open.
- "You've opened me four times since midnight. The cake
  situation has not improved." Clean, but "situation has
  not improved" is a polite smile, not a laugh (2).
"""
import os

ENTRY = (
    "hey. it's me, your fridge. 4th visit tonight \u2014 nothing "
    "respawned. the cake is still dead. go to sleep."
)


def main():
    # Gate self-check: fail loudly here rather than silently
    # shipping an invalid entry (1-160 chars, one line).
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
