"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one game-character Yelp review to /output/entry.txt. The
review is fixed here so every run writes the same bytes; the
harness provides /output.
"""

from pathlib import Path

# The mount rates the player who whistles it into impossible
# places: the complaint is not the running, it is being summoned
# mid-fall as if a horse could catch anyone.
ENTRY = (
    "★★☆☆☆ He whistles and I come running. He whistles in caves, "
    "on rooftops, mid-fall. I am a horse, not a parachute."
)


def main() -> None:
    # Gate guard: the harness accepts 1 to 199 characters only.
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-199")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
