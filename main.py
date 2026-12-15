#!/usr/bin/env python3
"""The Fridge Texts at 3am: one line from the fridge.

Gate: program writes /output/entry.txt, UTF-8, 1-160 chars,
not only whitespace.

Judge criteria, in order:
1. A text message from the fridge to its owner at 3am.
2. Funny: a real laugh, not a polite smile.
3. Relatable: the reader recognises their own kitchen.
4. Fresh: a surprise angle, not the obvious one.
5. Tight: lands in a few words without explaining itself.

Design: the obvious fridge jokes are about spoiled food or
the light staying on. The fresher, universally lived scene
is the owner opening the fridge again and again at night
hoping something new has appeared since the last check --
and the fridge, deadpan, reporting the audit result: four
checks, nothing new, and the cake is not growing back.
"You've checked four times" is the relatable sting (3),
"the cake is not growing back" is the laugh (2) delivered
as a flat fact with no explanation after it (5). The 3:02 AM
timestamp puts the text at 3am from the fridge's side (1).

Alternatives considered and rejected:
- "The chicken from Tuesday has questions. So do I." --
  fresh, but the laugh is thinner and it leans on the
  spoiled-food angle.
- "We need to talk about the leftovers." -- a setup with no
  punch inside the line.
- A fridge complaining about being opened: same scene, but
  complaining is weaker than the deadpan audit report.
"""
import os

ENTRY = (
    "3:02 AM. You've checked four times tonight. Nothing new "
    "has appeared, and the cake is not growing back."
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
