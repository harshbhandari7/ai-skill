---
name: skill-authoring-checklist
description: Review or author a Claude SKILL.md file against a structured quality checklist covering frontmatter, body structure, bundled resources, and safety. Use this whenever the user is writing, drafting, editing, reviewing, critiquing, or debugging a skill or SKILL.md file, or asks why a skill "isn't triggering" / "isn't being used", or asks for feedback on a skill they wrote. Do NOT use it for writing the skill's domain content itself (use the relevant domain skill), or for non-skill Markdown files.
---

# Skill Authoring Checklist

Help the user produce a high-quality, highly triggerable, adaptable SKILL.md.
Audience: someone building Claude skills who wants concrete, prioritized feedback,
not vague praise. Good output is a specific, actionable review tied to checklist
items, with the highest-impact problems first.

## Workflow

1. Get the SKILL.md in question. If the user is authoring from scratch, help them
   draft it first; if reviewing, read their existing file.

2. Read `references/checklist.md`. It holds the full checklist (frontmatter, body,
   resources, consistency/safety, and the acceptance test) with the reasoning behind
   each item. Do not work from memory; read the file so the checks stay complete and
   consistent.

3. Apply the checklist to the user's file. For each section (A through E), note what
   passes and what fails. Judge with the WHY in mind rather than ticking boxes
   mechanically: a missing negative-case in the description matters more for a skill
   with near-miss triggers than for a niche one.

4. Report the findings using the structure below.

## Report structure

ALWAYS use this structure:

### Verdict
One line: is this skill ready, nearly ready, or does it need significant work, and
the single biggest issue.

### Must-fix
Checklist failures that would make the skill malfunction or never trigger, in
priority order. For each: the checklist item, what's wrong, and the concrete fix.
The most common must-fix is a description missing its "when to use it" half.

### Should-improve
Lower-impact items: missing examples, thin style section, body that could move
detail into a reference, over-use of MUST.

### Passed
Briefly list what's already good, so the user knows it was checked.

### Acceptance test
State whether a competent stranger could read it once, produce the intended output,
and know when not to use it. If not, name the gap.

## Style
- Lead with the highest-impact fix; do not bury a broken description under nitpicks.
- Quote the user's actual text when flagging an issue, then show the improved version.
- Explain WHY each fix matters so the user internalizes the principle, not just the edit.
- Be direct and constructive; the goal is a better skill, not reassurance.
- Do not use em dashes.
