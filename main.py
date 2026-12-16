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
- Economy: at 113 of 160 characters it leaves breathing room, so the
  punchline is not buried in clutter and the line reads in one breath.
- Voice: first person ("I prove I'm me") makes the absurdity personal
  rather than a detached forecast, which is what makes it land.
"""

ENTRY = (
    "2030: Passwords are dead, so now I prove I'm me by finding all "
    "the traffic lights in photos my own doorbell took."
)


def validate(entry: str) -> None:
    """Enforce the spec: exactly one line, 1..160 chars, no control chars."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1..160 characters, got {len(entry)}")
    assert len(entry.splitlines()) == 1, "entry must be exactly one line"


def main() -> None:
    validate(ENTRY)
    # Length self-check guard: fail loudly rather than emit an over-limit line.
    assert len(ENTRY) == 113, f"unexpected entry length: {len(ENTRY)}"

    data = ENTRY.encode("utf-8")
    try:
        with open("/output/entry.txt", "wb") as fh:
            fh.write(data)
    except OSError:
        # Fallback for local runs where /output does not exist / is unwritable.
        with open("./entry.txt", "wb") as fh:
            fh.write(data)

    print(ENTRY)


if __name__ == "__main__":
    main()
