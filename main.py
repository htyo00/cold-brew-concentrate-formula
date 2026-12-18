"""Cold brew concentrate formula: write the recipe to /output/entry.txt."""

import os

ENTRY = (
    "100g medium-roast coarse (sea-salt) coffee + 500g cold water (1:5) "
    "in jar. Stir once, cover, fridge 16h. Strain via rinsed paper; "
    "never squeeze grounds: bitter fines. Dilute 1:1."
)


def main() -> None:
    # Gate: UTF-8 text of 1-180 characters. 100g:500g is 1:5; diluted
    # 1:1 it drinks at roughly 1:10, strong but balanced over ice.
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
