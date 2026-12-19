"""The pillow's alibi, assembled from its three beats.

Intent, escalation, backfire: each fragment below is one beat of the
joke, and ``alibi()`` stitches them into the single printed line.
"""

# Beat 1: the pillow's stated intent.
OPENING = "I tried to wake you"

# Beat 2: the escalating wake-up tactics, in order.
TACTICS = [
    "I went flat",
    "turned warm",
    "poked your ear with a feather",
]

# Beat 3: the backfire — every tactic only earned it a promotion.
CONSEQUENCE = "and you just hugged me tighter and promoted me to blanket."


def alibi() -> str:
    """Join the beats with em dashes into the pillow's one funny line."""
    return f"{OPENING} — {', '.join(TACTICS)} — {CONSEQUENCE}"


if __name__ == "__main__":
    print(alibi())
