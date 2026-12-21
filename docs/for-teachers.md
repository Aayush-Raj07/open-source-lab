# Running This Lab With a Class

This page is for the instructor and the TAs. It covers how to set the repository up once, how the bot works, how to review a class's pull requests, and what the bot can't do for you.

## What students do

| Task | Time | Branch | File | AI |
| --- | --- | --- | --- | --- |
| 1. Your first pull request | about 45 minutes, in class | `task-1-about-me` | `about.md` | Not allowed |
| 2. How Git names your files | about 2 hours | `task-2-git-hash` | `git_hash.py` | As a tutor |
| 3. How a patch is made | 2 to 3 hours | `task-3-diff` | `diff.py` | As a tutor |

A plan that works: do Task 1 together in one class, so that everyone gets through fork, clone, branch, sign-off, push and pull request with a TA in the room. Give Tasks 2 and 3 a week each.

## Set up the repository once

Push the lab to `main` first, then turn on the rules below. Once the rules are on, `main` only changes through pull requests.

**Settings → General**

- Keep the repository **public**. Students fork it, and the bot runs on their pull requests.
- Under **Features**, keep **Issues** on.
- Under **Pull Requests**, allow only **squash merging**, so that each student's task becomes one commit on `main`. For the default commit message, pick the option that keeps the commit details, so that the `Signed-off-by:` lines stay in the history.

**Settings → Collaborators**

- Add each TA with the **Write** role. A TA needs write access to approve workflow runs, review and merge. The bot treats collaborators as maintainers, so a TA's own pull request skips the student checks.

**Settings → Rules → Rulesets → New branch ruleset**

- Target the default branch, and set enforcement to **Active**.
- Turn on **Restrict deletions** and **Block force pushes**.
- Turn on **Require a pull request before merging**, with 1 required approval. Also tick **Dismiss stale pull request approvals when new commits are pushed**, **Require review from Code Owners** and **Require conversation resolution before merging**.
- Turn on **Require status checks to pass**, and add the check called `check`. It appears in the list after the workflow has run once, so open one test pull request first.
- In **Bypass list**, add the **Repository admin** role (that's you), then change its mode from **Always allow** to **For pull requests only**. You are the only code owner, and GitHub doesn't let anyone approve their own pull request, so without this you couldn't merge your own changes to the lab. With this mode, your changes still go through a pull request and the bot, but you can't push to `main` directly.

`CODEOWNERS` makes you the required reviewer for anything in `.github/`, `tests/`, `tools/`, `starter/` and `tasks/`. Student folders have no code owner, so one TA's approval is enough for them.

**Settings → Actions → General**

- Under **Approval for running fork pull request workflows from contributors**, keep **Require approval for first-time contributors**. This is GitHub's default. A "first-time contributor" is someone who hasn't had anything merged here yet, so every student's Task 1 pull request needs one click on **Approve workflows to run**, and their Tasks 2 and 3 run by themselves once Task 1 is merged. Before you approve, look at the **Files changed** tab, and don't approve a pull request that changes anything in `.github/`.
- Runs that wait for approval for more than 30 days expire, so approve them within the lab.

**Settings → Moderation options → Interaction limits**

- Under **Pull request limits**, limit open pull requests from users without write access. A limit of 2 works for this lab: one task at a time, plus room for one mistake. Draft pull requests don't count towards the limit unless you also turn on the option to count them.

**Settings → security section of the sidebar**

- Turn on **Private vulnerability reporting**, so that `SECURITY.md` works.

**Labels** (optional). These help TAs filter the list:

```bash
gh label create "task 1" --color 7E9BD0 --repo mishrsoumitra/open-source-lab
gh label create "task 2" --color 83CEC0 --repo mishrsoumitra/open-source-lab
gh label create "task 3" --color 174374 --repo mishrsoumitra/open-source-lab
gh label create "lab bug" --color FF5757 --repo mishrsoumitra/open-source-lab
```

The issue forms already use the labels `question` and `lab bug`.

## How the bot works

`.github/workflows/lab-checks.yml` runs on every pull request. It checks out the lab's own `tools/` and `tests/` from `main`, and the student's pull request in a separate folder. So changing `tools/` or `tests/` in a pull request doesn't change how that pull request is judged. It runs on `pull_request`, never on `pull_request_target`, so a fork's pull request gets a read-only token and no secrets. The pull request description reaches the script through an environment variable, so nothing a student writes in it can run as a shell command.

There is one thing the bot can't protect against by itself. For a pull request, GitHub runs the workflow file as it is **in that pull request**. So a student could edit `.github/workflows/lab-checks.yml` in their pull request to make the check go green. Two things stop this from mattering: `.github/` is in `CODEOWNERS`, so nothing that touches it can be merged without your review, and the reviewer looks at **Files changed** first (see below).

The student's code runs in a separate Python process with a time limit. A crash, an endless loop or an `exit()` in their file fails the check instead of stopping it.

The checks are:

1. Every changed file is in `submissions/<pr-author>/`, with an allowed name, and the pull request touches one task only.
2. Task 1: every line of `about.md` is filled in, the username matches the pull request's author, and the license link is a full link. Tasks 2 and 3: the 12 tests in `tests/` pass. The Task 2 tests also compare the student's answers with the real `git` on random files.
3. Every commit has a `Signed-off-by:` line.
4. Every heading in the pull request template has enough words under it, and the checklist is ticked.

Students run the same checks on their laptop with `python3 tools/check.py <username>`, except the description check.

## What the bot can't do for you

- **It can't tell who wrote the code.** A student who controls their own file can always find a way to fool a test, and an AI can write code that passes every test. The bot only tells you a pull request is worth a person's time. The review decides.
- **It can't stop copying.** Everything in a public repository is public, including the code inside open pull requests. So copying is handled by people: the "In my own words" section, the "explain any line" rule in `AI_POLICY.md`, and short viva questions in class.
- **It can't check the honesty of "How I used AI".** Read it, and ask about the claim they say they checked.

## How to review a pull request

Read in this order: the list of changed files, the description, the bot's result, and then the code.

1. **Files changed.** Every file must be inside `submissions/<author>/`. If anything else changed, especially anything in `.github/`, ask the student to take it out, and don't trust the green check until they do.
2. **Description.** Is "In my own words" theirs, and does it answer the question for that task? Is "How I used AI" filled in, with one checked claim?
3. **Bot.** If it failed, don't review the code yet. The bot's message already tells the student what to fix.
4. **Code.** Can a first-year read it? Are the names clear? Is there code the student can't have written without understanding the rule, or code that looks pasted?
5. **One question.** For Tasks 2 and 3, ask one question about one line, and wait for the answer before you approve. Pick a line that matters, such as the `+ 1` part of the header, the sort order, or the walk back through the table.

When everything is fine, approve, and squash merge.

### Comments that work

- "Your `tree_hash` passes, nice work. Can you tell me why you sort `files` before you build the entries? What would break if you didn't?"
- "The bot says commit `3fa21c0` has no sign-off. Run `git commit --amend -s --no-edit` and `git push --force-with-lease`, and it will go green."
- "In 'In my own words' you wrote what the code does. The question also asks why one letter changes the whole folder's id. Can you add two or three sentences about that?"
- "This pull request changes `tests/test_diff.py`. Please take that change out, and if you think the test is wrong, open an issue with the **Mistake in the lab** form. A good bug report counts as a contribution."
- "Thanks for the fix. Before I approve: which part of your code makes the 400-line test finish in time?"

Keep comments about the code, never about the person, as `CODE_OF_CONDUCT.md` asks.

## Handling a big class

- With 120 students and three tasks, expect about 360 pull requests. Share them between TAs by the last digit of the pull request number, or by label.
- Search queries help: `is:pr is:open review:none status:success` lists pull requests that passed the bot and still need a review.
- Use **Saved replies** in GitHub for the comments you type often.
- Students sometimes open their pull request from `main` instead of a branch. It still works, and the bot leaves them a note. Don't make them redo it.
- If a student's pull request touches two tasks, they made the new branch from their old task branch. The bot's message tells them how to fix it.

## Reference solutions

The reference solutions and the answers to the exercises are kept outside this repository, in the teacher key, because this repository is public. Don't commit them here, not even in a private branch: a branch in a public repository is public.

## Changing the lab

Change the lab through a pull request, like everyone else. The bot runs on your pull request too, and only checks that the Python files compile, because you are the owner. So before you merge a change to `tests/`, `tools/` or `starter/`, run the teacher key's script against your branch:

```bash
python3 /path/to/teacher-key/check_reference.py /path/to/open-source-lab
```

It prints `OK` when the reference solutions pass every test and the starter files fail every test with a clear `NotImplementedError` message. To check that the worked example still passes, run `python3 tools/check.py mishrsoumitra --task 1`.
