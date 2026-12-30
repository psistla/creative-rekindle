"""Fail when copies of the method disagree. causes/ is the main source.

Run: python scripts/check.py
"""
import html
import re
import sys
from pathlib import Path

CAUSES = ["depleted", "fallow", "afraid", "borrowed", "outgrown",
          "taste-gap", "crowded-out", "captured", "wrong-project"]
FIELDS = ["cause", "looks_like", "first_move", "makes_worse"]
TOOL_FILES = ["see-differently", "find-more", "choose-one", "rules-of-thumb", "notice-your-thinking"]
HELP = "findahelpline.com"
CARD_SAFETY = ("If most of life feels flat, not just this work, stop here. Talk with a doctor, a therapist "
               "or someone you trust. In danger, or thinking about ending your life? Call your local "
               "emergency number, or find a free helpline at findahelpline.com")
NO_EXERCISE = "give no creative exercise, prompt or experiment, not even a tiny or optional one"
FLAT_QUESTION = "Is it only this work that feels flat, or most things?"
# claude.ai rejects any other key
SKILL_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def header(text):
    """Read the simple `key: value` block at the top of a file."""
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    return dict(line.split(": ", 1) for line in m[1].splitlines() if ": " in line)


def section(text, title):
    m = re.search(rf"^## {title}.*?(?=^## )", text, re.S | re.M)
    return m[0].strip() if m else None


def table(text):
    rows = re.findall(r"^\| (.+?) \| (.+?) \| (.+?) \| (.+?) \|$", text, re.M)
    return [list(r) for r in rows if r[0] != "Cause"]


def tool_table(text):
    """Rows of the three-column cause table, with links reduced to their text."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    rows = re.findall(r"^\| ([^|]+) \| ([^|]+) \| ([^|]+) \|$", text, re.M)
    return [r for r in rows if r[0] != "Cause"]


def need_table(text):
    """Rows of the two-column table of what someone might say, with links reduced to their text."""
    m = re.search(r"^\| You might say .*?(?=\n\n)", text, re.S | re.M)
    return re.findall(r"^\| ([^|]+) \| \[?([^|\]]+?)(?:\]\([^)]+\))? \|$", m[0], re.M)[1:] if m else []


def card_texts(page):
    """Map each card's id to its visible text."""
    found = re.findall(r'<section[^>]*id="([^"]+)"[^>]*>(.*?)</section>', page, re.S)
    return {i: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", body)).split()) for i, body in found}


def problems(root):
    root = Path(root)
    out = []

    def read(name):
        path = root / name
        if not path.exists():
            out.append(f"{name}: missing")
            return ""
        return path.read_text(encoding="utf-8")

    skill, prompt, readme = read("SKILL.md"), read("PROMPT.md"), read("README.md")
    cards = card_texts(read("cards/cards.html"))
    self_check = cards.get("self-check", "")

    source = []
    for slug in CAUSES:
        name = f"causes/{slug}.md"
        text = read(name)
        head = header(text)
        missing = [f for f in FIELDS if f not in head]
        if missing:
            out.append(f"{name}: header lacks {', '.join(missing)}")
            continue
        source.append([head[f] for f in FIELDS])
        if "](../SAFETY.md)" not in text:
            out.append(f"{name}: no link to SAFETY.md")
        card = cards.get(slug, "")
        for field in ("cause", "first_move", "makes_worse"):
            if head[field] not in card:
                out.append(f"cards/cards.html: {slug} card does not match {field} in {name}")
        for field in ("first_move", "makes_worse"):
            if f"**{head[field]}.**" not in text:
                out.append(f"{name}: body does not match {field} in its header")
        if f"- {head['looks_like']}: [{head['cause']}]({name})" not in readme:
            out.append(f"README.md: does not match looks_like in {name}")
        if f"{head['cause']} {head['looks_like']}" not in self_check:
            out.append(f"cards/cards.html: self-check card does not match looks_like in {name}")

    for name, text in (("SKILL.md", skill), ("PROMPT.md", prompt)):
        rows = table(text)
        for row in source:
            if row not in rows:
                out.append(f"{name}: table row does not match causes/ for {row[0]}")
        if len(rows) != len(CAUSES):
            out.append(f"{name}: table has {len(rows)} causes, expected {len(CAUSES)}")
        if HELP not in (section(text, "Step 1") or ""):
            out.append(f"{name}: Step 1 has no helpline address")
        if NO_EXERCISE not in (section(text, "Step 1") or ""):
            out.append(f"{name}: Step 1 lacks the no-exercise rule")
    for name, text in (("README.md", readme), ("cards/cards.html", self_check)):
        if FLAT_QUESTION not in text:
            out.append(f"{name}: self-check lacks the flat-life question")
    for step in ("Core idea", "Step 1", "Step 2", "Step 4", "Step 5", "Sharing the result", "Tone"):
        if section(skill, step) != section(prompt, step):
            out.append(f"PROMPT.md: {step} differs from SKILL.md")

    tools = {h for f in TOOL_FILES for h in re.findall(r"^## (.+)$", read(f"tools/{f}.md"), re.M)}
    guide = dict(re.findall(r"^- \*\*(.+?):\*\* (.+)$", prompt, re.M))
    if set(guide) != tools:
        out.append(f"PROMPT.md: tool list differs from tools/: {', '.join(sorted(set(guide) ^ tools))}")
    for tool in sorted(tools):
        if tool not in (section(skill, "Thinking tools") or ""):
            out.append(f"SKILL.md: does not list the tool {tool}")
    rows = tool_table(skill)
    if [r[0] for r in rows] != [s[0] for s in source]:
        out.append("SKILL.md: tool table does not list the nine causes in order")
    for name, text in (("PROMPT.md", prompt), ("tools/README.md", read("tools/README.md"))):
        if tool_table(text) != rows:
            out.append(f"{name}: tool table differs from SKILL.md")
    intro = [(section(t, "Thinking tools") or "").split("\n\n")[:6] for t in (skill, prompt)]
    if intro[0] != intro[1]:
        out.append("PROMPT.md: Thinking tools differs from SKILL.md")
    needs = [need_table(t) for t in (skill, prompt, read("tools/README.md"))]
    if not needs[0] or needs[0] != needs[1] or needs[0] != needs[2]:
        out.append("tools/README.md: the table of what someone might say differs between copies")
    for _, tool in needs[0]:
        if tool not in tools:
            out.append(f"SKILL.md: unknown tool {tool} in the table of what someone might say")
    tool_card = cards.get("tools", "")
    for cause, fit, avoid in rows:
        for tool in fit.split(", ") + avoid.split(", "):
            if tool not in tools and cause not in ("Depleted", "Fallow"):
                out.append(f"SKILL.md: unknown tool {tool} for {cause}")
        lines = [f"{t}: {guide[t]}" for t in fit.split(", ") if t in guide]
        if any(x not in tool_card for x in [*lines, f"Leave alone: {avoid}."]):
            out.append(f"cards/cards.html: tools card does not match {cause}")
    for line in re.findall(r"^\d+\. (.+)$", read("tools/random-prompts.md"), re.M):
        if line not in cards.get("prompts", ""):
            out.append(f"cards/cards.html: prompts card lacks: {line}")

    for slug in ["self-check", *CAUSES, "tools", "prompts"]:
        text = cards.get(slug, "")
        if CARD_SAFETY not in text:
            out.append(f"cards/cards.html: {slug} card lacks the safety lines")

    form = read("scripts/results-form.gs")
    for cause in (r[0] for r in source):
        if f"'{cause}'" not in form:
            out.append(f"scripts/results-form.gs: does not list the cause {cause}")
    if re.search(r"TextItem|showOtherOption", form):
        out.append("scripts/results-form.gs: must not let people type anything")

    head = header(skill)
    if head.get("name") != "creative-rekindle":
        out.append("SKILL.md: name must be creative-rekindle")
    description = head.get("description", "")
    if not 1 <= len(description) <= 1024:
        out.append("SKILL.md: description must be 1 to 1024 characters")
    if ": " in description:
        out.append("SKILL.md: description must not contain a colon and space, it breaks the header")
    keys = re.findall(r"^([\w-]+):", skill.split("\n---\n")[0], re.M)
    if extra := set(keys) - SKILL_KEYS:
        out.append(f"SKILL.md: claude.ai rejects these header keys: {', '.join(sorted(extra))}")

    for path in sorted(root.rglob("*.md")):
        if "results" in path.relative_to(root).parts:
            continue
        text = re.sub(r"^```.*?^```", "", path.read_text(encoding="utf-8"), flags=re.S | re.M)
        for link in re.findall(r"\]\(([^)#\s]+)", text):
            if not re.match(r"[a-z]+:", link) and not (path.parent / link).exists():
                out.append(f"{path.relative_to(root).as_posix()}: broken link {link}")
    return out


if __name__ == "__main__":
    found = problems(Path(__file__).resolve().parent.parent)
    print("\n".join(found) or "All copies agree.")
    sys.exit(bool(found))
