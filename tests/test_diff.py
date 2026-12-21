"""Tests for Task 3: How a Patch Is Made.

Every test checks two things about the edit script your diff() returns:
  1. it is correct: following it turns the old lines into the new lines
  2. it is the smallest: it keeps as many lines unchanged as possible
There can be more than one smallest diff. Any of them passes.
"""
import random
import threading
import unittest

from _load import load

d = load("diff")


def lines(seed, n, alphabet):
    """Make a repeatable list of n one-letter 'lines' (same on every computer)."""
    x, out = seed, []
    for _ in range(n):
        x = (x * 1103515245 + 12345) % 2 ** 31
        out.append(alphabet[(x >> 16) % len(alphabet)])
    return out


def run_with_time_limit(seconds, fn, *args):
    box = {}

    def target():
        try:
            box["value"] = fn(*args)
        except BaseException as e:  # noqa: BLE001
            box["error"] = e

    t = threading.Thread(target=target, daemon=True)
    t.start()
    t.join(seconds)
    if t.is_alive():
        raise TimeoutError(
            f"diff() took more than {seconds} seconds. If you try every possible "
            "choice again and again, the work doubles with every line. Ask the AI "
            "about 'dynamic programming' or 'memoization' and why they fix this.")
    if "error" in box:
        raise box["error"]
    return box["value"]


class Base(unittest.TestCase):
    def check(self, old, new, kept=None, seconds=5):
        old_copy, new_copy = list(old), list(new)
        script = run_with_time_limit(seconds, d.diff, old, new)
        self.assertEqual(old, old_copy, "diff() must not change the old list")
        self.assertEqual(new, new_copy, "diff() must not change the new list")
        self.assertIsInstance(script, list, "diff() must return a list")
        for step in script:
            self.assertTrue(isinstance(step, tuple) and len(step) == 2,
                            f"every step must be a tuple (op, line), got {step!r}")
            self.assertIn(step[0], ("=", "-", "+"),
                          f"op must be '=', '-' or '+', got {step[0]!r}")
        before = [line for op, line in script if op in ("=", "-")]
        after = [line for op, line in script if op in ("=", "+")]
        self.assertEqual(before, old, "the '=' and '-' lines, in order, must be the old file")
        self.assertEqual(after, new, "the '=' and '+' lines, in order, must be the new file")
        if kept is not None:
            got = sum(1 for op, _ in script if op == "=")
            self.assertEqual(got, kept,
                             f"your diff keeps {got} line{'s' if got != 1 else ''} "
                             f"unchanged, but {kept} can be kept. It is correct, but "
                             "it isn't the smallest diff.")
        return script


class SmallCases(Base):
    def test_identical(self):
        """Two identical files: every line is kept"""
        self.check(["a", "b", "c"], ["a", "b", "c"], kept=3)

    def test_old_empty(self):
        """An empty old file: every line is added"""
        self.check([], ["x", "y"], kept=0)

    def test_new_empty(self):
        """An empty new file: every line is deleted"""
        self.check(["x", "y"], [], kept=0)

    def test_both_empty(self):
        """Two empty files give an empty script"""
        self.assertEqual(self.check([], [], kept=0), [])

    def test_worksheet_example(self):
        """a b c d -> a c d e keeps 3 lines (the example from the worksheet)"""
        self.check(["a", "b", "c", "d"], ["a", "c", "d", "e"], kept=3)

    def test_swapped(self):
        """a b -> b a can keep only 1 line, and either choice is fine"""
        self.check(["a", "b"], ["b", "a"], kept=1)

    def test_repeated_lines(self):
        """Repeated lines are matched in order"""
        self.check(["a", "a", "b", "a"], ["a", "b", "a", "a"], kept=3)

    def test_real_code(self):
        """A docstring added and a new function at the end keeps all 6 old lines"""
        old = ["def add(a, b):", "    return a + b", "", "def sub(a, b):",
               "    return a - b", ""]
        new = ["def add(a, b):", '    """Add two numbers."""', "    return a + b", "",
               "def sub(a, b):", "    return a - b", "", "def mul(a, b):",
               "    return a * b"]
        self.check(old, new, kept=6)


class BiggerCases(Base):
    def test_thirty_lines(self):
        """Two 30-line files: the smallest diff keeps 18 lines"""
        self.check(lines(1, 30, "abcd"), lines(2, 30, "abcd"), kept=18)

    def test_sixty_and_fifty_lines(self):
        """A 60-line and a 50-line file: the smallest diff keeps 24 lines"""
        self.check(lines(3, 60, "abcdefgh"), lines(4, 50, "abcdefgh"), kept=24)

    def test_four_hundred_lines_quickly(self):
        """Two 400-line files in under 5 seconds, keeping 180 lines"""
        self.check(lines(5, 400, "abcdefghij"), lines(6, 400, "abcdefghij"),
                   kept=180, seconds=5)

    def test_random_files_are_correct(self):
        """200 random small pairs: every script turns old into new"""
        rng = random.Random(42)
        for _ in range(200):
            old = [rng.choice("abc") for _ in range(rng.randint(0, 8))]
            new = [rng.choice("abc") for _ in range(rng.randint(0, 8))]
            self.check(old, new)


if __name__ == "__main__":
    unittest.main()
