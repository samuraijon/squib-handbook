# REC-08 Internal audit report 2026

| Field | Value |
|---|---|
| Audit ID | AUD-2026-01 |
| Date | 13 December 2026 |
| Auditor | Buffy (AI assistant) |
| Independence | Limited. The auditor drafted the QMS and some content. See §7. |
| Scope | Handbook site: content, sources, safety, patents, release, records, competence, feedback, audit and review |
| Criteria | ISO 9001:2015 clauses 4 to 10; QM-01; PR-01 to PR-07 |
| Type | First internal gap audit. Not a certification audit. |

## 1. Summary

The site had good content and a working build, but no quality management system. The audit found **4 major nonconformities, 5 minor nonconformities and 3 observations**.

The main gaps were:

- No QMS, audit, management review, risk register or corrective action process.
- Safety-critical wiring and firing detail was live on the bullet page.
- Technical content was published without a documented competent review.
- No evidence of Jon's training was on file.
- No release check before deploy.
- No 404 page, sitemap or robots file; `lang="en"` instead of `en-GB`; no skip link; duplicate SVG ids.

All site gaps are fixed. The QMS processes are written. **3 major nonconformities remain open** because they need Jon: approval of the QMS, his technical and safety sign-off, and the training evidence. The QMS is designed and partly implemented. It is **not certified** and not yet fully effective.

## 2. Method

- Read the repository, README, build script and workflow.
- Read the live bullet, portfolio, About, home, FAQ, legal and kit pages.
- Checked sources, patent records and patent status.
- Ran `python3 scripts/check_site.py site`.
- Checked the live site at 1440 px and 390 px.
- Tested the skip link with the keyboard.
- Sampled the last commits and the Pages workflow.
- Compared the old patent line with the current patent list.

## 3. Clause findings

| Clause | Evidence | Result | Finding |
|---|---|---|---|
| 4.1 to 4.4 Context, scope, processes | No QMS before this audit; README had two content rules | Major NC | NC-001 |
| 5.1 to 5.3 Leadership, policy, roles | No policy, roles or management commitment on record | Major NC | NC-001 |
| 6.1 Risks and opportunities | No risk register | Major NC | NC-001 |
| 6.2 Quality objectives | No measurable objectives | Major NC | NC-001 |
| 7.1 Resources | Build, Git and GitHub Pages work; no documented resource plan | Conform, with note | — |
| 7.2 Competence | No certificate or training record | Major NC | NC-009 |
| 7.3 Awareness | No briefing record | Gap (NC-001) | NC-001 |
| 7.5 Documented information | No document control or records | Major NC | NC-001 |
| 8.2 Customer communication | Contact forms exist; no feedback log or targets | Gap (NC-001) | NC-001 |
| 8.3 Content design and review | No review gate; content published first | Major NC | NC-003 |
| 8.5 Content production | Operational detail was live | Major NC | NC-002 |
| 8.5 Sources and patents | One inventor name wrong; one claim too broad; RU/DE records missing | Minor NC | NC-004, NC-005, NC-006 |
| 8.6 Release | No check before deploy | Minor NC | NC-007 |
| 8.7 Nonconforming output | No correction process | Major NC | NC-001 |
| 9.1 Monitoring and feedback | No feedback log; no uptime check | Gap (NC-001) | NC-001 |
| 9.2 Internal audit | No audit before this one | Major NC | NC-001 |
| 9.3 Management review | No review before this one | Major NC | NC-001 |
| 10.2 Corrective action | No log or root cause process | Major NC | NC-001 |
| 10.3 Continual improvement | No improvement cycle | Gap (NC-001) | NC-001 |
| Site quality | No 404, sitemap or robots; `lang="en"`; no skip link; duplicate ids | Minor NC | NC-008 |

NC-001 is one finding because the missing QMS is one root cause. It covers the linked support processes.

## 4. Findings

### Major

**NC-001: No quality management system.**
Evidence: the repository had no QMS, policy, scope, process map, risk register, objectives, document control, feedback process, audit, management review or corrective action log. The README had two content rules, but no system around them.
Correction: QM-01, PR-01 to PR-07 and REC-01 to REC-12 were created. AUD-2026-01 and REC-09 were prepared.
Status: **Open.** Jon has not approved the QMS or the management review. The system exists on paper and in the repository, but it is not approved.

**NC-002: Operational detail was live.**
Evidence: the bullet page had "Mounting and wiring", a firing order (check, dress, clear, arm, countdown, fire, hold), a shunted system, misfire timing and a 0.5 to 2.5 m distance. This is exactly the material the brief said to hold back.
Correction: removed in `6964b06`. The page now says the details follow the set procedure and the rules where you work. The check finds 0 held-back terms.
Status: **Closed.**

**NC-003: No competent review before publication.**
Evidence: no content review record existed. The page was live before Jon reviewed the technical and safety text. The AI assistant prepared the content; it is not competent for pyrotechnics or safety.
Correction: REC-05 opened. The safety and hold-back gates are now written. Jon's sign-off is still needed.
Status: **Open.** Jon must sign REC-05.

**NC-009: No competence evidence.**
Evidence: the About page states "trained and certified in stage pyrotechnics", but no certificate, body or date was on file. The QMS cannot show that the reviewer is competent.
Correction: REC-04 opened with the claim and the limits.
Status: **Open.** Jon must attach the certificate or a written confirmation.

### Minor

**NC-004: Patent inventor name.** "Preußfing" was wrong. Corrected to Preußing in `463b3aa`. Closed.

**NC-005: Overbroad safety claim.** "Most countries require permits..." was not supported. Changed to "Many countries ... the rules differ" in `463b3aa`. Closed.

**NC-006: Missing old patents and status.** The old line `RU2009443C1, RU2402740C1, DE10164381B4` was dropped in the rewrite, and no entry had a status. Added all three and a status for all nine in `d63fea8`. Closed.

**NC-007: No release check.** The Pages workflow deployed `site/` without a check. Added `scripts/check_site.py` and a check step before deploy. Closed after the live deploy.

**NC-008: Web quality gaps.** No 404, sitemap or robots file; `lang="en"`; no skip link; duplicate SVG ids. Added in `67c376d`; the new check found the duplicate ids and they were fixed. Closed.

### Observations

**NC-010:** The personal story says "I wrote most of the Wikipedia article". The main editor of both articles is the account "Adenosine Triphosphate" (308 of 378 revisions on *Bullet hit squib*; 173 of 205 on *Dead-character costume*). No Samuraijon account appears. If that is Jon's account, the claim stands. If not, soften it. This is outside the Handbook scope.

**NC-011:** The personal-site entries still show old revision labels and "4 December 2026". Jon can update the CMS fields.

**NC-012:** No restore test, uptime check or formal accessibility review. These are planned for 2027.

## 5. Corrections implemented

### Content

- Removed wiring, firing, misfire and distance detail (`6964b06`).
- Corrected the patent name, the "most countries" claim and the lead and EU wording; added sources (`463b3aa`).
- Added RU2009443C1, RU2402740C1 and DE10164381B4; added status and dates for all nine patents (`d63fea8`).
- Added a visible "Reviewed. 13 December 2026" line.

### QMS

- QM-01 quality manual.
- PR-01 content review.
- PR-02 change and release.
- PR-03 sources and IP.
- PR-04 nonconformity and improvement.
- PR-05 audit and management review.
- PR-06 competence.
- PR-07 feedback.
- REC-01 to REC-12.

### Site and release

- `lang="en-GB"` on every page.
- Skip link and `main id="main"`.
- Canonical links; noindex on the 404 page.
- `404.html`, `sitemap.xml` (13 URLs) and `robots.txt`.
- Unique SVG gradient ids (the check found duplicates on every page).
- `scripts/check_site.py`: titles, descriptions, language, one h1, duplicate ids, links, anchors, images, alt text, required files, sitemap, robots, 404, patent status rows and held-back terms.
- The Pages workflow runs the check before deploy.
- README points to the QMS and the check.

### Evidence

```
OK: 13 pages; links, anchors, images, required files and held-back terms checked
```

Live checks on 13 December 2026:

- Home: `lang="en-GB"`, skip link, `main id="main"`, canonical.
- 404: title, noindex; an unknown URL returns HTTP 404 with the page.
- Sitemap: 13 URLs. Robots: sitemap line present.
- Bullet: 9 patent status rows; reviewed date; no held-back terms.
- Home and 404 looked correct at 1440 px; home at 390 px had no horizontal overflow.
- Tab focused the skip link.

## 6. Open actions

| Action | Owner | Due | Finding |
|---|---|---|---|
| Approve QM-01, PR-01 to PR-07 and REC-09 | Jon | 2027-01-31 | NC-001 |
| Sign REC-05 after reading the technical and safety text | Jon | 2027-01-31 | NC-003 |
| Attach the stage pyrotechnics certificate or written confirmation to REC-04 | Jon | 2027-01-31 | NC-009 |
| Arrange an independent audit before any certification claim | Jon | 2027-06-30 | NC-001 |
| Complete an accessibility review | Jon | 2027-06-30 | NC-012 |
| Test a restore from GitHub | Jon | 2027-03-31 | NC-012 |
| Confirm or soften the Wikipedia claim | Jon | 2027-01-31 | NC-010 |
| Update the personal-site revision labels | Jon | 2027-01-31 | NC-011 |
| Review the held-back features with a patent professional | Jon | Before any feature is added | NC-003 |

## 7. Independence and limits

- The auditor wrote the QMS, the site check and part of the content. This is a self-assessment. It does not meet the independence expected for a certification audit.
- The Russian patent register status was blank in Google Patents. No live register check was done. The two RU statuses are unknown or calculated, not confirmed.
- No formal accessibility, security or performance test was done.
- The QMS has not operated for a full cycle. There is one audit and one draft review, not a year of records.

## 8. Conclusion

The QMS is suitable for a one-person content site. The site is in better control: the dangerous detail is gone, the patent list is checked, the release gate runs, and the gaps have owners.

The QMS is **not fully effective yet**. Three major actions need Jon: approve the system, sign the content review, and provide the training evidence. An independent audit is needed before any certification claim. No certification is claimed now.

## 9. Sign-off

| Role | Name | Date |
|---|---|---|
| Auditor | Buffy (AI assistant) | 2026-12-13 |
| Accepted by | Jon | Pending |
