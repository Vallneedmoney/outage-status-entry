"""Entry for make.fun's The 3 A.M. Outage Status Page: One Calm Line bounty.

Writes the one calm status line to /output/entry.txt (UTF-8, one trailing newline).
"""

import os

LINE = "3 A.M. status: production is down, rollback's moving, and the 2:47 'low-risk' deploy is being escorted out. Next update 03:30."


def main():
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
