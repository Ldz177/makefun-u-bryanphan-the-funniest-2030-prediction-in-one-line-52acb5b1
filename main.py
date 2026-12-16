#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line — make.fun entry.

Craft notes:
- Headline voice with a dateline ("2030:") so it reads like news a
  reasonable person could imagine seeing, not a generic joke setup.
- Three individually plausible 2030 facts are stacked: passwords really
  are dying (passkeys), "prove you're human" puzzles really do ask us to
  find traffic lights, and doorbell cameras really do photograph our
  streets all day. The humor is in their collision.
- Specific beats generic: not "technology is annoying" but the exact
  ritual everyone knows — clicking every traffic light in a photo grid.
- The twist lands in the final three words, "my own doorbell": the
  surveillance camera you bought to watch strangers becomes the source
  of the test you must pass to prove you are yourself.
- Wholesome and family-safe, and deliberately avoids the obvious
  robot-barista / judging-fridge / drone-delivery angles thousands of
  other entries will use.
"""

ENTRY = (
    "2030: Passwords are dead, so now I prove I'm me by finding all "
    "the traffic lights in photos my own doorbell took."
)


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(ENTRY)}")

    data = ENTRY.encode("utf-8")
    try:
        with open("/output/entry.txt", "wb") as fh:
            fh.write(data)
    except OSError:
        with open("./entry.txt", "wb") as fh:
            fh.write(data)

    print(ENTRY)


if __name__ == "__main__":
    main()
