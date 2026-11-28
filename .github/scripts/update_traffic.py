"""Keep a running record of GitHub traffic for every public repo.

GitHub only keeps 14 days of views and clones. This script reads those 14 days
for each public, non-fork repo owned by OWNER and merges them into
stats/traffic.json, so older days are never lost.

Needs TRAFFIC_TOKEN: a fine-grained personal access token with
"Administration: Read-only" on the repositories (the traffic API requires it).
"""
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

OWNER = os.environ.get("OWNER", "akshaysharma1088")
TOKEN = os.environ.get("TRAFFIC_TOKEN", "")
OUT = "stats/traffic.json"
API = "https://api.github.com"


def get(path):
    req = urllib.request.Request(
        API + path,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "traffic-history",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode())


def public_repos():
    names, page = [], 1
    while True:
        batch = get(f"/users/{OWNER}/repos?type=owner&per_page=100&page={page}")
        names += [r["name"] for r in batch if not r["fork"] and not r["private"]]
        if len(batch) < 100:
            return sorted(names)
        page += 1


def merge(days, rows):
    """Days from the API replace the same day on file; older days stay."""
    for row in rows:
        days[row["timestamp"][:10]] = {"count": row["count"], "uniques": row["uniques"]}
    return dict(sorted(days.items()))


def totals(days):
    return {
        "count": sum(d["count"] for d in days.values()),
        "daily_uniques_summed": sum(d["uniques"] for d in days.values()),
    }


def main():
    if not TOKEN:
        sys.exit("TRAFFIC_TOKEN is not set; see the comment at the top of this script.")
    data = {"repos": {}}
    if os.path.exists(OUT):
        with open(OUT) as f:
            data = json.load(f)

    skipped = []
    for name in public_repos():
        repo = data["repos"].setdefault(name, {"views": {}, "clones": {}})
        try:
            repo["views"] = merge(repo["views"], get(f"/repos/{OWNER}/{name}/traffic/views")["views"])
            repo["clones"] = merge(repo["clones"], get(f"/repos/{OWNER}/{name}/traffic/clones")["clones"])
        except urllib.error.HTTPError as err:
            skipped.append(f"{name} (HTTP {err.code})")
            continue
        repo["totals"] = {"views": totals(repo["views"]), "clones": totals(repo["clones"])}

    data["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    data["note"] = (
        "Daily views and clones per repo, kept beyond GitHub's 14-day window. "
        "daily_uniques_summed adds each day's unique visitors, so a person who "
        "returns on another day is counted again."
    )
    os.makedirs("stats", exist_ok=True)
    with open(OUT, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")

    for name, repo in data["repos"].items():
        if "totals" in repo:
            print(f"{name}: {repo['totals']['views']['count']} views, {repo['totals']['clones']['count']} clones on record")
    if skipped:
        print("Skipped (token has no access?):", ", ".join(skipped))
        if len(skipped) == len(data["repos"]):
            sys.exit("No repo could be read; check the token's permissions.")


if __name__ == "__main__":
    main()
