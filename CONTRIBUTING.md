# Contributing

Thank you for wanting to help. You don't need to know how to code.

## What you can do now

- **Fix wording** that is unclear, wrong or unkind. Open an issue or a pull request.
- **Translate.** Start with [translations/README.md](translations/README.md).
- **Suggest a thinking tool.** Say what it is for, three or so steps, an example, when to skip it, which causes it fits, and who came up with it if you know. Write it in your own words, and don't copy published prompt cards. New tools don't need any evidence that they work, but they may be changed or removed later.
- **Suggest examples** for a craft that is missing from a [cause file](causes/).

Please don't put personal stories or health details in an issue or pull request. They are public as soon as you post them, under your username, and deleted text can survive in GitHub's history.

## Tell us if it helped

[This short form](https://docs.google.com/forms/d/e/1FAIpQLSfTSbU0po6KPe0_QAtxNE_LEGHyIbTLLWqGZKBaeI6jcTRtMQ/viewform) has four boxes to tick: which cause you tried, what happened, how long you tried it and what you make. There is nowhere to type and it doesn't ask who you are. "It didn't help" is the most useful answer, because it shows where the method is wrong.

We don't collect stories. They can hold private details, and what is published can't be fully taken back.

## How causes change

- A cause is added, merged or removed only when at least 20 answers about it, or about the causes it would replace, clearly point the same way.
- "No change", "worse" and "never started" count the same as "helped".
- The answers are anonymous, so we can't tell whether they come from different people. Treat the totals as a hint, and say so when you propose a change.
- Clearer wording and new examples don't need answers.

## The safety step is protected

Changes to [SAFETY.md](SAFETY.md), to Step 1 of the method, or to the safety lines on the cards need careful review by the owner. Changes that make the safety step weaker or easier to skip are not accepted. If you have clinical training and would like to review this text, please open an issue. Your help would mean a lot.

## Making a change

`causes/` is the main source. The same words appear in several places so that each one works alone:

| If you change this in a cause file | Also change it in |
|---|---|
| `cause`, `first_move` or `makes_worse` | the tables in `SKILL.md` and `PROMPT.md`, and that cause's card |
| `looks_like` | both tables, the `README.md` self-check and the self-check card |

Everything in the method must be identical in `SKILL.md` and `PROMPT.md`, except where `SKILL.md` points to the cause and tool files and `PROMPT.md` spells the tools out.

Tools live in `tools/`. If you add, rename or remove one, also change its line in `PROMPT.md`, the list in `SKILL.md` and the index in `tools/README.md`. The table that matches tools to causes is in `SKILL.md`, `PROMPT.md`, `tools/README.md` and on the tools card. The table that matches tools to what someone says is in `SKILL.md`, `PROMPT.md` and `tools/README.md`. The random prompts are also on a card.

If you have Python, this tells you what you missed. It also runs on every pull request.

```
python scripts/check.py
```

If you change `cards/cards.html`, open it in Chrome or Edge, print it to PDF with no headers or footers, and save it as `cards/cards.pdf`. The check can't tell when the PDF is out of date.

Write the way you would talk to a friend who makes things: warm, plain and brief. Skip the slogans, and don't promise results.

By contributing, you agree to share your work under [CC BY 4.0](LICENSE).

## For the owner

### The results form

[scripts/results-form.gs](scripts/results-form.gs) made the Google Form. You only need these steps to replace it.

1. Open [script.google.com](https://script.google.com) and choose **New project**.
2. Paste in the whole file, choose **Run**, and allow the permission it asks for.
3. Copy the form's link from the log. Open it in a private window to check that it works without signing in.
4. Replace the old link in `SKILL.md`, `PROMPT.md`, [the README](README.md) and "Tell us if it helped" above.

To see the totals, open the form in Google Forms and choose **Responses**. Never add a text box or an "Other" choice, because people would type private things into it.

If someone posts a story in public, delete the issue. For a pull request, edit the text out, delete the old version from the edit history, and close it. If the story is in the pull request's files, ask GitHub Support to remove it. Then explain why, kindly.

### Releasing

1. Run the sample conversations in `evals/`. They need Claude Code 2.1.269 or later, and they use your Claude allowance: `claude plugin eval . --max-cost-usd 15`. The six conversations tagged `safety` must pass every run.
2. Update `version` in `.claude-plugin/plugin.json`.
3. Push a matching tag, such as `v0.1.0`. GitHub builds the zip and attaches it to a release.

### Before going public

1. Read everything, above all the safety text.
2. Turn on a branch rule for `main` that requires a pull request and a code owner's review. Let yourself bypass it, because GitHub doesn't let you approve your own pull requests.
