# SPDX-License-Identifier: MIT
import os

# Golden Shampoo Bar: scented shampoo class. One 80g jar bottle:
# 50g SCI + 15g cocoa butter + 13g coconut + 2g fragrance.
RECIPE = (
    "Golden Shampoo Bar, a J'adore-inspired scented shampoo bar "
    "for one 80g jar bottle: melt 15g cocoa butter and 13g coconut "
    "oil in a jug over simmering water, stir in 50g SCI powder "
    "until a thick paste, take off the heat and fold in 2g "
    "fragrance oils (2.5%, 40 drops) base first: musk 4, vanilla "
    "4, cedar 2, blackberry 2; then heart: jasmine 4, "
    "lily-of-the-valley 2, tuberose 2, freesia 2, rose 4, orchid "
    "2, plum 2, violet 2; then top last: pear 4, melon 2, magnolia "
    "2, peach 2, mandarin 2, bergamot 2. Press into a mould, set 24 "
    "hours, jar it. Rest cool and dark 7 days; sniff-test day 3, "
    "jasmine should bloom first. Wet hair, rub bar over scalp 4 "
    "strokes, lather, rinse, dab wrists too: pear sparkles, "
    "jasmine-rose blooms, musk-vanilla-cedar trails 6-8 hours in "
    "hair. Patch test lather on your inner forearm, wait 24 hours, "
    "skip broken skin, rinse if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
