# Quality management system

This folder holds the quality management system (QMS) for the Samurai ESFX website.

- **Scope:** design, writing, review, publication and maintenance of the Handbook site.
- **Standard:** aligned with ISO 9001:2015. It is **not certified**. No certification body has assessed it.
- **Owner:** Jon (Samurai ESFX).
- **Status:** prepared on 13 December 2026. Jon's approval is pending.

## Start here

1. Read `quality-manual.md`.
2. Use `procedures/PR-01-content-review.md` before you publish content.
3. Use `procedures/PR-02-change-release.md` before you push a change.
4. Record the result in `records/content-review-record-2026-12-13.md`.
5. Log errors in `records/nonconformity-log.md`.

## Documents

| ID | Document |
|---|---|
| QM-01 | `quality-manual.md` |
| PR-01 | `procedures/PR-01-content-review.md` |
| PR-02 | `procedures/PR-02-change-release.md` |
| PR-03 | `procedures/PR-03-sources-ip.md` |
| PR-04 | `procedures/PR-04-nonconformity-improvement.md` |
| PR-05 | `procedures/PR-05-audit-review.md` |
| PR-06 | `procedures/PR-06-competence.md` |
| PR-07 | `procedures/PR-07-feedback.md` |
| REC-01 | `records/document-register.md` |
| REC-02 | `records/quality-objectives.md` |
| REC-03 | `records/risk-register.md` |
| REC-04 | `records/training-record.md` |
| REC-05 | `records/content-review-record-2026-12-13.md` |
| REC-06 | `records/nonconformity-log.md` |
| REC-07 | `records/audit-plan-2026.md` |
| REC-08 | `records/audit-report-2026.md` |
| REC-09 | `records/management-review-2026.md` |
| REC-10 | `records/change-log.md` |
| REC-11 | `records/feedback-log.md` |
| REC-12 | `records/source-register.md` |
| REC-13 | `records/content-review-record-2026-12-13-arrow-base-plate.md` |

## Commands

```sh
python3 scripts/build_site.py site
python3 scripts/check_site.py site
```

The check must pass before a push. The Pages workflow runs the same check before it deploys.

## Limits

- This is a one-person site. The same person can be author, reviewer and publisher. The review record must say who checked what.
- The AI assistant can draft and check text. It is not a competent person for pyrotechnics, patent law or safety. Jon must approve technical and safety content.
- A QMS on paper does not make the site safe. The hold-back list and the review gate do the work.
