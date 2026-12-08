"""Build site/feed.json: the cleaned, newest-first fresher feed the web page reads."""
import json
from pathlib import Path

from jobfeed.feed import load, fresher_feed

ROOT = Path(__file__).parent


def build():
    jobs = sorted(fresher_feed(load(ROOT / "data" / "jobs.json")),
                  key=lambda j: j["posted_on"], reverse=True)
    out = ROOT / "site" / "feed.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(jobs, indent=1, ensure_ascii=False), encoding="utf-8")
    return len(jobs)


if __name__ == "__main__":
    print(f"wrote site/feed.json with {build()} jobs")
