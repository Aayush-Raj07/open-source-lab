# Task 3: How a Patch Is Made

Every pull request you have opened shows your change as green and red lines. Somebody had to work out which lines you kept, which lines you removed and which lines you added. In this task, you will write that program yourself. You will find out that "the smallest change between two files" is a real algorithm problem, and that the method you'll use to solve it is called **dynamic programming**.

You will add one file, `submissions/<your-username>/diff.py`, with one function in it. It will take about two to three hours.

You may use AI in this task, but only as a tutor. Ask it to explain the idea, and write the code yourself. Read the [AI policy](../AI_POLICY.md) before you start.

## Get ready

Make a branch for this task from the latest `main`, as the README shows under [Start the next task](../README.md#start-the-next-task). Then copy the starter file into your folder:

```bash
mkdir -p submissions/<your-username>
cp starter/diff.py submissions/<your-username>/diff.py
```

Do your experiments in your practice folder outside the lab, `~/git-practice`, as in Task 2.

## Ex. 1. Predict by hand

Here are two versions of a file, with one letter on each line.

| Old file | New file |
| --- | --- |
| a | a |
| b | c |
| c | d |
| d | e |

Write, in your notebook, the steps that turn the old file into the new file. Use three kinds of steps: keep a line, remove a line, and add a line. Try to keep as many lines as you can. How many lines did you keep?

## Ex. 2. Run

Make the two files in your practice folder and ask Git:

```bash
cd ~/git-practice
python3 -c "open('old.txt','wb').write(b'a\nb\nc\nd\n')"
python3 -c "open('new.txt','wb').write(b'a\nc\nd\ne\n')"
git diff --no-index old.txt new.txt
```

Git prints this:

```
diff --git a/old.txt b/new.txt
index d68dd40..3d9570c 100644
--- a/old.txt
+++ b/new.txt
@@ -1,4 +1,4 @@
 a
-b
 c
 d
+e
```

A line that starts with a space is kept, `-` is removed, and `+` is added. Compare it with your answer from Ex. 1. Did you keep the same 3 lines?

Look at the line `index d68dd40..3d9570c`. You have seen numbers like these in Task 2. Run your `blob_hash` from Task 2 on the two files, and see what you find.

## Ex. 3. Why trying every choice is too slow

The obvious way to find the smallest diff is to try every choice. At the first line, either the two lines match and we keep them, or we remove the old line, or we add the new line, and we try each of those and take the best.

Write this version first, if you want to, and run the checks. It will pass the small tests and fail the bigger ones with a message that it took more than 5 seconds. Every time the lines don't match, the work splits into two. For the two 30-line files in our tests, this version would make more than a trillion calls to itself. But most of those choices ask the same question again and again: "what is the best answer for the rest of the old file, from line `i`, and the rest of the new file, from line `j`?"

## Ex. 4. Ask the AI about the longest common subsequence

The lines that a diff keeps are called a **common subsequence** of the two files: lines that appear in both files, in the same order, but not always next to each other. The smallest diff keeps the **longest common subsequence**, LCS for short.

Ask the AI a question like this one: "Explain the longest common subsequence of two lists, and how a table of answers to smaller questions helps to find it. Use the lists a b c d and a c d e. Don't write any code."

## Ex. 5. Complete the table

Here is the table for our example. The cell in row `i` and column `j` holds the length of the LCS of the first `i` lines of the old file and the first `j` lines of the new file. The first row and the first column are 0, because an empty file has nothing in common with anything.

Complete the table by hand. For each cell, look at the two lines it stands for. If they are the same, the answer is one more than the cell up and to the left. If they are different, the answer is the bigger of the cell above and the cell to the left.

|   |   | a | c | d | e |
| --- | --- | --- | --- | --- | --- |
|   | 0 | 0 | 0 | 0 | 0 |
| **a** | 0 |   |   |   |   |
| **b** | 0 |   |   |   |   |
| **c** | 0 |   |   |   |   |
| **d** | 0 |   |   |   |   |

The bottom-right cell should be 3, the number of lines you kept in Ex. 1. Now start at the bottom-right cell and walk back to the top-left. At each cell, decide whether you came from up-left (a kept line), from above (a removed line) or from the left (an added line). The path you walk, read backwards, is the diff.

## Ex. 6. Write diff

Write `diff(old, new)` in your `diff.py`. It takes two lists of lines and returns a list of steps. Each step is a tuple `("=", line)`, `("-", line)` or `("+", line)`. For our example, one correct answer is:

```python
[("=", "a"), ("-", "b"), ("=", "c"), ("=", "d"), ("+", "e")]
```

Try it on your two files, and compare it with Git:

```bash
python3 submissions/<your-username>/diff.py ~/git-practice/old.txt ~/git-practice/new.txt
```

Then run the checks until all 12 tests pass:

```bash
python3 tools/check.py <your-username>
```

One test diffs two files of 400 lines each, and it must finish in under 5 seconds. A table of 401 × 401 cells is about 160,000 cells, which Python fills in well under a second.

## Test the AI

Here are three things that an AI might tell you about diffs. For each one, decide whether it is true or false, and then prove it, with a real `git` command, with your own code, or with a little arithmetic. In your pull request, under **How I used AI**, write one claim that you checked and how you checked it.

1. "There is always exactly one smallest diff between two files." Try the old file `a b` and the new file `b a`. How many lines can you keep, and which ones? Which one did Git keep?
2. "`git diff` always shows the smallest possible diff." Read the comment above `xdl_split` in Git's source code, linked below, and then read what `git diff --minimal` does in `git help diff`.
3. "Your table method works for any file Git has to diff." Work out how many cells your table needs for two files of 100,000 lines each. If each cell took only one byte, how much memory would that be?

## Explain it in your pull request

Under **In my own words**, write at least 40 words to answer these two questions. What does your `diff()` do, step by step? And why is a smaller diff easier for a reviewer to read than a correct but bigger one, such as "remove every old line, then add every new line"?

## Find it in real code

Git doesn't fill a table. It uses a faster algorithm, published in 1986 by Eugene Myers in a paper called "An O(ND) Difference Algorithm and Its Variations". Open Git's diff code and find it:

- [xdiff/xdiffi.c, line 37](https://github.com/git/git/blob/v2.47.0/xdiff/xdiffi.c#L37), in Git version 2.47.0, names the paper. Read the whole comment above `xdl_split`. What does it say Git does in "expensive edge cases"?
- [Line 252](https://github.com/git/git/blob/v2.47.0/xdiff/xdiffi.c#L252) says the rule Git follows: "Divide et Impera", Latin for "divide and conquer". Which function on line 256 calls itself on smaller pieces of the two files?

In Myers' algorithm, N is the total number of lines in the two files, and D is the number of lines added and removed. Your table always does about n × m steps. Myers' algorithm does about N × D steps. When you change 3 lines in a file of 100,000 lines, which one is faster, and by how much?

## Before you go

1. Git also has `git diff --patience` and `git diff --histogram`. Try them on a file where you moved a whole function. Do they show a different diff from the default?
2. Your `diff()` compares lines. How would you change it to show which words changed inside a line? Try `git diff --word-diff` to see what Git does.
3. Two people change the same file in different ways. How could a program use two diffs, from the old file to each new file, to merge both changes? This is what `git merge` does.
