"""What Your Empty Mug Texts You at 3 PM (make.fun entry, v2).

Upgrade of the v1 jealous-water-bottle line (round 1: 185/1216,
round 2: 441/1467 -- dropped). v2 keeps the lowercase texting voice
but swaps the common jealous-rival angle and soft "please" ending
for one concrete, physical observation only the mug could make,
with the twist landing on the very last word.
"""

# Second editing pass (copywriter 5-pass: structure, cuts, clarity,
# voice, power): cut the 111-char draft by 28% -- "it's"/"directly"/
# "flattering"/"now fill" all went. What remains is four texting
# beats with no filler, an explicit "refill me" for criterion 1,
# and the twist still landing on the last word: weather.
WHEN = "3pm."
STATE = "empty."
OFFENCE = "you've yawned into me twice now."
DEMAND = "refill me with coffee, not weather."
LINE = f"{WHEN} {STATE} {OFFENCE} {DEMAND}"

# Gate: one UTF-8 line of 1-160 characters, not only whitespace.
assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
