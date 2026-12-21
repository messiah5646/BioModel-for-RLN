# Round 423 — two different big questions were sharing the label BQ26

**Date:** 2026-12-21, 01:55 UTC. **Branch:** rounds-70-72. **Type:** documentation correction, no data, no test.
**New value:** none scientifically, and that is the point — this fixes a reference that would send an outside reader to
the wrong question. The preprint is being prepared for outside review, and its sources line cites this path.

## What was wrong

Round 411 opened a new big question under the label **BQ26**. BQ26 was already taken: round 359 used it for
"do higher doses beat lower doses within lupus RCTs?" (`experiments/bq26-dose-response/`, result FLAT at round 362).
Both labels then propagated — into `AUTONOMOUS-QUEUE.md`, `DECISION_LOG.md`, `COMPLETED_WORK.md`, the preprint's
sources line and the Notion Daily Log — so "BQ26 FLAT" and "BQ26 SCREENABLE" now sit in the same files meaning
different things. The highest number actually in use was BQ30/BQ30F, so the new question should have been **BQ31**.

Two further gaps, both fixed here: the new question was never written into `docs/BIG-QUESTIONS.md` at all, which queue
rule 9f requires of every big question, and so its result was recorded in five places while being absent from the one
file that is meant to be the register.

## What was done

- `docs/BIG-QUESTIONS.md` gains the question as **BQ31**, with its result, its labels (Supported n 108 for the 0.861
  rate; Emerging for the FDAAA mechanism), its PREREG and result commits, and a pointer to where its implemented cost
  is waiting on Thomas.
- The same file carries an explicit numbering-correction note: **anything labelled BQ26 and dated 2026-12-20 is BQ31;
  anything dated 2026-12-10 is the dose question.**
- `PREREG-BQ26.md` and `RESULT-BQ26-2026-12-20.md` each gain that note at the top, so a reader who arrives at the file
  directly meets it immediately.

## What was deliberately *not* done

**The directory `experiments/bq26-posting-propensity/` keeps its name, and the files keep theirs.** Renaming them
would be tidier and is the obvious instinct, but their paths are already cited in the preprint's sources line, in the
ledger, in the decision log and in two published Notion entries, and a rename breaks every one of those citations to
fix a label. A wrong name with a correction note attached is more honest than a right name that silently invalidates
published references. The historical labels in the queue and decision log are likewise left as they were written, with
the correction note doing the work — rewriting them would make the record look like the mistake never happened.

*Research and simulation only. Not clinical or drug-development guidance.*
