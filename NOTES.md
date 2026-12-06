# NOTES — Quantum One-Liner Sprint

Concept: a quantum computer as a customer-support / helpdesk agent. It has
"already tried turning it off and on again" in every universe, and reports
the fix worked in 47% of them. First-person quantum voice, one concrete
scene (a user calling support), one surprising turn: the support agent
applies quantum logic literally to the troubleshooting script and the HUMAN
ends up confused — the ticket is both resolved and still open, and the caller
is told to reboot their router in the other 53% of universes.

Avoided: the obvious Schrödinger's-cat-is-both-alive-and-dead gag, "in two
places at once", entangled-with-my-ex, generic superposition puns.

## Iterations (char count excludes nothing; byte count is UTF-8)

v1 — 197 chars, 199 bytes
"Thanks for calling quantum support — I've already tried turning it off and on again in every universe, and the good news is it worked in 47% of them, so your ticket is both resolved and still open."
Note: core idea lands, but under budget and the "good news" softens the turn.

v2 — 208 chars, 210 bytes
"Hi, this is quantum tech support. I've already tried turning it off and on again in every universe — it worked in 47% of them, so I'm closing your ticket and also leaving it open. Please hold while I do both."
Note: stronger opening ("Hi, this is..."), "do both" is a nice beat, still short.

v3 — 209 chars, 211 bytes
"Welcome to quantum tech support, where I've already tried turning it off and on again in every universe: it fixed your problem in 47% of them, so your ticket is now resolved — and also still open. Please hold."
Note: "Welcome to" is weaker than "Hi, this is"; "Please hold" is filler.

v4 — 218 chars, 220 bytes
"Hi, this is quantum tech support. I've already tried turning it off and on again in every universe — it worked in 47% of them, so your ticket is resolved and also still open. Please reboot your router in the other 53%."
Note: the router-in-the-other-53% instruction is the second inversion — the
human now has homework in universes they can't reach. Good, keep.

v5 — 254 chars, 256 bytes
"Hi, this is quantum tech support. I've already tried turning it off and on again in every universe — it worked in 47% of them, so your ticket is resolved and also still open. Please reboot your router in the other 53% and call back if you're still there."
Note: "call back if you're still there" adds the human-confusion payoff.

v6 — 265 chars, 267 bytes
"...and call back if you're still there. Or aren't."
Note: "Or aren't." is a decent extra twist but slightly muddles the landing.

v7 — 240 chars, 242 bytes
"Hi, this is quantum tech support. Before you ask: yes, I've already tried turning it off and on again — in every universe. It worked in 47% of them, so your ticket is resolved and also still open. Please reboot your router in the other 53%."
Note: "Before you ask: yes" is a nice support-desk beat, but it costs budget
that v5 spends on the callback payoff. Dropped.

v8 — 276 chars, 278 bytes (FINAL, picked)
"Hi, this is quantum tech support. I've already tried turning it off and on again in every universe — it worked in 47% of them, so your ticket is resolved and also still open. Please reboot your router in the other 53% and call back if you're still there. If you aren't, don't."
Note: full budget, three stacked turns (ticket resolved AND open → reboot in
the other 53% → "call back if you're still there. If you aren't, don't.").
First-person quantum voice, curious not lecturing, no physics explained,
nothing the joke doesn't need. No cat gag anywhere.

## Validation
- Ran main.py twice with MAKEFUN_OUTPUT_DIR set: outputs byte-identical.
- Read-only grader simulation (copy dir, chmod a-w, run as-is): exit 0,
  entry.txt written correctly (root copy fails silently as designed).
- entry.txt: UTF-8, 276 chars + trailing newline, not only whitespace.

## Selection
Variant A won over B (entanglement breakup — "left me on read in both") and C
(homework in superposition — "the dog ate the timeline where it was done").
Decided at judge criterion 2 (turn of wit): A stacks three inversions in one
line; B's punchline is softer and its voice is more heartbroken human than
quantum computer; C has one strong inversion but leaves byte budget unused.
Criterion 3 (freshness) confirms it: A's helpdesk angle is fresher than B's
well-worn entanglement-breakup and C's common homework-superposition.
