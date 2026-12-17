# Install the profile
1. Extract the ZIP in your aswinbinu006/aswinbinu006 repository root. Include the hidden .github directory and replace the previous update-profile.yml. Disable any other workflow that writes README.md.
2. Commit README.md, portrait.txt, ink/, scripts/ and .github/workflows/update-profile.yml to main. The text portrait will be publicly visible. The original photograph is unnecessary.
3. Open Actions → Refresh profile. If needed, select Run workflow on main. The built-in token needs contents write access and permission to push to main.
4. The first successful run inserts the GitHub calendar and monthly bars. Later runs refresh daily at 07:47 IST. GitHub visibility settings affect the counts. A failed fetch leaves published files intact.

Change links and copy in scripts/profile.py and run python scripts/profile.py to regenerate. A local run without data/contributions.json omits the charts.
