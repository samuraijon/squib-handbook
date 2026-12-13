# REC-06 Nonconformity and corrective action log

| ID | Date | Finding | Severity | Correction and evidence | Root cause | Corrective action | Status |
|---|---|---|---|---|---|---|---|
| NC-001 | 2026-12-13 | No QMS, internal audit or management review | Major | QMS written; audit AUD-2026-01 done; review drafted | No system | Annual audit and review; Jon approval | Open: approval |
| NC-002 | 2026-12-13 | Public article had wiring, circuit, firing order, misfire and distance detail | Major | Removed in `6964b06`; check finds 0 terms | No review gate or hold-back list | PR-01; check script; Jon sign-off | Closed |
| NC-003 | 2026-12-13 | Technical and safety page published without documented competent review | Major | REC-05 opened; hold-back applied | No gate before release | PR-01; Jon signs REC-05 | Open: Jon |
| NC-004 | 2026-12-13 | Patent inventor name "Preußfing" was wrong | Minor | Corrected to Preußing in `463b3aa` | Transcription | Patent check in PR-03 | Closed |
| NC-005 | 2026-12-13 | "Most countries require permits..." was too broad | Minor | Changed to "Many countries ... the rules differ" in `463b3aa` | Unsourced generalisation | Source gate; cautious wording | Closed |
| NC-006 | 2026-12-13 | Old RU and DE patents were missing; no status shown | Minor | Added RU2009443C1, RU2402740C1, DE10164381B4 and status in `d63fea8` | List rewrite dropped the old line | Compare old and new lists; status field | Closed |
| NC-007 | 2026-12-13 | No pre-deploy check; a broken page could go live | Minor | `check_site.py` added; Pages runs it before deploy; passed on live deploy `67c376d` | Deploy-only workflow | PR-02; check step | Closed |
| NC-008 | 2026-12-13 | No 404 page, sitemap or robots file; `lang="en"`; no skip link; duplicate SVG ids | Minor | Added in `67c376d`; the check found and fixed duplicate ids | Template gap | Check script; PR-01 gate 5 | Closed |
| NC-009 | 2026-12-13 | No certificate or evidence for Jon's technical competence | Major | REC-04 opened | No record | Attach certificate; review | Open |
| NC-010 | 2026-12-13 | Personal story says "I wrote most of the Wikipedia article"; unverified | Observation | Dominant editor is "Adenosine Triphosphate"; no Samuraijon account | No attribution check | Jon to confirm or soften the wording | Open: external |
| NC-011 | 2026-12-13 | Personal site entries still show old revision labels and dates | Observation | Recorded; not changed | CMS fields not updated by the file sync | Jon to update in the CMS | Open: external |
| NC-012 | 2026-12-13 | No restore test, uptime check or formal accessibility review | Observation | Planned | No test | Schedule in 2027 | Open |

## Status key

- **Open:** the action is not finished.
- **Closed:** the correction and the effectiveness check are done.
- **Observation:** an improvement, not a current failure.

## Review

Reviewed at the management review on 13 December 2026. Open items are carried into REC-09.
