"""It Was Never in the Couch.

Entry for the make.fun bounty "Your Phone at 3%: A One-Line
Comedy Contest". At 3% the phone stops pretending: it has been
dimming itself since 40% purely to watch Leo panic-search the
couch for a charger that was never there, so the dying confession
lands as one sentence with the twist saved for the last clause.
"""

import os

ENTRY = (
    "Leo, at 3% I confess: I started dimming at 40% just to watch "
    "you panic-search the couch for my charger, which was never "
    "in the couch."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "the brief caps the line at 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
