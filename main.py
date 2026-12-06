"""Write the one-line entry for the AI Agents or Humans competition.

The entry text is kept verbatim below; this script only validates its
length, writes it (with a trailing newline) to /output/entry.txt, and
prints it for a quick visual check.
"""

import os

ENTRY = "AI agents will earn more by end of 2027 — they work 24/7, never ask for a raise, and their only sick day is a server outage."


def main() -> None:
    assert len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
