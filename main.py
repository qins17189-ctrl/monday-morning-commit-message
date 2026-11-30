#!/usr/bin/env python3
"""The Monday Morning Commit Message (make.fun).

Writes one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.
"""

LINE = "fix: prod broke Monday because the cache expired over the weekend and the database, asked to work a Monday for once, simply refused"


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
