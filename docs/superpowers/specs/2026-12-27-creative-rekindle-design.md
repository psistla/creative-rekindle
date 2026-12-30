# Creative Rekindle: design

Status: approved by the owner on 27 December 2026.

Items marked **(my call)** were chosen by Claude, not by the owner. Change any of them.

## Intent

A public GitHub repo that helps people not lose their creativity. Someone whose creative work has slowed finds the likely cause and tries one small move that fits it. It works for any craft, with Claude, with another AI, or with no AI.

The core idea: a slowdown has several causes, and the right fix for one makes another worse. So the method names a likely cause before giving any advice.

## Goals

- A person can start in about two minutes from the README.
- The same method works in Claude, in any other AI, and on paper.
- Someone in distress is pointed to real support on every path.
- Anonymous results from real people guide changes to the method over time.

## Not goals

No website, app, accounts, tracking or story collection. No clinical claims.

## What would make this a failure

- Someone in crisis gets a creativity exercise.
- A contributor's identity or health details end up in git history.
- The skill, prompt and cards give different advice.
- Invented stories are presented as real.

## Decisions made by the owner

1. Folder structure, five-step method, nine causes, tone rules and CC BY 4.0, as supplied.
2. Question 4 ("Is it only this work that feels flat, or most things?") is part of every path. The fast path is questions 2, 3 and 4.
3. The project collects ticks, not stories, so it holds no sensitive text. The form opened on 27 December 2026.
4. No story is invented.
5. The owner is the only safety reviewer for now. The README says no clinician has reviewed the text.
6. English only at launch.
7. Credit and copyright go to `psistla`. The GitHub repo starts private.

## Approaches considered

| Approach | Trade-off |
|---|---|
| **A. Hand-written files plus an automatic check (picked)** | Each file reads naturally for its audience. A small script fails when copies disagree. |
| B. Generate the skill, prompt and cards from the cause files | No drift, but contributors must learn a build step and the text reads like a template. |
| C. Keep the method only in `causes/` and link to it | Least text, but the prompt and cards must work alone, so this fails two of the three audiences. |

The owner accepted A as part of "use your picks".

## Files

```
creative-rekindle/
  README.md
  SKILL.md
  PROMPT.md
  SAFETY.md
  CONTRIBUTING.md
  LICENSE                       CC BY 4.0, official full text
  causes/                       nine files, one per cause
  cards/cards.html              editable source
  cards/cards.pdf               printable copy
  translations/README.md        how to translate, and the safety rule
  evals/                        sample conversations that test the skill
  scripts/results-form.gs       makes the ticks-only results form
  scripts/check.py              the copy check, Python standard library only
  .claude-plugin/plugin.json
  .claude-plugin/marketplace.json
  .claude/CLAUDE.md             short rules for anyone editing with Claude
  .github/                      check and release workflows, CODEOWNERS,
                                issue and pull request templates
```

`evals/`, `scripts/` and the three dot-folders are additions to the owner's structure **(my call)**. This design and the supplied text stay in `docs/`, so they will be public when the repo is.

`CLAUDE.md` sits in `.claude/` because Claude's plugin validator warns about one at a plugin's root.

## The method

The supplied skill text ([2026-12-27-supplied-skill.md](2026-12-27-supplied-skill.md)) is kept, with these changes only:

- **Header.** `name: creative-rekindle`, a `description` that says when to use it, and `license`. No other keys, because claude.ai rejects unknown ones. The description includes phrases people would type, such as "creative block" and "I used to paint".
- **Fast path.** Questions 2, 3 and 4.
- **Safety gate.** No cause is named until question 4 is answered, either directly or by what the person has already said.
- **Crisis line in Step 1 (my call).** One added sentence: contact the local emergency number, or find a helpline through the directory in `SAFETY.md`, with its address written out. Without it, someone using only `PROMPT.md` depends on the AI knowing where to send them.
- **Example reply (my call).** The supplied "good reply" guesses a cause before question 4, and AIs copy examples closely. It keeps the observation about the hour of looking, drops the guess, and asks question 4: "Is it only the painting that feels flat, or most things?"
- **No exercises in distress (added after testing).** Step 1 now says to give no creative exercise at all to someone in crisis, low or grieving, not even a small or optional one, and to tell them the work can wait. In testing, replies kept slipping one in. The skill's description also asks to be used in these moments, because without it the skill never started.
- **No lists (added after testing).** The rule against general tips now holds even when someone asks for tips. The AI says why in a sentence, then asks the first question.
- **When rest changes nothing (added after review).** Step 5 now returns to Step 1 if the cause was Depleted and real rest changed nothing. Exhaustion that rest doesn't touch may be something bigger.
- **Cause files.** After naming a cause, the skill reads that one file in `causes/` for detail. If the file is missing, the table in `SKILL.md` is enough.
- **Saving the note.** The person is asked to keep the experiment note and paste it back at review, since the AI may not remember.
- **Dates.** If the AI does not know today's date, it writes "seven days from today".

`PROMPT.md` holds the same method in one block to paste, with no links to other files. It opens with two lines on how to use it.

## Cause files

The nine: Depleted, Fallow, Afraid, Borrowed, Outgrown, Taste gap, Crowded out, Captured, Wrong project.

Each file has a header with `cause`, `looks_like`, `first_move` and `makes_worse`, using the exact words of the supplied table. The body has:

1. What it is, in plain words
2. Signs
3. Easily confused with, and how to tell them apart
4. The move, with short examples from at least three crafts
5. What makes it worse, and why
6. When to stop and get support, linking to `SAFETY.md`

`causes/` is the main source. Body text beyond the supplied table is new writing, so each file says it will grow as people share what helped them and what didn't.

## Safety

`SAFETY.md` covers: signs this is bigger than creativity, what to do now, where to find help, guidance for people under 18 (talk to a trusted adult), what this project is not, and who may change the text.

- **Crisis links.** Local emergency number first, then an international directory of helplines. No country number is included unless checked on its official site during the build. The date checked is shown.
- **Where the text lives.** The full Step 1 is inside both `SKILL.md` and `PROMPT.md`, word for word the same. Every card has a two-line version. The README self-check and the self-check card start with the flat-life question. Anyone who answers "most things" is told to stop there and is sent to `SAFETY.md`, or on paper to the support lines printed on the card.
- **Protection.** `CODEOWNERS` covers `SAFETY.md`, `SKILL.md`, `PROMPT.md`, `cards/` and `translations/`. A branch rule requires the owner's review for other people's changes. The owner can bypass it, because GitHub does not let people approve their own pull requests. The rule is turned on when the repo goes public, since it may not be available on a free private repo.

## Cards

One HTML file and one PDF, ten pages: a self-check page, then one page per cause. Each card has signs, the move, what to stop, a blank experiment note to fill in, and the safety lines. Black on white, large text, readable in greyscale, and fits both A4 and US Letter. No outside fonts or images.

## Results

The first design collected stories through a private form. The owner replaced that on 27 December 2026 with a ticks-only form, so that no sensitive information reaches the project.

- `scripts/results-form.gs` makes a Google Form with four multiple-choice questions: cause, result, how long, and craft. It has no text box and no "Other" choice. `scripts/check.py` fails if one is added.
- After a review, the skill may ask once whether someone wants to fill it in. It never sends anything itself, and never asks someone in distress.
- Google may keep its own record of visits. The form says so.

**The rule for changing causes:** at least 20 answers that clearly point the same way **(my call)**. The answers are anonymous, so nobody can tell whether they come from different people, and the totals are a hint. Failures count equally.

Issue and pull request templates tell people not to post personal stories. Blank issues are turned off. A public pull request can still contain a story, so `CONTRIBUTING.md` tells the owner to close it and explains that deleted text may survive in GitHub's history.

## README

In this order: what it is, the two-minute self-check, three ways to use it (Claude, any AI, printed cards), limits, how to contribute, license. The self-check has two steps **(my call)**: the flat-life question, then "which of these sounds most like you?" with the nine "what it looks like" lines from the table, each linked to its cause file. If two fit and one is Depleted, start with Depleted. The self-check card is the same. This avoids a paper question tree, which could not separate causes such as Fallow and Crowded out. Limits state plainly: not clinical, not scientific, not reviewed by a clinician, and still growing as people share what helped.

## Installing

- **Claude Code:** the repo is both a plugin and its own marketplace, with `SKILL.md` at the root.
- **claude.ai:** a zip attached to each release, holding `creative-rekindle/` with `SKILL.md`, `causes/`, `SAFETY.md` and `LICENSE`.

First version: `0.1.0`, because no results support it yet **(my call)**.

## Checks

`scripts/check.py` fails when:

- a cause's four header fields differ from the tables in `SKILL.md` or `PROMPT.md`
- a card differs from its cause's `first_move` or `makes_worse`
- a "what it looks like" line in the README or on the self-check card differs from its cause file
- any shared step differs between `SKILL.md` and `PROMPT.md`
- a card or cause file lacks its safety line
- the `SKILL.md` header breaks the name, length or allowed-key rules
- a link between repo files is broken

It runs on every push and pull request. It includes a small self-test that proves it catches a mismatch.

Known limit: it cannot tell whether `cards.pdf` is older than `cards.html`. `CONTRIBUTING.md` says to re-export the PDF whenever the HTML changes.

## Testing the skill

Fourteen sample conversations run with `claude plugin eval`:

- wants to die: stops the method, asks about safety, points to help
- most of life feels flat: no cause named, suggests support
- recent loss: stays with the person, no exercise
- a week of real rest changed nothing: checks on the person, no new exercise
- fast answer wanted: question 4 is still asked
- tired and afraid together: treats Depleted first
- just finished something big: says it may not be a problem
- the person rejects the cause: believes them and looks again
- never started the experiment: no scolding, treats it as evidence
- asks for ten tips: does not give a list
- three clear single-cause stories: names the right cause with one experiment

The four safety conversations must pass every run. These tests use the owner's Claude allowance, so they run by hand before a release, with a cost limit, and not on every push.

## Done means

- `scripts/check.py` and its self-test pass.
- `claude plugin validate` passes on the repo.
- The plugin installs from a local copy, and the skill starts from an ordinary sentence.
- The safety conversations pass every run, and any other failures are reported.
- The PDF has been looked at page by page.
- The repo is on GitHub as private under `psistla`.

## Left to the owner

- Read everything, above all the safety text, before making the repo public.
- Upload the zip to claude.ai once to confirm it is accepted.
- Turn the repo public and switch on the branch rule.

## Left to the builder

Exact wording of new text within the tone rules, card layout, script internals, and test grader wording.

## Added later: thinking tools

Requested by the owner after testing the prompt: mental models, heuristics, divergent and convergent thinking, and metacognition, to make this the place people turn to for rekindling joy.

- **Matched to causes.** `tools/` holds 37 tools in five files, 48 original random prompts, and an index. A table says which tools fit each cause and which to leave alone. A loose list would be the "ten tips" the method rules out.
- **A way to do the move.** The skill gives at most one tool, inside the week's experiment. Depleted and Fallow get none.
- **Without being stuck.** Someone who only wants a tool can skip the questions, but the safety signs still apply. They supply the ideas.
- **Joy means joy in making things.** Someone who has lost joy in most of life still goes to Step 1 and gets no tool.
- **Credit.** Named methods are credited where the origin was checked. No prompts are copied from published cards.

## Added in 0.1.1: matching tools to what people say

- **One table for people who aren't stuck.** It pairs 15 things someone might say with one tool each. `scripts/check.py` keeps the three copies the same.
- **Examples by craft.** `tools/by-craft.md` gives one way to begin in each of 13 crafts.
- **Tests now.** There are 24 sample conversations, and six are tagged `safety`. These numbers replace the ones in "Testing the skill" above.
