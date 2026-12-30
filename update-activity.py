#!/usr/bin/env python3
"""Updates the columns last_activity and stars of emulators.csv from GitHub.

Looks at every GitHub project in the column "links" and takes the date of the newest commit to its
default branch or of the newest release. Commits which change nothing but the README do not count.
The stars are those of the first project, because the main one comes first.
Dates only move forward, and emulators without a link to GitHub keep theirs.

Usage: update-activity.py [file]. GH_TOKEN raises GitHub's limit of 60 requests per hour.
"""
import csv, datetime, io, json, os, re, sys, urllib.request

OWN = "korkman/"  # the AppImage builders do not count as activity of the emulator, nor do their stars
TODAY = datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def api(path):
    request = urllib.request.Request("https://api.github.com/repos/" + path,
                                     headers={"Accept": "application/vnd.github+json", "User-Agent": "mac-emulator-finder"})
    if os.environ.get("GH_TOKEN"):
        # Not sent along if GitHub redirects, for example after a project was renamed
        request.add_unredirected_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def newest(repo, known):
    """The date of the last activity, or known if there is nothing newer."""
    date = known
    for release in api(f"{repo}/releases?per_page=10"):
        date = max(date, (release["published_at"] or "")[:10])
    for commit in api(f"{repo}/commits?per_page=20"):
        day = commit["commit"]["committer"]["date"][:10]
        if day <= date:
            break
        files = [f["filename"] for f in api(f"{repo}/commits/{commit['sha']}").get("files", [])]
        if not files or any(not os.path.basename(f).lower().startswith("readme") for f in files):
            date = day
            break
    return min(date, TODAY)  # some computers have a wrong clock


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "emulators.csv")
    with open(path, encoding="utf-8", newline="") as f:
        text = f.read()
    rows = list(csv.reader(io.StringIO(text)))
    links, activity, stars = (rows[0].index(c) for c in ("links", "last_activity", "stars"))
    failed, cache, counts = [], {}, {}
    for row in rows[1:]:
        before = row[activity]
        repos = [r for r in dict.fromkeys(re.findall(r"https://github\.com/([\w.-]+/[\w.-]+)", row[links]))
                 if not r.lower().startswith(OWN)]
        for repo in repos:
            try:
                if repo == repos[0]:
                    if repo not in counts:
                        counts[repo] = str(api(repo)["stargazers_count"])
                    row[stars] = counts[repo]
                if repo not in cache:
                    cache[repo] = newest(repo, before)
                row[activity] = max(row[activity], cache[repo])
            except Exception as error:
                failed.append(repo)
                print(f"::warning::{row[0]}: cannot read {repo}: {error}")
        if row[activity] != before:
            print(f"{row[0]}: {before} -> {row[activity]}")
    out = io.StringIO()
    csv.writer(out, lineterminator="\r\n" if "\r\n" in text else "\n").writerows(rows)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(out.getvalue())
    if failed:
        sys.exit("Not updated, check the links: " + ", ".join(dict.fromkeys(failed)))


main()
