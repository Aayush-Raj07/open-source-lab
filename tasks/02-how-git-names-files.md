# Task 2: How Git Names Your Files

Every time you type `git commit`, Git gives your work a long name such as `3f9a1c2...`. In this task, you will find out where that name comes from, and you will write a Python program that names files and folders exactly the way Git does. When you finish, your program and the real `git` will print the same 40 characters for the same files.

You will add one file, `submissions/<your-username>/git_hash.py`, with two functions in it. It will take about two hours.

You may use AI in this task, but only as a tutor. Ask it to explain the rule that Git follows, and write the code yourself. Read the [AI policy](../AI_POLICY.md) before you start.

## Get ready

Make a branch for this task from the latest `main`, as the README shows under [Start the next task](../README.md#start-the-next-task). Then copy the starter file into your folder:

```bash
mkdir -p submissions/<your-username>
cp starter/git_hash.py submissions/<your-username>/git_hash.py
```

For the experiments, make a practice folder **outside** the lab, so that your practice files don't end up in your pull request:

```bash
mkdir ~/git-practice
cd ~/git-practice
```

On Windows, type every command in Git Bash. To make a file with exact contents, we use a one-line Python command instead of `echo`, because `echo` writes different bytes on different computers.

## Part A: How Git names one file

### Ex. 1. Predict

We will make two files with different names and the same contents: the word `hello` and a new line. Before you run anything, answer these two questions in your notebook.

1. Will Git give the two files the same id or different ids?
2. Git uses a hash function called SHA-1. Will Git's id for `hello` be the same as the SHA-1 of the bytes `hello\n`?

### Ex. 2. Run

Run these commands in your practice folder:

```bash
python3 -c "open('hello.txt','wb').write(b'hello\n')"
python3 -c "open('copy.txt','wb').write(b'hello\n')"
git hash-object hello.txt copy.txt
python3 -c "import hashlib; print(hashlib.sha1(b'hello\n').hexdigest())"
```

You should see this:

```
ce013625030ba8dba906f756967f9e9ca394464a
ce013625030ba8dba906f756967f9e9ca394464a
f572d396fae9206628714fb2ce00f72e94f2258f
```

Compare it with your prediction. The two files have the same id, so the name of a file is not part of its id. And Git's id is not the plain SHA-1 of the file. So Git must hash something more than the bytes of the file.

### Ex. 3. Ask the AI for the rule

Ask the AI a question like this one: "When Git computes the id of a file with `git hash-object`, what exactly does it put in front of the file's bytes before it computes the SHA-1?" Ask for the rule, not for code.

Then check the AI's answer yourself. If its rule is right, you should be able to rebuild Git's id with one line of Python. Put the bytes that the AI described in front of `hello\n`, and print the SHA-1:

```bash
python3 -c "import hashlib; print(hashlib.sha1(b'PUT THE BYTES HERE' + b'hello\n').hexdigest())"
```

When your line prints `ce013625030ba8dba906f756967f9e9ca394464a`, you have found the rule. Write the rule in your notebook in one sentence.

### Ex. 4. Write blob_hash

Git calls the contents of a file a **blob**. Write `blob_hash(content)` in your `git_hash.py`. It takes the bytes of a file and returns the same 40 characters that `git hash-object` prints.

Try your function on real files, and compare it with Git:

```bash
python3 submissions/<your-username>/git_hash.py README.md LICENSE
git hash-object README.md LICENSE
```

Then run the tests:

```bash
python3 tools/check.py <your-username>
```

The report should now say that 6 of 12 tests passed. Every failure left should say `write tree_hash()`, because Part B isn't done yet.

If your answer doesn't match Git's for a file that you made in an editor on Windows, Git may be changing the line endings of the file before it hashes it. Run `git hash-object --no-filters <file>` to make Git hash the exact bytes.

## Part B: How Git names a whole folder

A commit doesn't only store files. It stores a folder, with the names of the files in it. Git calls a folder a **tree**, and a tree has an id too.

### Ex. 5. Predict

In your practice folder, we will ask Git for the id of the folder that holds `hello.txt` and `copy.txt`. Then we will change one letter in one file, `hello` to `Hello`, and ask again.

1. Will the folder's id change?
2. Will the id of `hello.txt`, the file that we didn't touch, change?

### Ex. 6. Run

```bash
git init
git add hello.txt copy.txt
git write-tree
git cat-file -p $(git write-tree)
```

`git write-tree` prints the id of the folder, and `git cat-file -p` shows what is stored inside the tree:

```
60595ed1e5f5f1f2f414a66105b50067ef61f943
100644 blob ce013625030ba8dba906f756967f9e9ca394464a	copy.txt
100644 blob ce013625030ba8dba906f756967f9e9ca394464a	hello.txt
```

Now change one letter and ask again:

```bash
python3 -c "open('copy.txt','wb').write(b'Hello\n')"
git add copy.txt
git write-tree
git cat-file -p $(git write-tree)
```

Compare the result with your prediction. The folder's id changed to `f322e92...`, but the id of `hello.txt` stayed the same.

`git cat-file -p` shows the tree in a form that is easy to read. That isn't how the tree is stored. To see the real bytes that Git hashes, run this:

```bash
python3 -c "import subprocess; print(subprocess.run(['git','cat-file','tree','60595ed1e5f5f1f2f414a66105b50067ef61f943'],capture_output=True).stdout)"
```

Look carefully at what comes after each file name. Count the bytes.

### Ex. 7. Ask the AI, and then write tree_hash

Ask the AI how Git builds the bytes of a tree from a list of files: what goes into each entry, what separates the parts, in what order the entries go, and what Git puts in front of the whole tree before it hashes it. Then compare its answer with the real bytes that you printed in Ex. 6.

Write `tree_hash(files)` in your `git_hash.py`. It takes a dictionary such as `{"hello.txt": b"hello\n", "copy.txt": b"hello\n"}` and returns the id that `git write-tree` prints for a folder with those files. You only need to handle normal files, with mode `100644`, and no folders inside the folder. You can use your `blob_hash` inside `tree_hash`.

Run the checks until all 12 tests pass:

```bash
python3 tools/check.py <your-username>
```

The last test of each part makes random files and compares your answer with the real `git` on your laptop, so your code has to be right for every file, not only for the examples.

## Test the AI

Here are three things that an AI might tell you about Git. For each one, decide whether it is true or false, and then prove it with a real `git` command. Write the command and its output in your notebook. In your pull request, under **How I used AI**, write one claim that you checked and how you checked it.

1. "Git puts the file name into the hash of a file, so two files with different names always get different ids."
2. "Inside a tree, Git stores the id of each file as 40 hexadecimal characters."
3. "Git sorts the names in a tree alphabetically, so `apple.txt` comes before `Zebra.txt`."

For the third one, make the two files, `git add` them, and look at the order in `git cat-file -p $(git write-tree)`.

## Explain it in your pull request

Under **In my own words**, write at least 40 words to answer this question: why does changing one letter in one file change the id of the whole folder, but not the id of the other files? Then think one step further. A commit stores the id of its folder and the id of the commit before it. What happens to the id of every later commit if somebody secretly changes one letter in an old file?

## Find it in real code

Open Git's own source code, at the line that builds the bytes you found in Ex. 3: [object-file.c, line 1143](https://github.com/git/git/blob/v2.47.0/object-file.c#L1143) in Git version 2.47.0.

```c
return xsnprintf(str, size, "%s %"PRIuMAX, type, (uintmax_t)objsize) + 1;
```

Find each part of your rule in this line. `type` is the word `blob` or `tree`, and `objsize` is the number of bytes. Why does the line add `+ 1` at the end? Look at your rule from Ex. 3 again.

## Why this matters

What you built has a name: **content-addressed storage**. Git names everything by a hash of its contents. So the same file is stored only once, however many folders and commits it appears in, and nobody can change an old file without changing the id of every commit after it. That's why, when somebody sends you a commit id, you can trust that you have exactly the same code that they have.

The same idea is used far outside Git. Docker, for example, names the layers of a container image by a SHA-256 hash of their contents.

SHA-1 is not strong enough any more against a deliberate attack. In 2017, researchers made two different PDF files with the same SHA-1. Since version 2.13, Git checks every object for this kind of attack. Since version 2.29, Git can also make repositories that use SHA-256 instead, with `git init --object-format=sha256`, though Git's own release notes first called this experimental. Try it in a new practice folder, and see how long the ids are.

## Before you go

1. Two students in the class add the same `LICENSE` file to their projects. How many copies does Git store, if both projects are in the same repository?
2. Your `tree_hash` handles one folder. A real tree can contain other trees. What would you have to change to handle a folder inside a folder?
3. You change a file and commit, then change it back exactly as it was and commit again. Is the folder id in your last commit a new one, or one you have seen before? Try it, and look at the `tree` line in `git cat-file -p HEAD` after each commit.
