"""Tests for Task 2: How Git Names Your Files.

Some tests ask the real `git` program for the answer and compare it with
yours, so the computer decides who is right, not the tests' author.
"""
import random
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from _load import load

gh = load("git_hash")
HAS_GIT = shutil.which("git") is not None
HEX40 = re.compile(r"^[0-9a-f]{40}$")


def git_blob(content: bytes) -> str:
    return subprocess.run(
        ["git", "hash-object", "--no-filters", "--stdin"], input=content,
        capture_output=True, check=True).stdout.decode().strip()


def git_tree(files: dict) -> str:
    with tempfile.TemporaryDirectory() as tmp:
        run = lambda *a: subprocess.run(  # noqa: E731
            ["git", "-c", "core.autocrlf=false", "-c", "core.safecrlf=false", *a],
            cwd=tmp, capture_output=True, check=True)
        run("init", "-q")
        for name, data in files.items():
            (Path(tmp) / name).write_bytes(data)
        run("add", "-A")
        return run("write-tree").stdout.decode().strip()


def random_folder(rng: random.Random) -> dict:
    letters = "abcXYZ019._-"
    files = {}
    for _ in range(rng.randint(1, 6)):
        name = "".join(rng.choice(letters) for _ in range(rng.randint(1, 8)))
        if name in (".", "..", ".git") or name.startswith(".git"):
            continue
        files[name] = bytes(rng.randrange(256) for _ in range(rng.randint(0, 300)))
    return files or {"a.txt": b"a"}


class BlobHash(unittest.TestCase):
    def test_empty_file(self):
        """blob_hash(b'') is Git's well-known id for an empty file"""
        self.assertEqual(gh.blob_hash(b""), "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391")

    def test_hello(self):
        """blob_hash(b'hello\\n') matches `git hash-object` on a file holding hello"""
        self.assertEqual(gh.blob_hash(b"hello\n"),
                         "ce013625030ba8dba906f756967f9e9ca394464a")

    def test_is_40_lowercase_hex(self):
        """blob_hash returns a str of 40 lowercase hex characters"""
        h = gh.blob_hash(b"open source\n")
        self.assertIsInstance(h, str)
        self.assertRegex(h, HEX40)

    def test_not_plain_sha1(self):
        """Git doesn't hash the bytes alone: something comes before them"""
        import hashlib
        self.assertNotEqual(gh.blob_hash(b"hello\n"),
                            hashlib.sha1(b"hello\n").hexdigest())

    def test_size_counts_bytes_not_characters(self):
        """The size in the header counts bytes, so non-English text works too"""
        text = "नमस्ते, open source!\n".encode("utf-8")
        self.assertEqual(gh.blob_hash(text), "c0c5adec59946e3e892f141ee7a0334bdb4592e1")

    @unittest.skipUnless(HAS_GIT, "git is not installed")
    def test_matches_real_git(self):
        """blob_hash agrees with the real `git hash-object` on 40 random files"""
        rng = random.Random(2026)
        for _ in range(40):
            data = bytes(rng.randrange(256) for _ in range(rng.randint(0, 2000)))
            self.assertEqual(gh.blob_hash(data), git_blob(data))


class TreeHash(unittest.TestCase):
    def test_known_folder(self):
        """A folder with hello.txt and empty.txt has the id `git write-tree` gives"""
        files = {"hello.txt": b"hello\n", "empty.txt": b""}
        self.assertEqual(gh.tree_hash(files), "1f4dd5c5cc1649127f7325514ab415ee7a76e10d",
                         "check the bytes of each entry: mode, space, name, a zero "
                         "byte, then the file's id as 20 raw bytes (not 40 hex letters)")

    def test_order_given_does_not_matter(self):
        """The same files given in a different order give the same tree id"""
        a = {"b.txt": b"2", "a.txt": b"1", "C.txt": b"3"}
        b = {"C.txt": b"3", "a.txt": b"1", "b.txt": b"2"}
        self.assertEqual(gh.tree_hash(a), gh.tree_hash(b))

    def test_one_byte_changes_the_tree(self):
        """Changing one byte of one file changes the id of the whole folder"""
        a = {"notes.txt": b"open source", "main.py": b"print(1)\n"}
        b = {"notes.txt": b"open sourcE", "main.py": b"print(1)\n"}
        self.assertNotEqual(gh.tree_hash(a), gh.tree_hash(b))

    def test_renaming_changes_the_tree_not_the_blob(self):
        """Renaming a file changes the tree id, but the file's own blob id stays"""
        a = {"old.txt": b"same content\n"}
        b = {"new.txt": b"same content\n"}
        self.assertNotEqual(gh.tree_hash(a), gh.tree_hash(b))
        self.assertEqual(gh.blob_hash(a["old.txt"]), gh.blob_hash(b["new.txt"]))

    @unittest.skipUnless(HAS_GIT, "git is not installed")
    def test_capital_letters_sort_first(self):
        """Git sorts names by their bytes, so 'Z.txt' comes before 'a.txt'"""
        files = {"a.txt": b"a\n", "Z.txt": b"z\n", "m.txt": b"m\n"}
        self.assertEqual(gh.tree_hash(files), git_tree(files),
                         "your tree id is different from what git write-tree gives. "
                         "Check the order you put the names in.")

    @unittest.skipUnless(HAS_GIT, "git is not installed")
    def test_matches_real_git(self):
        """tree_hash agrees with the real `git write-tree` on 15 random folders"""
        rng = random.Random(7)
        for _ in range(15):
            files = random_folder(rng)
            self.assertEqual(gh.tree_hash(files), git_tree(files),
                             f"git write-tree disagrees for the files {sorted(files)}")


if __name__ == "__main__":
    unittest.main()
