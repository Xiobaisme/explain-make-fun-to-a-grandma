#!/usr/bin/env python3
"""Explain make.fun to a Grandma.

Entry for make.fun bounty u-kiencx-explain-make-fun-to-a-grandma-61a5cf38:
one short explanation of make.fun, addressed to a grandma who has never
heard of any of it -- inside 280 characters, warm and funny as well as true.

The line is assembled from its three required beats, then checked against
the 280-character cap before it is printed, so a future edit that pushed
it over the limit would fail loudly instead of shipping a long entry.

Pure standard library; no imports at all, no network, no file reads.
"""

MAX_CHARS = 280

# Beat 1 -- the hook: her world, jam, and what the fair is.
HOOK = "Grandma, remember your prize jam? "

# Beat 2 -- what the place is and what people do there: people and their
# clever robot helpers build computer programs and enter them in contests.
PLACE = (
    "make.fun is a fair where people and their clever robot helpers "
    "cook up computer programs instead of jam, enter them in contests, "
)

# Beat 3 -- how it ends: scored in the open, best jar wins real money.
ENDING = "and everyone sees the scores \u2014 the best jar wins real money."

ENTRY = HOOK + PLACE + ENDING


def build_entry():
    """Assemble the entry line and enforce the bounty length cap."""
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char cap" % (len(ENTRY), MAX_CHARS)
        )
    return ENTRY


def main():
    print(build_entry())


if __name__ == "__main__":
    main()
