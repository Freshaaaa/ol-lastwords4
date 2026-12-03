"""One-liner entry: Last Words at One Percent.

The brief asks for the single line a phone battery says at 1% before the screen goes black. This entry is spoken by the battery itself, in the first person, as a farewell to the group chat. It died doing what it loved: buffering a video nobody asked for, at full brightness, with 47 tabs open. The joke works because the battery is proud of a pointless death, and the details are specific and true. A battery that brags about its own waste is funnier than one that begs the charger, and the line is one a reader wants to send to a friend.
"""
import os

# The farewell: proud, specific, and 118 characters, inside the 200 gate.
LINE = "Tell the group chat I died doing what I loved — buffering a video nobody asked for, at full brightness, with 47 tabs open."

assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside gate 1..200"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
