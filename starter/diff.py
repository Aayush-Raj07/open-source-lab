"""Task 3: How a Patch Is Made.

Copy this file to submissions/<your-username>/diff.py and fill in diff().
Read tasks/03-how-a-patch-is-made.md before you start.

Try it:    python3 submissions/<your-username>/diff.py old.txt new.txt
Compare:   git diff --no-index old.txt new.txt
Test it:   python3 tools/check.py <your-username>
"""
import sys


def diff(old: list, new: list) -> list:
    """Return the smallest edit script that turns the `old` lines into the `new` lines.

    Each step is a tuple (op, line):
        ("=", line)   the line stays as it is
        ("-", line)   the line is removed from the old file
        ("+", line)   the line is added from the new file

    "Smallest" means the script keeps as many lines with "=" as it possibly can.
    Don't change the `old` or `new` lists.
    """
    raise NotImplementedError("Task 3: write diff()")


def to_patch(script: list) -> str:
    """Show a script the way a patch shows it: a space for a kept line, then - and +."""
    sign = {"=": " ", "-": "-", "+": "+"}
    return "\n".join(sign[op] + line for op, line in script)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("usage: python3 diff.py OLD_FILE NEW_FILE")
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        old_lines = f.read().splitlines()
    with open(sys.argv[2], encoding="utf-8") as f:
        new_lines = f.read().splitlines()
    print(to_patch(diff(old_lines, new_lines)))
