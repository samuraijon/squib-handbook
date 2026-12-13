# REC-03 Risk and opportunity register

Scores: likelihood 1 to 5, impact 1 to 5. Risk = likelihood × impact. High = 15 or more; medium = 8 to 14; low = 1 to 7.

| ID | Risk or opportunity | L | I | Score | Control | Owner | Review |
|---|---|---|---|---|---|---|---|
| R-01 | Public page gives a usable construction, wiring or firing instruction | 3 | 5 | 15 | Hold-back list; review gate; forbidden-term check; Jon sign-off | Jon | Every release |
| R-02 | A historical or technical claim is wrong or unsourced | 3 | 4 | 12 | Source gate; citations; opinion labels; review record | Jon | Every release |
| R-03 | Patent-sensitive feature is disclosed or described | 2 | 5 | 10 | Hold-back list; patent review; no diagrams of sensitive features | Jon | Every content change |
| R-04 | Patent record has a wrong number, name, date or status | 2 | 3 | 6 | Patent check against Google Patents; status date and caveat | Jon | Every patent change |
| R-05 | Image or font licence is missing or wrong | 2 | 4 | 8 | Source register; credit and licence check | Jon | Every image change |
| R-06 | A release publishes a broken page or a failed deploy | 3 | 3 | 9 | Build; `check_site.py`; Pages check; live check; rollback | Publisher | Every release |
| R-07 | Repository or GitHub account is lost | 2 | 5 | 10 | Remote backup; 2FA; restore test (open) | Jon | 2027-06-13 |
| R-08 | One person holds all safety knowledge | 4 | 3 | 12 | Training record; written procedures; external review | Jon | 2027-12-13 |
| R-09 | Accessibility barrier excludes a reader | 3 | 3 | 9 | Alt text; headings; skip link; manual check; accessibility review (open) | Jon | 2027-06-13 |
| R-10 | Patent or safety law changes and the page becomes wrong | 2 | 3 | 6 | Annual source review; management review | Jon | 2027-12-13 |
| R-11 | AI draft adds a fluent but false claim | 3 | 4 | 12 | Source gate; human review; AI not a competent reviewer | Jon | Every release |
| R-12 | Personal data is collected without a lawful basis | 2 | 5 | 10 | No cookies or tracking; mailto forms; privacy page | Jon | Every change |
| O-01 | Clear review records build trust with clients and readers | — | — | — | Publish a short quality statement if useful | Jon | 2027-06-13 |
| O-02 | A repeatable check reduces release time and errors | — | — | — | Keep the check script current | Publisher | Every release |

## Review

- Reviewed on 2026-12-13 during the first internal audit.
- R-01 and R-02 were realised before this review. See REC-06.
- R-07 and R-09 need a test, not just a control on paper.
