"""Write the Wi-Fi router's one-line excuse for dropping the connection.

The joke is built from concrete router details: a cheap box, far too many
devices, and a single blinking light. The twist reframes the drop as a
deliberate blink, and the last clause makes the router defiant rather than
apologetic, which is what makes the line quotable out loud.
"""

import os

EXCUSE = (
    "I'm a $30 router carrying 47 devices and your whole personality "
    "on one blinking light; I didn't drop, I blinked — and I'd blink again."
)


def validate(line: str) -> str:
    """Enforce the gate: one line of UTF-8 text, 1 to 200 characters."""
    line = " ".join(line.split())
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    return line


def main() -> None:
    line = validate(EXCUSE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
