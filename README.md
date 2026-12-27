# ESMeta Documentation

The documentation of [ESMeta](https://github.com/es-meta/esmeta), built with
[mdBook](https://rust-lang.github.io/mdBook/) and served at
<https://es-meta.github.io/docs/>.

```sh
mdbook serve --open   # live preview at http://localhost:3000/
mdbook build          # build the site into book/
```

- Pages are Markdown files in `src/`, and `src/SUMMARY.md` is the table of
  contents. Add a new page to both.
- Figures are inline SVG written by hand, in one style: plain text for data,
  a filled box for a phase, an outlined box for a tool, `currentColor` for
  lines and text so that they follow the light and dark themes.
- Every push to `main` deploys the site with GitHub Actions
  (`.github/workflows/pages.yml`).
- The metalanguage reference (`src/lang-steps.md`, `lang-exprs.md`,
  `lang-conds.md`, and `lang-refs.md`) is generated from the tests of ESMeta.
  Do not edit it by hand: run
  `ESMETA_HOME=<path to ESMeta> python3 tools/gen-lang-ref.py` again.
