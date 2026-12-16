# ASWIN.DEV V2.0 · Monochrome Profile

This version replaces ten repetitive SVG panels with a single restrained hero, readable Markdown, and an activity visualization that is shown **only after real GitHub data is available**.

## Preview and installation

1. Copy the files into `aswinbinu006/aswinbinu006` on its default branch. Keep existing `scripts/fetch_contributions.py` if it has local changes.
2. Run `python -m pip install -r requirements.txt`, then `python scripts/render_v2.py` to generate `README.md` plus two hero SVGs. This step does not require an API token.
3. Commit `README.md`, `README.template.md`, the new assets, `scripts/render_v2.py`, and the updated workflow.
4. In repository **Settings → Actions → General**, ensure workflow permissions allow write access where GitHub exposes that setting.
5. Open **Actions → Refresh profile visuals → Run workflow**. The workflow fetches actual rolling-year contribution data using GitHub's built-in `GITHUB_TOKEN`, regenerates the light/dark SVGs, and commits them back to the repository.

The README always has meaningful content even before the first successful workflow run. Unlike V1.1, there is no fake activity graph, `avatar loads on sync`, or `Awaiting first GitHub Actions sync` panel.

## Customization

Edit `README.template.md` for projects, links and bio. Edit `scripts/render_v2.py` for typography, hero layout, ASCII conversion and greyscale palettes. Do **not** edit `README.md` directly; the generator overwrites it from the template. The design uses native GitHub Markdown links for genuinely clickable projects.

## Limitations

* The avatar art is an abstract ASCII graphic until `data/avatar.jpg` is fetched by Actions. It should not be interpreted as a realistic portrait beforehand.
* The GitHub contribution API represents GitHub's rolling-year contributions and may include activity beyond public commits depending on account settings. The profile only displays the verified values returned by GitHub.
* GitHub sanitization, email clients and browser settings may limit SVG animations; the static design remains readable.
* Light/dark variants are selected through GitHub-supported Markdown `<picture>` markup.
