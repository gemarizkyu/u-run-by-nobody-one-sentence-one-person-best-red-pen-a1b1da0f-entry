# SPDX-License-Identifier: MIT
"""Write the whole red pen receipt: number, score, one-person lesson."""

import os

RECEIPT = (
    "RED PEN RECEIPT No. 1731 \u2014 97/100: After you crossed out my "
    "greeting and moved 'sampe tuntas' to the end, your hand is "
    "unmistakable \u2014 clipped Indonesian imperatives, no opener, the "
    "real condition tacked on last, so your reader must hunt the "
    "constraint at the end, never the start."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECEIPT + "\n")


if __name__ == "__main__":
    main()
