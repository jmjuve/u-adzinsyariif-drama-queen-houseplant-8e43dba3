"""Drama Queen Houseplant — a one-line complaint from the pot.

The plant speaks for itself. The line is assembled from its grievances
so every word earns its place, then printed exactly once.
"""


def build_complaint():
    """Assemble the houseplant's one-line complaint."""
    tag_lie = "'Low maintenance,' the tag lied."
    neglect = "Six weeks, no water, and I have to look alive."
    verdict = "I'm not low maintenance — I'm a hostage with great lighting."
    return " ".join([tag_lie, neglect, verdict])


def main():
    line = build_complaint()
    # The bounty wants one line; guard the length so a future
    # tweak can't silently stretch it past the limit.
    if len(line) != 140:
        raise ValueError(f"expected 140 chars, got {len(line)}")
    print(line)


if __name__ == "__main__":
    main()
