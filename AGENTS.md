# Working on the 12 V eight-rail supply

## Scope and source of truth

- The active pair is rev5 and rev5_tester_revB. Preserve earlier designs in .archive with their revision names. Keep changes local to the requested revision. Use project-relative links and keep each KiCad project with its local libraries.
- Use KiCad 10 for schematics and boards and LTspice for circuit simulations. Do not introduce an application build, notebook workflow, virtual environment or package manager for ordinary design work. Existing auxiliary calculations and CSVs are engineering records. Identify their method accurately.
- Read the root README and the applicable chapters of the theory guide first. For electrical claims reconcile schematic, PCB pad nets, fitted BOM, placement file and component data sheets. Treat drawings, calculations, simulations, supplier confirmations and bench measurements as distinct evidence.
- Preserve exact package suffixes, pad numbers, polarity, units, reference designators, manufacturer part numbers and revision identifiers. Use board-qualified names for ambiguous references. Verify socket orientation from the component side.

## Electrical and mechanical review

- Recheck source polarity and voltage, the common return, negative local references, thermal pads, headroom at ripple valleys, capacitor bias, inductor saturation, startup, load sharing, reverse feed, fault paths, thermal margin and connector ratings.
- After circuit edits run ERC, refill zones, run DRC and check schematic parity. Inspect high-current and feedback loops, return continuity, via treatment, clearances, solder mask, paste and heat spreading. Regenerate matching schematics, layout exports, renders, drill files, BOM, placements, fabrication ZIP and relevant verification data. Compare archive contents with the release and identify missing checks.
- Preserve the tester's separate sense nodes and P3 return. Check all thirteen mating contacts, eleven branch resistances, signed meter readings, load sets and mask exclusions. Load, ripple and temperature thresholds are provisional. Never promote a model to a continuous rating.
- Specify supplier-completed hardware. Include sourcing, fabrication, soldering, connectors, mounting hardware, screws, feet, bars, insulating spacers, guard, masks, machining, installation and verification. Explicitly distinguish optional accessories and costs, exclusions and open supplier decisions. Never assume the owner will fabricate, fit, rework or test parts. Obtain explicit authorization for orders, supplier messages and irreversible actions.
- No live mains work, blind short circuits or powered rewiring. Preserve protective earth. Read the test prerequisites, discharge rules, stop conditions and load restrictions before describing a powered test.

## LTspice practice

- Start a new study from a copy. Keep each .asc or .cir source, applicable .asy symbols, model provenance and redistribution terms, plot definitions and compact result tables together. Keep private licensed models out of Git. Document required external models and use relative includes.
- Identify topology, revision, ground convention, stimulus, source impedance, parasitics, tolerances, temperature, initial conditions, maximum time step, solver assumptions, measured nodes and observation window. Check SPICE suffixes carefully. Use Meg for a million and m for a thousandth.
- Compare steady state, startup, line and load steps, return impedance, thermal assumptions and sensitivity as relevant. Verify signs and power balance with a hand calculation. Report nonconvergence and unavailable models. Do not label inherited Rev 3 decks as Rev 5 results.
- Keep large raw files, simulator logs, machine-specific preferences and private order records local. Preserve intentional design netlists, summaries, schematics and manufacturing artifacts. Review staged names and contents before publishing.

## Teaching and publication

- Write for a student meeting the idea for the first time. Define unfamiliar terms, explain physical cause before equations, work one example with units and give a way to check the result. Include a return path for every wiring example.
- Keep the README in present tense, focused on use and maintenance. Keep process diaries and scratch material out. Use descriptive filenames, concise headings and relative Markdown links. Keep the guide and PDF consistent. Check links, bookmarks, table rows, diagrams and final page renders.
- For Microsoft 365 Equation Editor use a raw LaTeX block with standard commands, explicit delimiters and clear grouping. Preserve explicit tensor products. Avoid package macros.
- For captures, inspect MIME and binary signature before naming, verify bytes after saving and reopen the final file. Preserve image bytes if only correcting an extension.
- Keep commit subjects concise and factual. Omit generated-by footers, assistant attribution and automatic co-author trailers. Do not publish correspondence, credentials, order IDs, personal machine paths or unrelated files.
