#!/usr/bin/env python3
"""Turn $25 into more in 7 days: one line.

Writes a concrete, checkable one-line money plan to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

LINE = (
    "Spend $18 on six 6-ft USB-C cables at $3 each from the discount store, "
    "list them at $8 on Facebook Marketplace this morning, relist unsold "
    "at $6 on day 3, keep $7 for gas and fees, target $48 by day 7."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
