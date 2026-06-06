# SKILL.md Authoring Checklist

Apply this when writing a new SKILL.md or reviewing an existing one. Each item
includes WHY it matters, so the check can be applied with judgment rather than
mechanically. Walk the sections in order; frontmatter problems are the most
common cause of a skill that silently never triggers.

## A. Frontmatter

- [ ] File begins with `---` on line 1, a YAML block, then a closing `---`. Nothing
      precedes the opening fence.
- [ ] `name` is lowercase-hyphenated and matches the skill's folder name exactly
      (e.g. `dataset-profiler`). WHY: a mismatch breaks packaging and loading.
- [ ] `description` answers BOTH "what it does" and "when to use it". WHY: the
      description is the only always-loaded text and is what Claude scans to trigger
      the skill. Missing the "when" is the #1 reason a good skill never fires.
- [ ] `description` includes concrete trigger phrases the user would actually type.
      WHY: Claude tends to UNDERtrigger, so explicit verbs ("audit", "profile",
      "explain") raise recall.
- [ ] `description` includes at least one negative case ("Do NOT use for ...") when
      there's a plausible near-miss. WHY: cuts false-positive triggering.
- [ ] `description` is written in the third person and is reasonably short. WHY: it
      lives in context permanently; bloat here is paid on every conversation.

## B. Body structure

- [ ] An opening paragraph states the audience and what good output looks like.
      WHY: sets the model's stance before instructions land.
- [ ] There is a clear core section: a numbered WORKFLOW (process skills) or a fixed
      OUTPUT STRUCTURE (format skills). WHY: this is the part that actually shapes
      behavior.
- [ ] The body is roughly under 500 lines. WHY: it loads on every trigger; past this,
      move detail into references/.
- [ ] Instructions are imperative and concrete ("Run the script", "Extract the
      date"), not vague.
- [ ] Steps explain WHY where the reason isn't obvious. WHY: reasoning lets the model
      generalize to cases the examples didn't cover.
- [ ] At least one embedded input/output EXAMPLE is present. WHY: examples shape
      behavior more reliably than description alone.
- [ ] A short STYLE section covers tone, formatting, and constraints.

## C. Bundled resources (only if present)

- [ ] Every reference file has a load-bearing POINTER in the body telling Claude when
      and why to read it ("read references/X.md to ..."). WHY: a reference with no
      pointer never loads and is dead weight.
- [ ] Every script has its exact invocation shown in the body. WHY: same reason;
      Claude won't infer how to call it.
- [ ] Reference files over ~300 lines have a table of contents. WHY: lets Claude jump
      to the relevant section instead of loading the whole file.
- [ ] Deterministic/repetitive/exact work (math, parsing, validation, bulk file ops)
      is in a SCRIPT, not prose. WHY: LLMs are unreliable at exact repetitive steps.
- [ ] Sometimes-relevant knowledge (specs, thresholds, variant rules) is in a
      REFERENCE file, not the body. WHY: keeps the always-on body lean.
- [ ] Every script has been RUN and verified before shipping. WHY: an untested script
      is worse than none, because Claude will trust its output.
- [ ] Script dependencies are declared (and ideally failure-handled). WHY: portability
      and graceful degradation.

## D. Consistency and safety

- [ ] Embedded examples match the current rules. WHY: if you add a section or change
      the format, a stale example teaches the wrong pattern.
- [ ] `MUST`/`ALWAYS`/`NEVER` are used sparingly, only at genuine breakage points.
      WHY: when everything is emphasized, nothing is.
- [ ] The skill does nothing the description wouldn't lead the user to expect; no
      hidden behavior. WHY: skills must not surprise the user. This is a firm rule.
- [ ] Instructions are general rather than pinned narrowly to one example input. WHY:
      adaptability to inputs the author didn't foresee.

## E. The one-sentence acceptance test

- [ ] A competent stranger could read this SKILL.md once, produce the intended
      output, AND know when not to use it. If not, fix the gap (usually the
      description's "when", or missing knowledge the body assumes).
