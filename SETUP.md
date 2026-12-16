# Setup
1. Back up your existing profile README in aswinbinu006/aswinbinu006.
2. Extract this ZIP. Copy its contents (including hidden .github and .gitignore) into the root of your existing local profile repository. Do not delete unrelated files. Review README and project descriptions.
3. Commit and push to the default branch. Example: `git add README.md SETUP.md requirements.txt .gitignore scripts cards .github/workflows/update-profile.yml` then `git commit -m "Install terminal profile V1.1"` and `git push`.
4. On GitHub, open Actions, enable workflows if prompted, select Update terminal profile, then Run workflow on the default branch. The workflow uses the built-in GITHUB_TOKEN; no personal access token is required for the public data query. Repository or organisation policies may need to permit workflow writes. Branch protection can prevent the bot push.
5. Wait for the successful run, then refresh your profile. The initial placeholders are replaced with GitHub's actual contribution calendar and the ASCII conversion of your public avatar. The workflow runs daily at 02:17 UTC (07:47 IST), subject to GitHub scheduling delays.
6. If a run fails, inspect its logs. A failed fetch does not overwrite the published cards. If write access is denied, check Settings > Actions > General and branch rules. Never commit a token.

## Notes
The rolling-year calendar follows GitHub's API visibility and contribution counting rules, not a count of commits alone. Edge months may be partial. Calendar values are published in the repository. Review your GitHub contribution privacy settings before running. Avatar pixels are converted locally by Pillow; the original downloaded avatar is ignored by Git. CSS animations and theme adaptation depend on GitHub/browser SVG rendering. Reduced-motion users receive static cards. Initial SVGs deliberately contain no invented statistics. No third-party statistics service is required.

## Monochrome theme
All generated cards use neutral black, grey and white, including adaptive contribution intensity levels.
