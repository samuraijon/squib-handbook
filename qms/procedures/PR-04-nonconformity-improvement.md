# PR-04 Nonconformity, corrective action and improvement

| Field | Value |
|---|---|
| Document ID | PR-04 |
| Version | 1.0 |
| Date | 13 December 2026 |
| Owner | Jon |
| Related clauses | 8.7, 10.2, 10.3 |

## 1. Purpose

This procedure controls errors and stops them coming back.

## 2. What counts as a nonconformity

- A wrong fact, name, number or date.
- An unsafe construction or firing instruction.
- A patent-sensitive feature in public.
- A broken link or missing page.
- A page released without the review gate.
- A failed deploy or a live page that does not match the repository.
- A missing record or an expired review.

## 3. Severity

| Level | Meaning | Response |
|---|---|---|
| Major | Safety risk, patent disclosure, or a required process is absent | Remove or hold at once. Tell Jon. Fix within 24 hours where possible. |
| Minor | Isolated error, broken link, missing record | Fix within 30 days. |
| Observation | Improvement, no current failure | Plan at the next review. |

## 4. Steps

1. **Record.** Open a row in REC-06 with an ID, date, description and severity.
2. **Contain.** If the content is unsafe or confidential, remove it or take the page down. Do not wait for the root cause.
3. **Correct.** Fix the immediate error. Rebuild, check and deploy.
4. **Verify.** Check the live page. Record the commit and the live URL.
5. **Root cause.** Ask why it happened. Use a short "five whys" or a simple cause list: source, review, tool, time, competence, process.
6. **Corrective action.** Change the process or the check so the cause is removed. Name an owner and a date.
7. **Effectiveness.** After a reasonable period, check that the error has not returned. Close the row only when the evidence is there.
8. **Share.** Add the lesson to the review checklist, the check script or the training record.

## 5. Safety first

If a page contains a firing sequence, wiring detail, charge size or another operational instruction:

- Remove it now.
- Rebuild and deploy.
- Verify the live page.
- Tell Jon.
- Record it as a major nonconformity.
- Review every page that links to it.

## 6. Improvement

Improvement comes from errors, feedback, audits, management review, new sources and new law. Add worthwhile ideas to REC-06 as observations. Review them at the management review.

## 7. Records

- REC-06 nonconformity and corrective action log.
- REC-10 change log.
- REC-05 updated review record.
