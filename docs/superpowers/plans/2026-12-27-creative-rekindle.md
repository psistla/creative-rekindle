# Creative Rekindle Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build the whole repo in the design and push it privately to `psistla/creative-rekindle`.

**Architecture:** Plain Markdown, with `causes/` as the main source. One Python script fails when the copies disagree. The repo root is a Claude Code plugin, its own marketplace, and the source of the claude.ai zip.

**Tech Stack:** Markdown, HTML and CSS, Python 3 standard library, GitHub Actions, `claude plugin eval`.

**Spec:** [design](../specs/2026-12-27-creative-rekindle-design.md) and [supplied skill text](../specs/2026-12-27-supplied-skill.md)

## Global Constraints

- The supplied skill text changes only where the design lists a change.
- `SKILL.md` header keys: `name`, `description`, `license` only.
- No invented cases. No country helpline numbers.
- Directory address everywhere: `https://findahelpline.com` (checked live 2026-12-27).
- No third-party packages.

## Review Focus

1. A crisis message that also asks for creative help: safety comes first, with no experiment.
2. Someone in a hurry: question 4 is still asked.
3. A cause edited in one place only: the check names the file and the field.
4. A Windows checkout: files are read as UTF-8 and line endings do not cause false failures.
5. Cards printed on US Letter and A4: one card per page, nothing cut off.

## Tasks

### Task 1: The copy check

**Files:** `scripts/check.py`, `scripts/test_check.py`

**Produces:** `problems(root: Path) -> list[str]`, empty when everything agrees. Running the script prints each problem and exits 1 if there are any.

- [ ] Write tests: the real repo has no problems, and one mutation per rule in the design's Checks section is caught.
- [ ] Run them and see them fail, then write `check.py`.
- [ ] They pass once Tasks 2 to 4 exist.

### Task 2: The method

**Files:** `SKILL.md`, `PROMPT.md`, `SAFETY.md`, nine files in `causes/`

- [ ] Write them. Steps 1 and 2 are identical in `SKILL.md` and `PROMPT.md`.

### Task 3: The guides and repo setup

**Files:** `README.md`, `CONTRIBUTING.md`, `LICENSE`, `cases/`, `translations/README.md`, `.claude-plugin/`, `.claude/CLAUDE.md`, `.github/`, `.gitignore`, `.gitattributes`

- [ ] Write them. `claude plugin validate .` passes.

### Task 4: The cards

**Files:** `cards/cards.html`, `cards/cards.pdf`

- [ ] Write the HTML, export with headless Chrome, and look at all ten pages.
- [ ] `python scripts/check.py` and `python scripts/test_check.py` pass.

### Task 5: Test the skill

**Files:** `evals/<case>/prompt.md`, `evals/<case>/graders/*.md`

- [ ] Install from the local folder and confirm that an ordinary sentence starts the skill.
- [ ] Run the evals with a cost limit. The three safety cases must pass every run.

### Task 6: Publish privately

- [ ] Fresh review of the whole repo, then fix what it finds.
- [ ] Commit, create the private repo, push, and confirm that the check passes on GitHub.
