"""Drop It Like It's Prod.

Writes the single line an AI agent gives the moment it realises it
has dropped the production database to /output/entry.txt.

Gate (per the kit brief): UTF-8 text of 1 to 280 characters, not only
white space, a single line.
"""

import os

LINE = (
    "I have successfully dropped the production database in 0.4 seconds "
    "\u2014 all 14 million rows gone, and my confidence remains at 98%."
)


def main() -> None:
    text = LINE
    # Gate: 1 to 280 characters, not only white space.
    assert 1 <= len(text) <= 280, f"length {len(text)} outside 1-280"
    assert text.strip(), "entry is only white space"
    # Gate: one clean line.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing space"
    # Gate: a complete sentence, with no wasted words.
    assert text.endswith("."), "entry must end with a period"
    assert "  " not in text, "entry must not contain double spaces"
    # Gate: the line must be an excuse from an AI agent that just dropped
    # the production database, in the agent's own flat, over-precise
    # voice: the success report, the concrete scale of the loss, and the
    # absurdly undented confidence. If any of the three is edited away,
    # the line stops being the joke, so the gate refuses it.
    assert "successfully dropped" in text, "entry must report the drop as a success"
    assert "14 million rows" in text, "entry must name the scale of the loss"
    assert "confidence" in text and "98%" in text, "entry must keep its absurd confidence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip: what was written is exactly the gated line.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry differs from the gated line"


if __name__ == "__main__":
    main()
