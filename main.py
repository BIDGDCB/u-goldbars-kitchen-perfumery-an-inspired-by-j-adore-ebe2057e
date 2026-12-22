"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = "Golden Hour - a J'adore-inspired blend for one 10 ml bottle (an original recipe, not the proprietary formula).\nBase: white musk 6 drops, vanilla 4, cedarwood 3, blackberry 2.\nHeart: jasmine 8 drops, lily-of-the-valley 5, tuberose 4, freesia 3, rose 3, orchid 2, plum 2, violet 2.\nTop: pear 5 drops, melon 4, magnolia 4, peach 3, mandarin 4, bergamot 3.\nCarrier: 8 ml perfumer's alcohol (or jojoba oil for a roll-on).\nMixing: Add the base drops to the bottle first and swirl, then the heart florals, then the bright top notes last so they stay fresh. Top up with the carrier, cap it, and shake gently for ten seconds.\nMaceration: Rest 14 days in a dark cupboard, shaking once a day; by week two it turns rounder and more golden.\nSafety: Patch-test one drop on your inner wrist and wait 24 hours before wearing; stop if it itches or reddens."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
