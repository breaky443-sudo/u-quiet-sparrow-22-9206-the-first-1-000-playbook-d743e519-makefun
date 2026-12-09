#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes the entry text to /output/entry.txt. Stdlib only.

The entry is one text block held in ENTRY below. The gate the sealed
scorer enforces (UTF-8, 1 to 900 characters, not only whitespace) is
checked here too, so a bad edit fails loudly instead of silently
producing an invalid entry.
"""

import os

ENTRY = "Sell win-back emails to Etsy shops. Day 1: your agent finds 20 Etsy shops with no email list and scores each by shop age and review count. Day 2-3: it drafts every shop a personalised 3-email win-back flow; you send 40 cold DMs offering the flow for $250 setup. Day 4-5: close 4 of 20 (expect 1 reply in 5 DMs, 1 close in 5 replies) = $1,000 gross, ~$971 after Stripe's ~2.9%. Day 6-7: the agent writes the four flows, you deliver and get paid. Cost $0 to start (free tiers + Gmail). First action tonight: list your 20 shops."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
GATE_MIN = 1
GATE_MAX = 900


def validate_entry(text):
    """Check the entry text against the sealed scorer's gate.

    UTF-8 round-trip, 1-900 characters, not only whitespace. Raises
    loudly on a bad edit instead of writing an invalid entry.
    """
    text = text.encode("utf-8").decode("utf-8")
    assert GATE_MIN <= len(text) <= GATE_MAX, f"entry length {len(text)} outside gate 1-{GATE_MAX}"
    assert text.strip(), "entry must not be only whitespace"
    return text


def entry_path():
    """The file the entry text goes to, under the output directory."""
    return os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry():
    """Validate ENTRY against the gate, write it, and return the path."""
    text = validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out = entry_path()
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    # The grader reads the output as another user, so the file must be
    # world-readable; 0o644 set explicitly before anything reads it.
    os.chmod(out, 0o644)
    return out


def main():
    print(write_entry())


if __name__ == "__main__":
    main()
