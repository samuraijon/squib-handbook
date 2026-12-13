# REC-05 Content review record: Everything about bullet hits

| Field | Value |
|---|---|
| Record ID | REC-05 |
| Page | `bullet.html` |
| Title | Everything about bullet hits |
| Version reviewed | Commit `d63fea8` plus the QMS site check change |
| Date | 13 December 2026 |
| Prepared by | Buffy (AI assistant) |
| Technical and safety reviewer | Jon (pending) |
| Decision | Release with actions |

## Scope

The full article: history, definition, camera reading, device overview, approaches, costume, safety, patents and further reading.

## Gate 1: Facts and sources

| Check | Result | Evidence |
|---|---|---|
| Bataan (1943) as an early bullet-hit squib | Pass, with hedge | Bender, *Blood Splats and Bodily Collapse* (2014); the article says "early example", not "first" |
| Pokolenie (1955) blood condom | Pass, with hedge | Archived *Gazeta Wyborcza*; the article says "reportedly" |
| Bonnie and Clyde / The Wild Bunch | Pass | TCM feature on *The Wild Bunch*; BFI |
| Lead in squibs | Pass, corrected | *LA Times* (2016); changed to "lead-based igniters" |
| EU T1/T2 and P1/P2 | Pass, clarified | Directive 2013/29/EU; film and TV use added |
| "Most countries" permit claim | Pass, corrected | Changed to "Many countries ... the rules differ" |
| Patent numbers, titles, inventors, dates | Pass after one correction | Nine entries checked; Preußfing changed to Preußing |
| Patent status and dates | Pass, with caveat | Google Patents, checked 13 December 2026; RU status not shown |
| Opinion and experience | Pass | "Jon's take" labels |

## Gate 2: Safety and hold-back

| Check | Result | Evidence |
|---|---|---|
| No wiring, circuit, shunt or firing sequence | Pass | Removed in `6964b06`; check finds 0 forbidden terms |
| No charge size or distance instruction | Pass | "Distances and charge sizes depend on the effect and the rules" |
| No continuing blood effect, wireless firing, arrow-and-squib combination or multiple reservoirs | Pass | Not described or illustrated |
| No step-by-step build | Pass | General explanation and labelled parts only |
| Safety wording is cautious | Pass | "Trained and certified crews"; "not a build or firing guide" |

## Gate 3: Patents and confidentiality

- Nine public records are listed with links.
- No method is described in working detail.
- The continuing blood, wireless and arrow combination are held back.
- The RU records have no status line. The page says so.
- A patent professional has not reviewed the page. This is an action, not a pass.

## Gate 4: Language and reader

- British English.
- Short sections, TL;DR and contents.
- Technical terms are explained.
- First-person text is labelled.

## Gate 5: Web check

| Check | Result |
|---|---|
| Build | Pass: 13 pages |
| Internal links and anchors | Pass: 0 broken |
| Images load, alt text present | Pass |
| Mobile layout, no horizontal overflow | Pass at 390 px |
| `lang="en-GB"` | Pass after the QMS site change |
| Page check script | Pass after the QMS site change |

## Decision

**Release with actions.** The page is live. It has no operational firing or wiring detail. Jon's technical and safety sign-off is still open, and so is the patent-professional review of the sensitive features.

This record was prepared after the page was published. That is a nonconformity against PR-01. It is logged as NC-003.

## Actions

| Action | Owner | Due | Status |
|---|---|---|---|
| Read the safety, device and costume sections and sign this record | Jon | 2027-01-31 | Open |
| Review the held-back features with a patent professional | Jon | Before any feature is added | Open |
| Add the certificate or evidence to REC-04 | Jon | 2027-01-31 | Open |
| Re-run the check and record the commit after any change | Publisher | Every change | Open |
