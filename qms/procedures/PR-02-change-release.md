# PR-02 Change, build, release and rollback

| Field | Value |
|---|---|
| Document ID | PR-02 |
| Version | 1.0 |
| Date | 13 December 2026 |
| Owner | Jon |
| Related clauses | 7.5, 8.5.6, 8.6 |

## 1. Purpose

This procedure keeps the repository and the live site in step. It makes a release repeatable and gives a safe way back.

## 2. Rules

- Edit the source in `scripts/build_site.py`, the content files or the assets. Do not edit `site/` by hand.
- Rebuild `site/` after every content or template change.
- Run the site check before every push.
- Commit every change and push it to `main`.
- Do not force-push. Do not rewrite published history.

## 3. Build

```sh
python3 scripts/build_site.py site
python3 scripts/check_site.py site
```

The build prints the pages it wrote. The check must print `OK` and exit 0.

If the check fails, fix the cause. Do not weaken the check to make it pass.

## 4. Review before push

- Read the diff.
- Confirm the content review record is complete for any technical change.
- Confirm no held-back material was added. The check looks for common terms, but a person must read the page.
- Confirm the page reads correctly in British English.
- Confirm images and links are present.

## 5. Commit

Use a clear message that says why the change was made. One change per commit where possible.

Stage only the files for this change. Do not commit temporary files, local screenshots or secrets.

## 6. Deploy

A push to `main` starts the `Publish site` workflow. The workflow runs `check_site.py` before it uploads `site/`. A failed check stops the deploy.

After the workflow finishes:

1. Open the live page with a cache-busting query string.
2. Check the changed text, links and images.
3. Record the live URL and the result.

The deploy can take about one to two minutes. If the run fails:

- Open the failed run and read the first error.
- If it is a check error, fix the site and push again.
- If it is a Pages or environment error, re-run the workflow once from `main`.
- If it keeps failing, stop. Do not keep pushing. Record a nonconformity.

## 7. Rollback

If a release is wrong or unsafe:

1. Remove the page or text at once if it is a safety issue. A revert and push is the fastest safe route.
2. Use `git revert <commit>` on a new commit. Do not reset or force-push.
3. Rebuild if the revert changes the source; the reverted `site/` should already be correct.
4. Run the check and push.
5. Verify the live page.
6. Log the event in REC-06 and the correction in REC-10.

If the repository is lost, restore from the GitHub remote. A restore test is an open action.

## 8. Records

- Commit SHA.
- Check result.
- Live URL and check date.
- REC-06 for a failed or reverted release.
- REC-10 change log.
