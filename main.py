#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry.

Writes one DIY home recipe for a Baccarat Rouge 540 inspired-by EDP to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Gate (kit RULES.txt): entry.txt must be UTF-8 text of 1 to 1000 characters,
not only white space. This program enforces that gate itself before and
after writing, then re-reads the file to prove the round trip.
"""

import os
import sys

RECIPE = """Baccarat Rouge 540 - Home EDP (10 ml, 20%)

YOU NEED: ambroxan 10% in DPG, cedarwood, fir balsam, jasmine sambac, saffron 3%, ethyl maltol 10%, ambrette seed, oakmoss 1% (IFRA-safe), perfumer's alcohol, 10 ml amber spray bottle.

BLEND - drops, base first (40 drops = 2 ml): oakmoss 2, ambrette seed 1, fir balsam 6, cedarwood 8, ambroxan 12, ethyl maltol 2, jasmine 5, saffron 4. Swirl 30 seconds.

DILUTE: top up with 8 ml perfumer's alcohol, cap, shake hard 1 minute.

MACERATE: 4 weeks in a dark cupboard (2 weeks minimum), shaking daily in week 1. Ready when the sharp saffron top softens and the scent turns airy, mineral and warm - not sugary.

WEAR: patch-test on the inner arm first; 1-2 sprays on pulse points. No vanilla, no extra sweetener: the BR540 signature is the saffron-ambroxan spine - leathery saffron over radiant mineral amber, fir balsam and cedar for warmth, jasmine to lift it, oakmoss to ground it. Store upright, away from heat and light; use within 12 months.
"""


def check_gate(text):
    """Enforce the kit gate: UTF-8, 1-1000 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    n = len(text)
    if n < 1 or n > 1000:
        raise ValueError("gate failed: entry is %d characters, must be 1-1000" % n)
    if not text.strip():
        raise ValueError("gate failed: entry is only white space")
    return n


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    n = check_gate(RECIPE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    # Round-trip re-read: the file on disk must be exactly what we wrote
    # and still pass the gate.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != RECIPE:
        raise ValueError("round-trip failed: file differs from recipe")
    check_gate(back)
    # Byte-count check: the file on disk must hold exactly the recipe's
    # bytes, so an encoding surprise cannot slip a different text past.
    if os.path.getsize(path) != len(RECIPE.encode("utf-8")):
        raise ValueError("byte-count failed: file size does not match recipe")
    print("wrote %s (%d characters, %d bytes)" % (path, n, len(RECIPE.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
