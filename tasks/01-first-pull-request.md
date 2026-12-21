# Task 1: Your First Pull Request

In this task, you will add one small file, `submissions/<your-username>/about.md`, and send it as your first pull request. The file is short, but the steps around it are the same steps you will follow in every open-source project for the rest of your career. It will take about 45 minutes.

You can't use AI for this task. You will read two files from a real project yourself, and that reading is the whole point of the task.

## Start with a question

Think of the last time you typed `pip install` or `npm install`, or downloaded VS Code. Somebody wrote that code, and it is their work. So who allowed you to use it, change it, or put it inside your own project? You didn't sign anything, and you didn't pay anything.

Write your answer in your notebook before you read further.

The answer is in a file called `LICENSE`. Almost every open-source project has one in its main folder.

## What a LICENSE file tells you

When somebody writes code, the law gives them the copyright, even if they never write the word "copyright" anywhere. If a project on GitHub has no license, you may read its code and fork it on GitHub, but you have no permission to copy it into your own work, change it or share it. A license is the author giving everyone that permission, in writing, with some conditions.

Licenses come in two broad families:

- **Permissive licenses**, such as MIT, BSD and Apache 2.0, let you do almost anything with the code, including putting it inside a product you sell, as long as you keep the copyright notice and the license text with it.
- **Copyleft licenses**, such as the GPL, let you do almost anything too, but if you share a changed version, you have to share your changes under the same license.

This lab uses the MIT License. Open the [LICENSE](../LICENSE) file of this repository now, and read it. It's only a few lines.

## What a CONTRIBUTING file tells you

A LICENSE tells you what you may do with a project's code. A CONTRIBUTING file tells you what the project asks of you when you want to give code back. It may ask you to open an issue before you start, to write tests, to sign off your commits, to follow a style, or to be patient with reviews. Maintainers close many pull requests only because the sender didn't read this file.

You'll usually find it in the main folder of the repository, or in a folder called `.github` or `docs`. It may be called `CONTRIBUTING.md`, `CONTRIBUTING.rst` or `CONTRIBUTING.txt`. Our lab has one too: read [CONTRIBUTING.md](../CONTRIBUTING.md) before you go on.

## Ex. 1. Pick a tool and find its two files

Pick one open-source tool or library that you have used yourself. It could be something you installed for a class, a VS Code extension, a Python library or a JavaScript framework. Don't pick NumPy, because we use it as the example below.

Find the tool's repository on GitHub, and then find its LICENSE file and its CONTRIBUTING file. Open both of them and read them. If the project has no CONTRIBUTING file anywhere, pick a different tool.

Write down these four things:

1. What is the name of the license? Look at the top of the LICENSE file. GitHub also shows it on the right side of the repository's main page, under **About**.
2. What is the full link to the LICENSE file? Click on the file and copy the address from the browser.
3. What is one thing the CONTRIBUTING file asks you to do, or not to do, when you send a pull request?
4. Did anything in either file surprise you? You'll need this for your pull request description.

## Ex. 2. Write your about.md

Make your folder, and a file called `about.md` inside it. Your folder name must be your GitHub username, spelt exactly as GitHub spells it.

```bash
mkdir -p submissions/<your-username>
```

Open `submissions/<your-username>/about.md` in your editor, and write these lines, with your own answers after each colon. Keep the words before each colon exactly as they are, because the bot reads them.

```markdown
# About me

- GitHub username: <your-username>
- A tool I use: <the tool you picked>
- Its license: <the name of its license>
- Link to its license file: <the full https:// link>
- One thing its CONTRIBUTING file asks: <a full sentence, in your own words>
```

### Worked example

This is how the file looks for NumPy. You can't copy this one, because NumPy is not allowed as your tool.

```markdown
# About me

- GitHub username: mishrsoumitra
- A tool I use: NumPy
- Its license: BSD 3-Clause
- Link to its license file: https://github.com/numpy/numpy/blob/main/LICENSE.txt
- One thing its CONTRIBUTING file asks: It asks you not to wait for an issue to be assigned to you, but to send your pull request, explain what you did and ask for a review.
```

You can see the same example in [submissions/mishrsoumitra/about.md](../submissions/mishrsoumitra/about.md).

## Ex. 3. Check it and send it

Run the checks on your laptop:

```bash
python3 tools/check.py <your-username>
```

When every check passes, follow steps 7 to 10 of the [README](../README.md#your-first-pull-request-step-by-step) to commit with sign-off, push, and open your pull request.

## What to write in "In my own words"

In your pull request description, the section **In my own words** needs at least 40 words. For this task, write what you learned from the two files you read. For example, you could write what the license lets you do with the tool, what it doesn't let you do, and which rule in the CONTRIBUTING file surprised you and why.

## Before you go

Think about these questions. You don't have to write the answers in your pull request.

1. You found a bug in your tool and fixed it on your laptop. Under its license, are you allowed to share your fixed copy with your friends? Do you have to share your fix with the project?
2. This lab uses the MIT License. When your pull request is merged, who is allowed to copy your `about.md`?
3. Why do you think a project would ask you to open an issue before you start working on a big change?
