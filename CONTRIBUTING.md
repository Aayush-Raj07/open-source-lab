# Contributing to the Open Source Lab

Thank you for contributing. Almost every open-source project has a file like this one, and reading it before you send anything is the first habit of a good contributor. Maintainers can tell within a minute whether someone read it.

The [README](README.md) shows the commands step by step. This file explains the rules, and why projects have them.

## Before you start

- Read the task page for the task you are doing, from top to bottom.
- Read the [AI policy](AI_POLICY.md) and the [Code of Conduct](CODE_OF_CONDUCT.md).
- If you are stuck, search the [open issues](https://github.com/mishrsoumitra/open-source-lab/issues) first. Someone may have asked the same thing. If nobody has, open a new issue with the **Question about the lab** form, and paste the exact commands and the exact error.

## Where your files go

Put your files only in `submissions/<your-username>/`, where `<your-username>` is your GitHub username, spelt exactly as GitHub spells it. The only file names allowed are `about.md`, `git_hash.py` and `diff.py`.

Why: in a real project, a pull request that changes files it has no reason to change is the hardest kind to review, and the most likely to be closed. A small, focused change gets merged.

## Branches

Make a new branch for each task, from the latest `main`. Use these names: `task-1-about-me`, `task-2-git-hash`, `task-3-diff`.

Why: one branch holds one piece of work. When a reviewer asks for a change in Task 2, you can fix it on that branch without touching Task 3.

## Commits

- Write the first line as a short command, under about 50 characters: "Add blob_hash for my-username", "Fix sort order in tree_hash". Not "update", "changes" or "final final".
- Make each commit one step that makes sense on its own. It's fine to have several commits in one pull request.
- Sign off every commit with `git commit -s`.

## Signing off your commits

`git commit -s` adds this line at the end of your commit message:

```
Signed-off-by: Your Full Name <12345678+your-username@users.noreply.github.com>
```

With this line, you state the [Developer Certificate of Origin](https://developercertificate.org/): that you wrote the work, or have the right to send it, and that you understand it will be public. The Linux kernel and many other projects ask for this on every commit. The bot checks that every commit has it.

If you forgot to sign off:

```bash
git commit --amend -s --no-edit        # only the last commit
git rebase --signoff main              # every commit on your branch since main
git push --force-with-lease            # send the changed commits to your fork
```

`--force-with-lease` replaces your branch on GitHub, but it refuses if someone else has pushed to the branch since you last fetched. Use it only on your own task branch, never on `main`.

## One task in each pull request

Each pull request does one task. The bot fails a pull request that touches files from two tasks.

## The pull request description

Fill in every section of the template, in your own words. The reviewer reads your description before your code, so that they know what you were trying to do. "In my own words" needs at least 40 words, and it must be yours, not an AI's.

## When the bot fails

Click **Details** next to the check, and read the step called **Run the lab checks**. Each failure tells you what is wrong and how to fix it. Fix it on your laptop, run `python3 tools/check.py <your-username>`, commit with `-s`, and push to the same branch. The bot runs again by itself.

## When a reviewer asks for changes

- Reply to every comment. Either make the change, or explain politely why you did it your way.
- Push the change to the same branch. Don't close the pull request and open a new one.
- When you have answered everything, write a short comment such as "I have made the changes, please take another look."
- If nobody has replied in two working days, it's fine to post one polite reminder in the pull request.

## Mistakes in the lab itself

If you think a test is wrong or a task page has a mistake, don't change it in your pull request. Open an issue with the **Mistake in the lab** form, and show the real Git command that proves it. A good bug report is a real contribution, and we will thank you for it.

## Your contribution and the license

This repository is under the [MIT License](LICENSE). When your pull request is merged, your contribution is shared under the same license. That is how open source works: your code becomes free for anyone to read, use and build on, and your name stays on it in the history.

## Personal information

Your folder is public, forever, even after it's deleted, because Git keeps history. Don't put your phone number, address, roll number or anything private in it.
