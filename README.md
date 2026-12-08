# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. See `ISSUE.md`.

Frontend track:
Web page: `python build_site.py` writes `site/feed.json`, then `python -m http.server -d site 8000` and open http://localhost:8000
(a local server is needed because browsers block `fetch` from `file://`).
