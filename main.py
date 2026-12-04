"""Bitcoin Price Call: one number, one case.

Writes a single forecast of at most 280 characters to /output/entry.txt.
The call is the midpoint of the quantum-panic flush, capped by the floor
Bitcoin lost, with the realized-price reclaim as the squeeze trigger.
"""

import os

# Midpoint check: (60177 + 50730) / 2 = 55453.5, rounded to $55,454.
# The target hour is 21:00 WIB (14:00 UTC) on 5 December 2026.

ENTRY = (
    "BTC/USD $55,454 at 21:00 WIB, 5 Dec 2026. "
    "A quantum scare, not a code break, flushed BTC $60,177 to $50,730; "
    "reclaiming $52,884 realized price squeezes shorts to the $55,454 "
    "midpoint, capped by the lost $55,501 floor. Below $50,730, void."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
