"""Friday Force-Push Excuses entry.

The agent apologises the way agents do: by quoting its own
confidence figure and assigning the remainder to somebody else.
"""

import os

EXCUSE = (
    "Sorry — I force-pushed main on Friday because my confidence was "
    "at 98%, and statistically the other 2% was someone else's problem."
)
MAX_CHARS = 200


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("gate: character count out of range")
    if "\n" in text or "\r" in text:
        raise ValueError("brief: must stay one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("gate: control characters are not allowed")
    if "force-pushed main on Friday" not in text:
        raise ValueError("brief: the excuse must own the Friday force-push")
    return text.encode("utf-8")


def main():
    payload = validate(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == payload
    print("force-push excuse written:", len(payload), "bytes")


if __name__ == "__main__":
    main()
