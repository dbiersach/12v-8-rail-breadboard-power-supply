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

These instructions incorporate [humanizer](https://github.com/blader/humanizer) and [slop-mop](https://github.com/pliablepixels/slop-mop). They work on their own without installing, loading or enabling either skill. Follow the rules here even when you cannot access those repositories.

When editing a draft, read it in full and keep the author’s voice. Leave clear passages alone. If Dave asks for a review only, quote each passage that needs attention and explain the problem without rewriting the file or guessing who wrote it. Dave’s preference for smooth sentences takes priority over fixed word counts.

Use the same term for the same part throughout a document. Define abbreviations when they first appear. Give the conditions for a comparison and name the source of any claim that needs support. Report failed or skipped checks plainly. Never invent a measurement or imply that a calculation proves more than it does.

Before sending or publishing, look for sentences that could fit any project. Replace them with a specific detail the reader needs or leave them out. Remove introductions that repeat a heading, decorative emphasis and closing remarks that merely repeat the result.

Write in plain English and use the active voice. Address the reader as you or your when you explain how to do something. When a supplier or test engineer must do the work, name that person so the reader knows who is responsible.

Get to the point and give the reader enough detail to understand it. Cut filler without cutting the explanation. Vary sentence length and structure so related ideas flow naturally. Avoid strings of curt instructions, dramatic fragments and stilted phrasing. Read each paragraph aloud as you revise it. If you would feel awkward saying it to a student, rewrite it.

Give each heading a specific subject that readers can find in the contents. For example, “The Rev B resistive load tester” tells students which circuit they will study. When a component label might confuse them, explain it with an example. Both boards have a resistor labeled R1. On the supply, R1 forms part of the feedback circuit, while on the tester it draws current from the supply.

Use familiar words and simple grammar. Explain technical terms when readers first need them. Avoid clichés, jargon, advertising claims, stock AI phrases, inflated transitions, forced groups of three and contrived contrasts. Omit empty introductions such as “it is important to note” and “as we can see.” Start with the fact the reader needs.

Use simple punctuation. Never use any kind of dash in prose or headings, including hyphens, en dashes and em dashes. Reword the sentence when necessary. Avoid colons, semicolons, hashtags, emojis and asterisks. Preserve exact technical notation, including mathematical signs, part numbers, filenames, links, code and any syntax the file format requires.

State established facts directly. If a claim depends on an assumption, explain what that assumption is. Keep estimates, simulation results and measurements distinct. Before you finish, compare the revision with the source to make sure you preserved the meaning, units, limits, warnings, quotations and attributions.

## Teaching and publication

- Write for a student meeting the idea for the first time. Define unfamiliar terms, explain physical cause before equations, work one example with units and give a way to check the result. Include a return path for every wiring example.
- Keep the README in present tense, focused on use and maintenance. Keep process diaries and scratch material out. Use descriptive filenames, concise headings and relative Markdown links. Keep the guide and PDF consistent. Check links, bookmarks, table rows, diagrams and final page renders.
- For Microsoft 365 Equation Editor use a raw LaTeX block with standard commands, explicit delimiters and clear grouping. Preserve explicit tensor products. Avoid package macros.
- For captures, inspect MIME and binary signature before naming, verify bytes after saving and reopen the final file. Preserve image bytes if only correcting an extension.
- Keep commit subjects concise and factual. Omit automatic authorship notices, assistant attribution and coauthor trailers. Do not publish correspondence, credentials, order IDs, personal machine paths or unrelated files.
