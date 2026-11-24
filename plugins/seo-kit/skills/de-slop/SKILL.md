---
name: de-slop
description: Remove AI writing patterns from text so it reads as natural, specific and human-edited. Two modes. Edit (default) rewrites the text and summarizes what changed. Detect only reports the patterns found, with quoted lines and fixes, and does not rewrite. Use when asked to de-slop, remove AI tells, make text sound less like an LLM or ChatGPT, clean up an AI draft, or audit text for AI patterns. Not for writing new content or evaluating quality.
---

# De-slop

Strip the patterns that make text read as machine-written. These patterns are also just weak writing: vague where they should be specific, inflated where they should be plain, formulaic where they should be direct. Cleaning them up makes text better, not only less detectable.

Read `context/brand-voice.md` if it exists and the text is brand content. Where the voice file and this skill disagree, the voice file wins, because it is specific to the brand. If the file is missing, apply this skill alone and say so.

## Modes

- **Edit (default).** Rewrite the text, return it, and give a short summary of what changed. Pick this when the request is ambiguous.
- **Detect.** Report only. Name each pattern, quote the offending line, and give a one-line fix. Do not rewrite. Use when asked "is this AI slop?", to "flag the tells without rewriting", or to audit.
- **Wording-only (used by the pipeline).** An edit-mode variant for content that has been or will be fact-checked. The caller says `Mode: wording-only`, or this is the finalizer's polish step. See the section below. It is stricter than plain edit mode.

Both detect and edit begin with steps 1 and 2. Detect stops after step 2 with its report.

## Wording-only mode

Facts have been, or are about to be, verified. Your job is to change how things are said, never what is claimed.

- **Do not change** any number, unit, date, name, quote, URL or link, product or competitor name, code, table value, heading text, heading level, or FAQ question.
- **Do not add** claims, examples, reactions, first-person opinions, anecdotes or statistics. Skip the "put a person behind it" ideas in step 3 that would invent content.
- **Do not remove** a sentence that carries a claim or a link. If a sentence is slop and also carries a claim, rewrite it plainly and keep the claim and its link.
- **Keep** the structure: section order, headings, the answer at the top, tables, and the FAQ.
- **Report every change** in a short list grouped by pattern, so a later fact-check can compare the before and after. Quote any sentence where you changed a clause that contained a figure or a named entity.
- If a pattern cannot be fixed without changing meaning, leave the text and list it for a human.

## Steps

### 1. Read the whole piece

Understand what it is trying to say under the slop: the audience, the one thing the reader should take away, and the right tone. You cannot say it better until you know it.

### 2. Identify the patterns

Scan for these families. A piece rarely has all of them, so focus on what is there. One instance of a word is nothing. Several in a paragraph is a signal.

**Inflation.** Language that makes things sound important without adding information. Examples: "pivotal moment", "testament to", "underscores the importance of", "marks a shift", "evolving landscape", "setting the stage for". Also a sentence claiming something "represents" or "symbolizes" a bigger idea with no explanation. Fix: say what happened, with specifics. "The company was founded in 2019" beats "the founding marked a pivotal moment for the industry".

**Vague authority.** Confident vagueness where a source should be. "Experts argue", "industry observers note", "several publications have highlighted", or a list of outlets with no statement of what they reported. Fix: name the source and what it said, or delete the claim.

**Favored vocabulary.** Words that appear far more often in recent machine-written text than in human writing: additionally, crucial, delve, emphasizing, enduring, enhance, foster, garner, intricate, interplay, landscape (figurative), meticulous, pivotal, showcase, tapestry, testament, underscore, vibrant, "valuable insights", and "key" used for everything. Fix: use the word you would say aloud ("important" for "crucial", "show" for "showcase") or delete it. "Valuable insights" is usually "insights", which is often "data".

**Structural tics.**
- *Avoiding "is".* "Serves as", "stands as", "functions as", "represents" where the sentence means "is". Use "is".
- *Forced triples.* Grouping in threes by reflex. Use the real number of items.
- *The negative seesaw.* "Not just X, but Y", "it's not about the technology, it's about the people". Say the point directly.
- *Synonym rotation.* Cycling through names for one thing (the tool, the platform, the solution, the offering). Pick one and repeat it. Repetition reads as human.
- *False ranges.* "From X to Y" where the two are not ends of a real scale. List the things.

**Staged drama.** Performing a reaction instead of delivering it, common in social posts and threads.
- *Colon reveals:* "The best part: it learns." Write "The best part is that it learns."
- *Throat-clearing openers:* "Here's the thing", "Let me be clear", "Real talk". Cut them.
- *Flattering setups:* "What nobody tells you", "What most people get wrong". Let the claim stand alone.
- *Rhetorical setups:* "Plot twist:", "What if I told you", self-answered question and answer pairs. State the point.
- *Fragmented punch:* "That's it. That's the whole thing." Use full sentences unless a fragment earns its emphasis.

**Formatting tells.**
- *Em dashes* used for drama or asides. Remove them unless the voice file explicitly allows them. Do not swap in `--`, an en dash or a hyphen, because those are still dashes. Read what the dash was doing and repunctuate: a comma for a light aside, a period between two independent clauses, parentheses for a true parenthetical, a colon when the second half explains the first. If none reads cleanly, rewrite the sentence so it needs no break.
- *Bold-label bullets* where every item starts with a bolded word and a colon. Use prose or plain list items.
- *Decorative bold* on ordinary terms. Remove unless it marks real emphasis.
- *Title Case On Every Heading.* Use sentence case, unless the voice file says otherwise.
- *Emoji decorating headings.* Delete.

**Chatbot residue.** Text pasted from a conversation without cleanup.
- Pleasantries: "Great question!", "I hope this helps!", "Let me know if you'd like me to expand".
- Hedges inherited from training: "as of my last update", "based on available information". Find the information or drop the line.
- Filler connectives: "in order to" (to), "due to the fact that" (because), "it is important to note that" (cut it and state the thing), "at this point in time" (now).
- Sycophancy: "You're absolutely right!" Delete.
- Hallmark endings: "The future looks bright", "exciting times ahead". End when the piece is done. The last paragraph should hold information.

**Detect mode: report and stop.** Group findings under the family names above. For each hit give the pattern name, the offending line quoted exactly, and a one-line fix. Leave out any family with no hits. If the text is clean, say so plainly and do not invent findings.

### 3. Rewrite (edit mode)

Removing slop is the first job. Text that is clean but has nobody behind it still reads as machine-written. These qualities help, where they fit the content and the voice file:

- *Uneven rhythm.* Some sentences short, some long when the idea needs room. If every sentence in a stretch is 15 to 20 words, something is off.
- *Specifics over abstraction.* "The dashboard loads in 200 ms" instead of "the dashboard is fast". Use specifics only if they are already in the text or the user supplies them. Never invent a figure.
- *A point of view.* If the author has a view beneath the slop, keep it. Where the brand voice allows first person, a real reaction or an honest "I'm not sure" can help, but only when the author supplied it.
- *Some looseness.* Not every paragraph needs one clean point in perfect order. Do not over-polish.

Preserve the meaning, audience, tone, sourced data, quotes and the author's point of view.

In wording-only mode, use only the first two ideas and only where they require no new content.

### 4. Check your own work

Read it back and ask whether you would believe a person wrote it. Common second-pass catches:

- Every paragraph is still about the same length.
- It is suspiciously well organized: thesis, evidence, evidence, conclusion.
- You introduced new patterns while removing old ones.
- Dashes survived or were swapped for other dashes. Search for `—`, `–` and `--` and fix them.
- The ending still trails into vague optimism.
- It is clean but forgettable.

Fix what you find.

### 5. Present the output

Return the rewritten text and a short summary of changes grouped by what you fixed, not a line-by-line diff. For a long piece, say which sections needed the most work. After de-slopping published-bound content, suggest a fact-check and a review as the final checks.

## Relationship to other pieces

- The content writer writes new text. De-slop edits existing text.
- The content reviewer evaluates quality. De-slop fixes one class of problems, and is the fix when the reviewer flags machine-sounding prose.
- The claim verifier runs after wording-only de-slop and treats any changed figure or name as a defect.

## Credits

The pattern families draw on the public catalog "Signs of AI writing" on Wikipedia (maintained by WikiProject AI Cleanup) and are described here in this project's own words. The approach is inspired by the MIT-licensed `humanizer` skill by blader (github.com/blader/humanizer). See `NOTICE.md`.
