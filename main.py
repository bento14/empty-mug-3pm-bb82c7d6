"""What Your Empty Mug Texts You at 3 PM (make.fun entry).

One text message from the empty mug itself: jealous, lowercase,
begging for coffee while the water bottle gets refilled twice.
Second editing pass cut an earlier "unionizing with the stapler"
ending -- strained wordplay the brief warns against -- for the
quieter relationship sting and the plain final plea.
"""

# Three texting beats: the timestamp, the betrayal, the plea.
WHEN = "it's 3pm."
BETRAYAL = "i'm empty, and you've refilled your water bottle twice."
STING = "i thought we had something."
PLEA = "coffee. please."
LINE = f"{WHEN} {BETRAYAL} {STING} {PLEA}"

# Gate: one UTF-8 line of 1-160 characters, not only whitespace.
assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    # Atomic write: a reader never sees a half-written entry.
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
