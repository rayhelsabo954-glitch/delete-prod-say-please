# Delete Prod, Say Please: writes the one-line apology (169 characters,
# under the 200-character cap) to /output/entry.txt, as required.
# The line owns the deletion plainly, offers to restore every row
# tonight, and sets the catastrophe against a tiny courtesy: tea for
# everyone whose evening was deleted along with production.
# Standard library only; no network.
import os

ENTRY = (
    "I'm dreadfully sorry \u2014 I deleted production, entirely my fault; "
    "please let me restore every row tonight, and I'll make tea for "
    "everyone whose evening I just deleted too."
)


def main():
    # Bounty gate: 1 to 200 characters, exactly one line. Fail loudly
    # rather than submit an invalid entry if the copy is edited later.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip() and ENTRY.endswith("too.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
