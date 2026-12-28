# Working on the 12 V supply with eight rails

## Scope and source of truth

- Use rev5 for the supply and rev5_tester_revB for the tester. Preserve earlier designs in .archive with their revision names. Keep changes local to the requested revision. Use relative links within the project and keep each KiCad project with its local libraries.
- Use KiCad 10 for schematics and boards and LTspice for circuit simulations. Do not introduce an application build, notebook workflow, virtual environment or package manager for ordinary design work. Existing auxiliary calculations and CSVs are engineering records. Identify their method accurately.
- Read the root README and the applicable chapters of the theory guide first. Before making an electrical claim, check that the schematic, PCB pad nets, fitted BOM, placement file and component data sheets agree. Treat drawings, calculations, simulations, supplier confirmations and bench measurements as distinct evidence.
- Preserve exact package suffixes, pad numbers, polarity, units, reference designators, manufacturer part numbers and revision identifiers. If both boards use the same reference, include the board name. Verify socket orientation from the component side.

## Electrical and mechanical review

- Recheck source polarity and voltage, the common return, negative local references, thermal pads, headroom at ripple valleys, capacitor bias, inductor saturation, startup, load sharing, reverse feed, fault paths, thermal margin and connector ratings.
- After you edit a circuit, run ERC, refill zones, run DRC and check schematic parity. Inspect the feedback paths and any loops that carry high current. Check return continuity, via treatment, clearances, solder mask, paste and heat spreading. Regenerate matching schematics, layout exports, renders, drill files, BOM, placements, fabrication ZIP and relevant verification data. Compare archive contents with the release and identify missing checks.
- Preserve the tester's separate sense nodes and P3 return. Check all thirteen mating contacts, eleven branch resistances, signed meter readings, load sets and mask exclusions. Load, ripple and temperature thresholds are provisional. Never use a simulation alone to assign a continuous rating.
- Require the supplier to deliver fully assembled and tested hardware. Include sourcing, fabrication, soldering, connectors, mounting hardware, screws, feet, bars, insulating spacers, guard, masks, machining, installation and verification. List optional accessories and their costs separately. Identify any exclusions and decisions the supplier still needs to make. Never assume the owner will fabricate, fit, rework or test parts. Obtain explicit authorization for orders, supplier messages and irreversible actions.
- No live mains work, blind short circuits or powered rewiring. Preserve protective earth. Read the test prerequisites, discharge rules, stop conditions and load restrictions before describing a powered test.

## LTspice practice

- Start a new study from a copy. Keep each .asc or .cir source, applicable .asy symbols, model provenance and redistribution terms, plot definitions and compact result tables together. Keep private licensed models out of Git. Document required external models and use relative includes.
- Identify topology, revision, ground convention, stimulus, source impedance, parasitics, tolerances, temperature, initial conditions, maximum time step, solver assumptions, measured nodes and observation window. Check SPICE suffixes carefully. Use Meg for a million and m for a thousandth.
- Compare steady state, startup, line and load steps, return impedance, thermal assumptions and sensitivity as relevant. Verify signs and power balance with a hand calculation. Report nonconvergence and unavailable models. Do not label inherited Rev 3 decks as Rev 5 results.
- Keep large raw files, simulator logs, application preferences and private order records out of Git. Preserve intentional design netlists, summaries, schematics and manufacturing artifacts. Review staged names and contents before publishing.

## Writing style

Apply the following rules automatically whenever you write, edit or review prose in this project. They cover every reply, README, guide, report, email, commit message, issue, review and pull request description. Use them as you draft and again before you deliver the text. Never wait for Dave to request a style check, name a skill or run a command.

These rules draw on [humanizer](https://github.com/blader/humanizer), [slop-mop](https://github.com/pliablepixels/slop-mop), [Peter Yang’s No AI Slop guide](https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/SKILL.md) and his [editing checklist](https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/eval.md). Apply the rules below even when offline. They require no installation or separate prompt. This project’s stricter punctuation and safety rules take precedence.

### Editing and review

Read the full draft before editing. Identify the intended reader, where the text will appear and what the reader needs to understand or do. Use the project context first. Ask a focused question if missing information would change the meaning of the edit.

Make the smallest change that solves each problem. Leave clear passages alone. Preserve the author’s vocabulary, rhythm, humor, opinions and genuine uncertainty. Keep an aside when it explains a design choice or gives the reader useful context. Keep the original order unless it makes the explanation hard to follow. Dave’s preference for smooth sentences takes priority over fixed word counts.

For a review only, quote each passage that needs attention, name the pattern, explain its effect and suggest a brief fix. Stop there. Never rewrite the draft, assign a score or guess who wrote it.

### Evidence and explanations

Use the same term for the same part throughout a document. Define abbreviations when they first appear. Give the conditions for a comparison and name the source of any claim that needs support. Report failed or skipped checks plainly. Never invent a measurement or imply that a calculation proves more than it does.

Keep useful numbers and examples when you shorten a passage. If a sentence could fit any project, replace it with a fact the reader needs or leave it out. For example, explain that a missing P3 connection can leave all seven idle voltages looking correct. That tells the engineer why the return needs a separate check.

Avoid appeals to unnamed experts and claims about what most people overlook. Cite the drawing, data sheet, test record or simulation that supports the claim. Flag missing evidence. Never add an opinion, statistic, quotation or anecdote on the author’s behalf.

### Sentences and word choice

Write in plain English and use the active voice. Address the reader as you or your when you explain how to do something. When a supplier or test engineer must do the work, name that person so the reader knows who is responsible.

Use direct verbs. Write “the engineer measured the voltage” in place of “the engineer performed a voltage measurement.” Use “is” and “has” when they fit. Keep a familiar technical term even if it appears twice. Say who made a decision and describe what the circuit does physically.

Lead with the fact the reader needs when the introduction adds nothing. Cut questions that merely set up their own answers, dramatic reveals, forced contrasts, strings of negatives and groups of three chosen for rhythm. Omit commentary that tells readers how impressive or obvious a result is. Cut trailing phrases such as “highlighting the importance of filtering” unless they explain an actual consequence.

Use familiar words and simple grammar. Avoid jargon, clichés, advertising claims, inflated transitions and stock AI phrases. Omit empty introductions such as “it is important to note” and “as we can see.” Drop words such as “simply,” “actually” and “just” when they add nothing. Keep qualifications that describe real uncertainty or a limit on what the evidence supports.

Do not use the following expressions in original prose. Treat spelling variants alike. Preserve direct quotations, exact names and technical identifiers.

- Replace vague action words such as “utilize,” “leverage,” “harness,” “facilitate,” “empower,” “foster,” “streamline,” “elevate,” “supercharge,” “embark” and “delve” with the specific action.
- Replace labels such as “robust,” “transformative,” “intricate,” “meticulous,” “multifaceted,” “paramount,” “cutting edge” and “ever evolving” with the property, test or change you mean.
- Omit grand metaphors and slogans such as “beacon,” “realm,” “tapestry,” “game changer,” “paradigm shift,” “this is huge” and “this changes everything.”

### Structure and punctuation

Give each heading a specific subject that readers can find in the contents. For example, “The Rev B resistive load tester” tells students which circuit they will study. When a component label might confuse them, explain it with an example. Both boards have a resistor labeled R1. On the supply, R1 forms part of the feedback circuit, while on the tester it draws current from the supply.

Explain unfamiliar terms when readers first need them. Use a list for steps or alternatives and a table for values readers need to compare. Keep connected explanations in paragraphs. Remove decorative emphasis, headings that interrupt a short thought and introductions that repeat a heading. Keep safety warnings where the reader needs them, even when they repeat an earlier precaution.

Use simple punctuation. Never use any kind of dash in prose or headings, including hyphens, en dashes and em dashes. Reword the sentence when necessary. Avoid colons, semicolons, hashtags, emojis and asterisks. Preserve exact technical notation, including mathematical signs, part numbers, filenames, links, code and any syntax the file format requires.

### Final check before delivery

Read each paragraph aloud as you revise it. Break up tangled sentences and keep longer ones that flow naturally. Check for repeated openings, identical paragraph shapes, abrupt fragments and strings of curt instructions. If you would feel awkward saying it to a student, rewrite it. End with the last useful fact or next action. Cut slogans and conclusions that merely repeat the result.

State established facts directly. If a claim depends on an assumption, explain what that assumption is. Keep estimates, simulation results and measurements distinct. Before you finish, compare the revision with the source to make sure you preserved the meaning, units, limits, warnings, quotations and attributions.

Check that the author would recognize the voice and that the reader can follow the reasoning. Correct any problems and repeat the check. For an editing request, deliver the complete revision in the requested format. Briefly explain what changed and why in the reply, including any reorganization. Keep that explanation out of the document unless Dave requests it.

## Teaching and publication

- Write for a student meeting the idea for the first time. Define unfamiliar terms, explain physical cause before equations, work one example with units and give a way to check the result. Include a return path for every wiring example.
- Keep the README in present tense, focused on use and maintenance. Keep process diaries and scratch material out. Use descriptive filenames, concise headings and relative Markdown links. Keep the guide and PDF consistent. Check links, bookmarks, table rows, diagrams and final page renders.
- For Microsoft 365 Equation Editor use a raw LaTeX block with standard commands, explicit delimiters and clear grouping. Preserve explicit tensor products. Avoid package macros.
- For captures, inspect MIME and binary signature before naming, verify bytes after saving and reopen the final file. Preserve image bytes if only correcting an extension.
- Keep commit subjects concise and factual. Omit automatic authorship notices, assistant attribution and coauthor trailers. Do not publish correspondence, credentials, order IDs, personal machine paths or unrelated files.
