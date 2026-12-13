# PR-01 Content design, review and release

| Field | Value |
|---|---|
| Document ID | PR-01 |
| Version | 1.0 |
| Date | 13 December 2026 |
| Owner | Jon |
| Related clauses | 8.2, 8.3, 8.5, 8.6, 9.1 |

## 1. Purpose

This procedure makes sure that public content is useful, accurate, safe and legal before it goes live.

## 2. When it applies

Use it for a new page, a new section, a changed claim, a new image or a change to a safety or patent statement. A typo fix does not need the full gate, but it still needs a build and the site check.

## 3. Inputs

- A short brief: audience, purpose, what the page must answer.
- A list of sources with links and dates.
- A risk note: does the page touch safety, construction, firing, patents or personal data?
- Images and credits.

## 4. Review gates

Do not release until each gate has a result in REC-05.

### Gate 1: Facts and sources

- Every historical or technical claim has a source, or is clearly labelled as opinion or experience.
- Prefer primary or official sources. Wikipedia is allowed for orientation only. Attribute it and check its citations.
- Dates, names, numbers and titles are checked against the source.
- Patent records: number, title, inventor or inventors, grant or publication date and status.
- A status is a record from the register. It is not legal advice.

### Gate 2: Safety and hold-back

The following must not appear in public pages:

- Step-by-step construction, assembly or wiring.
- Firing sequences, arming, key, test, two-hand firing, shunts or misfire procedures.
- Charge sizes, distances or quantities that could be used as instructions.
- The continuing blood effect, wireless firing system, arrow-and-squib combination or multiple reservoirs.
- Personal data, private addresses, customer details or unreleased client work.

General explanation is allowed. A labelled diagram of the parts is allowed. An operating guide is not.

If a page needs this material to make sense, hold the page and ask Jon. Do not publish a partial or disguised version.

### Gate 3: Patents and confidentiality

- Public patents may be listed and linked.
- Do not describe an unfiled or confidential feature.
- Do not add a diagram that shows a patent-sensitive feature.
- If a feature is under review with a patent professional, hold it.

### Gate 4: Language and reader

- British English.
- Short sentences. Active voice.
- Explain a term the first time.
- Label first-person experience and opinion.
- No hype that hides a risk.

### Gate 5: Technical web check

- Title and description are present and accurate.
- `lang="en-GB"`.
- One main heading.
- Images have alt text or are marked decorative.
- Internal links and anchors work.
- The page works on a phone.
- No mixed content, no secret keys, no tracking that the privacy page does not mention.

## 5. Release decision

The reviewer writes one of these in REC-05:

- **Release:** all gates pass.
- **Release with actions:** no safety or patent issue; actions have an owner and date.
- **Hold:** a gate failed. Do not publish.

Jon must approve any page that makes a technical or safety claim. The AI assistant may prepare the record. It may not sign as the competent reviewer.

## 6. After release

- Check the live page.
- Record the commit and the live URL in REC-05.
- Add the change to REC-10.
- If an error is found, use PR-04.

## 7. Records

- REC-05 content review record.
- REC-06 nonconformity log.
- REC-10 change log.
