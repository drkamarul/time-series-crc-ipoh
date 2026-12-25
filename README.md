# Basic Time Series Analysis, CRC Ipoh

Website for the workshop on 11 and 12 January 2027: programme, laptop set-up, slides, hands-on pages, data and downloads.

- `site/` is the finished website. Netlify publishes this folder as it is, with no build step.
- `source/` holds the files to edit (Quarto).
- `source/materials/` holds the slides, hands-on pages and data for each session.

## Updating the website

1. Edit the files in `source/`. The programme is in `programme.qmd` and the session pages are in `sessions/`.
2. In `source/`, run `bash build.sh`. It needs Quarto and Python 3, but not R.
3. Replace the contents of `site/` with the new `source/_site/`, then commit and push to `main`.

Netlify updates the live website after each push to `main`.
