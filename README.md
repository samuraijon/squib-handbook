# Samurai ESFX (Samurai Engineering Special Effects)

Static site about blood squibs and how the effect is made behind the scenes. Live at <https://samuraijon.github.io/squib-handbook/>.

- `site/` is the built site (open `site/index.html`). Every push to `main` publishes `site/` to GitHub Pages.
- `scripts/build_site.py site` rebuilds the HTML, CSS and JS from the content in the script. Images live in `site/img/`.
- Optional hero loop: put a muted `site/img/hero-loop.mp4` and rebuild.
- Fonts: DINish (SIL Open Font License), from the samuraijon house style.

House rules:

- Commit every change to `main` and push it, so the repo and the live site always match. Do not leave edits only on a local branch.

Content rules: no charge-making steps; nothing about unfiled patent work.

Quality: the QMS is in `qms/`. Start with `qms/README.md`. Run `python3 scripts/check_site.py site` before every push. The Pages workflow runs the same check before it deploys.
