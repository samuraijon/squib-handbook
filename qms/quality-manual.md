# Quality manual

| Field | Value |
|---|---|
| Document ID | QM-01 |
| Version | 1.0 |
| Date | 13 December 2026 |
| Owner | Jon, Samurai ESFX |
| Prepared by | Buffy (AI assistant) |
| Approval | Pending. See §12. |
| Review cycle | Annually, or after a major change or serious error |

## 1. Purpose

This manual defines the quality management system (QMS) for the Samurai ESFX website. The QMS follows ISO 9001:2015. It covers how we plan, write, check, publish and correct the public pages.

The QMS is aligned with the standard. It is **not certified**. No accredited certification body has assessed it. Do not describe the site or the studio as "ISO 9001 certified" until that happens.

## 2. Scope

**In scope:** the design, writing, technical review, publication and maintenance of the Samurai ESFX Handbook at `https://samuraijon.github.io/squib-handbook/`, including its pages, images, links, downloads and source code.

**Out of scope:**

- Making, selling or operating physical effects or pyrotechnic devices.
- Live pyrotechnic work on set.
- The personal portfolio site (`samuraijon.com`). It is an external interface. Links to it are checked, but its content is controlled by its own owner.
- GitHub Pages, GitHub and the domain registrar. These are external providers, controlled under PR-03.

**Clause 8.5.3 (customer property):** not applicable. The site does not receive, store or process customer property. Any future customer images or data would need a new procedure before use.

## 3. Context

Samurai ESFX is a one-person studio. Jon writes and reviews the content. An AI assistant helps with drafting, source checks, building and testing. The site is static, kept in Git, and published by GitHub Pages.

Internal issues:

- One person holds most of the technical and safety knowledge.
- AI drafts can be fluent and still be wrong.
- The site's value depends on trust. A wrong safety claim or a patent-sensitive detail can cause harm.

External issues:

- The audience includes filmmakers, students and effects technicians.
- Search engines and AI tools index the pages.
- Patent law, pyrotechnic law and film practice change.
- GitHub, fonts and image sources can change or disappear.

### Interested parties

| Party | Need | How we meet it |
|---|---|---|
| Audience | Clear, accurate, safe pages | Review gate, sources, plain language |
| Jon | Reputation and legal control | Approval, hold-back list, records |
| Collaborators | Clear brief and review | Content review record |
| Patent holders and regulators | No unlawful instructions or misuse | PR-03 and the hold-back list |
| GitHub | Acceptable use | Static site, no secrets, no abuse |
| Search and AI tools | Accurate metadata | Titles, descriptions, sitemap |

## 4. Process map

| Process | Owner | Input | Output | Procedure | Measure |
|---|---|---|---|---|---|
| Plan content | Jon | Audience need, change request | Brief and risk note | PR-01 | Brief on record |
| Research and draft | Author | Sources, images | Draft | PR-03 | Sources listed |
| Technical and safety review | Jon | Draft | Approved or held text | PR-01, PR-06 | Review record |
| Patent check | Jon, with a patent professional for sensitive features | Patent list, claims | Checked list or hold | PR-03 | Patent record |
| Build | Publisher | Source files | `site/` | PR-02 | Build passes |
| Release | Publisher | Built site | Live pages | PR-02 | Check passes, live check |
| Monitor and feedback | Jon | Email, reports | Feedback log | PR-07 | Response time |
| Improve | Jon | Errors, audit, feedback | Corrective action | PR-04, PR-05 | Actions closed |

Support processes: document control, competence, source control, risk management and records.

## 5. Leadership

Jon is the site owner. Jon sets the policy, provides the time and tools, approves content and reviews this QMS.

The quality policy is:

> Samurai ESFX publishes clear, accurate and safe information about screen effects. We check claims against reliable sources. We label opinion. We keep construction, firing and patent-sensitive detail out of public pages. We review changes before release and correct errors when we find them.

The policy is reviewed at least once a year and after a serious error. It is recorded in this manual and communicated through the QMS folder.

### Roles

| Role | Person | Responsibility |
|---|---|---|
| Site owner | Jon | Policy, approval, resources, management review |
| Author and editor | Jon or AI assistant | Draft, sources, plain English |
| Technical and safety reviewer | Jon | Safety, feasibility, hold-back list |
| Patent reviewer | Jon, plus a patent professional when needed | Patent and confidentiality check |
| Publisher | Jon or AI assistant | Build, check, deploy, rollback |
| Auditor | Independent person, or the AI assistant with the limit disclosed | Audit and report |

The AI assistant is not a competent person for pyrotechnics, safety or patent law. It can prepare drafts and checks. Jon makes the technical and safety decisions.

## 6. Planning

### Risks and opportunities

Risks and opportunities are recorded in REC-03. The register is reviewed at least every six months and after a serious error. The highest risks are unsafe operational detail, unverified claims, patent-sensitive disclosure and loss of the repository.

### Quality objectives

Objectives are recorded in REC-02. They are measurable, owned and reviewed at the management review. The current objectives cover review coverage, broken links, source coverage, patent checks, response time and audit closure.

### Changes

Changes to this QMS or to a controlled page follow PR-02. A change that affects safety, patents or the scope needs Jon's approval before release.

## 7. Support

### Resources

The site needs a computer, Python 3, Git, a GitHub account and the image and font files. The repository is the master copy. GitHub Pages is the hosting provider.

### Competence

Competence is recorded in REC-04 and controlled by PR-06. Jon's technical competence rests on his training and certification in stage pyrotechnics, as stated on the About page. The certificate or other evidence must be attached to REC-04. Until it is, the record is open.

### Awareness

Everyone who works on the site must know the policy, the hold-back list, the review gate and how to report an error. For a one-person site, this is a short briefing recorded in REC-04.

### Communication

External communication is handled under PR-07. Internal communication is by the repository, the review record and the change log.

### Documented information

Controlled documents are listed in REC-01. The master copy is in Git. The published site is in `site/`. Documents carry an ID, version, date, owner and approval status.

Records are kept in `qms/records/` and in Git history. Retention is at least three years after the record is closed, or longer if a legal or patent matter needs it. Do not delete a record to hide an error.

## 8. Operation

### Content design and review

PR-01 defines the review gate. Every new or changed technical page needs a content review record before release. The record covers:

- Audience and purpose.
- Sources and dates.
- Claims that are facts, and claims that are opinion.
- Safety, construction, firing and patent-sensitive material.
- Language, links, images and accessibility.

A page that cannot pass the gate is held. It is not published with a warning and no review.

### External sources and providers

PR-03 controls Wikipedia, patents, images, fonts, GitHub Pages and AI tools. Sources are recorded. Patent records are checked for number, title, inventors, date and status. Status is a record, not legal advice.

### Release

PR-02 controls the build, the check, the deploy, the live check and the rollback. The check script must pass. The Pages workflow runs the same check before deploy.

### Nonconforming output

A page with a wrong claim, a broken link, unsafe detail or a missing review is nonconforming. PR-04 applies. Safety-critical text is removed first, then investigated.

## 9. Performance evaluation

### Monitoring and measurement

The publisher records the check result and the live check. Jon reviews feedback and errors. The objectives are measured at least every six months.

Useful measures:

- Pages with a current review record.
- Broken links and anchors.
- Patent entries with a checked status.
- Open nonconformities and overdue actions.
- Response time to corrections.
- Audit and management review completion.

### Internal audit

PR-05 applies. An audit is done at least once a year. The auditor should be independent of the work being audited. For a one-person site, an external reviewer is preferred. If the AI assistant audits, the report must state the independence limit.

### Management review

PR-05 applies. The review covers audit results, feedback, nonconformities, objectives, risks, resources and changes. The output is a short record with decisions, owners and dates. REC-09 is the current record. It is not complete until Jon approves it.

## 10. Improvement

PR-04 controls nonconformity, correction, root cause analysis, corrective action and effectiveness checks. The log is REC-06. Continual improvement comes from errors, feedback, audits, management review and new sources.

## 11. Documented information control

- IDs: QM for the manual, PR for procedures, REC for records.
- Version: 1.0 for the first issue. A minor edit increments the decimal; a change of intent increments the whole number.
- Approval: a document is draft until Jon approves it. The status is in REC-01.
- Changes: commit the change with a clear message. Do not edit the published `site/` by hand.
- External documents: ISO 9001:2015 is referenced, not copied. The EU directive and patent pages are linked.
- Backups: the Git remote is the backup. A restore test is an open action in REC-06.

## 12. Approval

| Role | Name | Signature | Date |
|---|---|---|---|
| Prepared by | Buffy (AI assistant) | — | 13 December 2026 |
| Approved by | Jon, site owner | Pending | Pending |

This QMS is effective when Jon approves it. Until then it is a prepared system, not an approved one.
