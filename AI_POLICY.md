# AI Policy for This Lab

Open-source projects are writing rules about AI right now. Gentoo doesn't accept contributions made with AI tools, and NetBSD doesn't accept AI-generated code without written permission from its core team. Others, such as curl and the Linux kernel, accept AI help, but they ask you to say so, and they expect you to understand and defend every line you send. This lab follows the second kind of rule, and it adds one more: in Tasks 2 and 3, the AI is your tutor, not your typist.

## Task by task

| Task | AI allowed? | How |
| --- | --- | --- |
| Task 1 | No | You are reading a real project's LICENSE and CONTRIBUTING files. An AI can't read them for you; that is the point of the task. |
| Task 2 | Yes, as a tutor | Ask it to explain the rule Git follows. Write the code yourself. |
| Task 3 | Yes, as a tutor | Ask it to explain the idea of the algorithm. Write the code yourself. |

## What a tutor does, and what it doesn't do

You may ask the AI:

- "What bytes does Git put in front of a file before it hashes it?"
- "Explain the longest common subsequence with a small example."
- "My code gives this id, but `git hash-object` gives that one. What could be different?"
- "Here is my function. Is there a case where it gives the wrong answer? Don't fix it, just tell me the case."

You may not ask the AI:

- "Write `tree_hash` for me."
- "Complete this file." (Pasting the whole starter file and asking it to fill it in is the same thing.)
- To open a pull request, write commits, or reply to a reviewer for you. No AI agents on this repository.

## Test what the AI tells you

An AI will sometimes tell you something about Git that sounds right and is wrong. Every task page has a section called **Test the AI**, with a claim to check against the real `git` command. In your pull request, under **How I used AI**, write one thing the AI told you that you checked yourself, and how you checked it.

## Say what you used

Fill in **How I used AI** in the pull request template. Write "I did not use AI", or write which tool you used, what you asked it, and one claim you checked. Nobody loses marks for using AI the right way. Hiding it is what breaks the rule.

## You must be able to explain every line

A TA may pick any line of your code and ask you to explain it, in a comment or in class, without AI. If you can't explain it, the pull request isn't merged until you can. "In my own words" in the pull request must be written by you.

Why we are strict about this: maintainers of real projects are now receiving many pull requests that look fine and that the sender can't explain. Many of those maintainers are volunteers, and these pull requests cost them hours. The people who get trusted in open source are the ones who understand what they send.
