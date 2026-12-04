# Ballot Box Games website

Static site on GitHub Pages: https://omer19telli-blip.github.io/ballotbox/

- Edit the games, texts and links in `build.py`, then run `python3 build.py` and push.
- The Google Play button: set `play='https://play.google.com/store/apps/details?id=com.democracysim.app'` for Democracy Simulator when the app is live.
- Own domain later (e.g. ballotboxgame.com): add a `CNAME` file containing the domain, set `BASE = '/'` in build.py, rebuild, and point the domain's DNS to GitHub Pages.
- Front Page, Coup and Diplomat keep their own support/privacy sites (used in App Store Connect); this site links to them.
