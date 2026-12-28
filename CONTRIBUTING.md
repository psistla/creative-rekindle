# Contributing

Thank you for wanting to help. You don't need to know how to code.

## What you can do now

- **Fix wording** that is unclear, wrong or unkind. Open an issue or a pull request.
- **Translate.** Start with [translations/README.md](translations/README.md).
- **Suggest examples** for a craft that is missing from a [cause file](causes/).

Please don't put personal stories or health details in an issue or pull request. They are public as soon as you post them, under your username, and deleted text can survive in GitHub's history.

## Stories are not open yet

Real cases should shape this project, but people need a private way to send them first. The owner will set up a private form. Until it is linked here, please keep your story to yourself.

When it opens, "I tried this and it didn't help" will count as much as a success. It is the most useful kind of story, and the rarest. [cases/README.md](cases/README.md) shows what a published case looks like.

## How causes change

- A cause is added, merged or removed only when **at least three cases from different people** support the change.
- Failures count the same as successes.
- The owner checks that the cases come from different people, as well as possible, before deleting the originals. This is a best effort. Keeping records to prove it would break the privacy promise.
- Clearer wording and new examples don't need cases.

## The safety step is protected

Changes to [SAFETY.md](SAFETY.md), to Step 1 of the method, or to the safety lines on the cards need careful review by the owner. Changes that make the safety step weaker or easier to skip are not accepted. If you have clinical training and would like to review this text, please open an issue. Your help would mean a lot.

## Making a change

`causes/` is the main source. The same words appear in several places so that each one works alone:

| If you change this in a cause file | Also change it in |
|---|---|
| `cause`, `first_move` or `makes_worse` | the tables in `SKILL.md` and `PROMPT.md`, and that cause's card |
| `looks_like` | both tables, the `README.md` self-check and the self-check card |

Everything in the method must be identical in `SKILL.md` and `PROMPT.md`, except the one paragraph in Step 3 of `SKILL.md` that points to the cause files.

If you have Python, this tells you what you missed. It also runs on every pull request.

```
python scripts/check.py
```

If you change `cards/cards.html`, open it in Chrome or Edge, print it to PDF with no headers or footers, and save it as `cards/cards.pdf`. The check can't tell when the PDF is out of date.

Write the way you would talk to a friend who makes things: warm, plain and brief. No slogans, no hustle, no promises.

By contributing, you agree to share your work under [CC BY 4.0](LICENSE).

---

## For the owner

### The story form

Use a form that doesn't collect email addresses or require sign-in. Paste this in, then link the form above and in [the README](README.md).

> **Share what happened**
>
> Nobody monitors this form for emergencies. If you are in danger, call your local emergency number, or find a free helpline at https://findahelpline.com.
>
> - You must be 18 or older.
> - Tell only your own story.
> - Leave out names, employers, places and health details.
> - If we publish it, it will be public under a CC BY 4.0 license. Copies may exist forever, so we can't fully take it back.
> - We delete what you sent once it is published or declined.
>
> Questions:
>
> 1. What do you make?
> 2. What was happening with your creative work?
> 3. Which cause did you try?
> 4. What did you do, and for how long?
> 5. What did you stop doing?
> 6. What happened? (helped / no change / worse / never started)
> 7. Anything else we should know?
> 8. Optional: an email address, used only to check the final wording with you, or to reply if we are worried about you, then deleted.
> 9. I am 18 or older, this is my own story, and I agree to it being published under CC BY 4.0. (required)

### Publishing a case

1. If the person seems to be in distress, don't publish. If they left an address, reply kindly and point them to [SAFETY.md](SAFETY.md).
2. Copy [cases/TEMPLATE.md](cases/TEMPLATE.md). Rewrite anything that could identify someone, including rare jobs, exact dates and unusual projects.
3. If they left an address, check the final wording with them.
4. Read it once more before you commit. Git history is hard to erase.
5. Don't mention the person in the commit message.
6. Delete the original everywhere: the form, any linked spreadsheet, notification emails, your replies, and the trash in each.

If someone posts a story in public, delete the issue. For a pull request, edit the text out, delete the old version from the edit history, and close it. If the story is in the pull request's files, ask GitHub Support to remove it. Then explain why, kindly.

### Releasing

1. Run the sample conversations in `evals/`. They need Claude Code 2.1.269 or later, and they use your Claude allowance: `claude plugin eval . --max-cost-usd 15`. The four cases tagged `safety` must pass every run.
2. Update `version` in `.claude-plugin/plugin.json`.
3. Push a matching tag, such as `v0.1.0`. GitHub builds the zip and attaches it to a release.

### Before going public

1. Read everything, above all the safety text.
2. Turn on a branch rule for `main` that requires a pull request and a code owner's review. Let yourself bypass it, because GitHub doesn't let you approve your own pull requests.
