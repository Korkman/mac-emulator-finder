#!/usr/bin/env python3
"""Lists the emulators with a release which is newer than their newest one in updates.csv.

Looks at the releases of every GitHub project in the column "links" of emulators.csv, and at the forum
threads below. Emulators without a line in updates.csv count from the day they were added to the finder.
Releases without downloads do not count. Changes nothing, prints a report in Markdown.

Usage: check-releases.py. GH_TOKEN raises GitHub's limit of 60 requests per hour, which is not enough.
"""
import concurrent.futures, csv, datetime, html, json, os, re, sys, time, urllib.error, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OWN = "korkman/"  # the AppImage builders follow the emulators

# Releases which need no line in updates.csv, as a pattern for the start of the tag or for the date of a build
IGNORE = {
    "BII-rcarmo": r"v1\.0\.5-patch-3$",  # listed as 1.0.5
    "BasiliskII": r"2026-11-24",  # the Windows build of this day is BII-cat7
    "Chameleon": r"(?!chameleon-)",
    "Darling": r"ci--",  # parts of the nightly builds
    "Infinite Mac": r".*disk-images",
    "MacPhoenix": r"demo-",
    "POM68K": r"moira-",
    "PocketShaver": r"X-",
    "PocketShaverX": r"(?!X-)",
    "QEMU": r"(?!v\d+\.\d+\.0$)",  # neither release candidates nor bug fixes of older versions
    "SheepStation": r"unclassic-",
    "UTM": r"v5\.0\.9-2$",
}
# Projects which only have tags, but no releases
TAGS = {"qemu/qemu"}
# Threads whose first post lists the builds with their dates. The forum cannot be read from GitHub's servers,
# so the workflow leaves them out.
THREADS = {"BasiliskII": (5282, 7361), "SheepShaver": (5325, 7360)}
ON_GITHUB = os.environ.get("GITHUB_ACTIONS") == "true"
MONTHS = "January February March April May June July August September October November December".split()


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "mac-emulator-finder"})
    if url.startswith("https://api.github.com/") and os.environ.get("GH_TOKEN"):
        # Not sent along if GitHub redirects, for example after a project was renamed
        request.add_unredirected_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
    for wait in (3, 10, None):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8", "replace")
        except OSError as error:
            if wait is None or isinstance(error, urllib.error.HTTPError) and error.code < 500:
                raise
            time.sleep(wait)


def project(repo):
    """The releases of a GitHub project as (time, tag, link)."""
    if repo.lower() in TAGS:
        entries = re.findall(r"<entry>.*?</entry>", fetch(f"https://github.com/{repo}/releases.atom"), re.S)
        return [(re.search(r"<updated>(.*?)<", e)[1], tag, f"https://github.com/{repo}/releases/tag/{tag}")
                for e in entries for tag in re.findall(r"/releases/tag/([^\"]+)", e)[:1]]
    return [(r["published_at"], r["tag_name"], r["html_url"])
            for r in json.loads(fetch(f"https://api.github.com/repos/{repo}/releases?per_page=30"))
            if r["published_at"] and r["assets"]]


def thread(number):
    """The builds in the first post of a forum thread as (date, date, link)."""
    link = f"https://www.emaculation.com/forum/viewtopic.php?t={number}"
    post = re.search(r'class="content">(.*?)<div class="(?:notice|signature|back2top)', fetch(link), re.S)
    text = html.unescape(re.sub(r"<[^>]+>", " ", post[1])) if post else ""
    days = [(y, m, d) for d, m, y in re.findall(r"\((\d\d?)-(\d\d?)-(20\d\d)\)", text)]
    days += [(y, MONTHS.index(m) + 1, d) for d, m, y in re.findall(rf"(\d\d?) ({'|'.join(MONTHS)}) (20\d\d)", text)]
    if not days:
        raise ValueError("no builds found")
    return [(day, day, link) for day in {f"{y}-{int(m):02}-{int(d):02}" for y, m, d in days}]


def digits(text):
    """The digits of a version, without parts which are zero: "1.0 beta 2" is the same as "v1.0.0-beta.2"."""
    return "".join(n for n in re.findall(r"\d+", text) if int(n)).lstrip("0")


def same(tag, version):
    """Whether a tag is this version. Both are written in many ways, and some tags leave the end out."""
    a, b = digits(tag), digits(version)
    return a == b or b.startswith(a) or len(b) > 3 and b in a


def newer(releases, name, saved, versions):
    """Those of the releases which came after the newest one in updates.csv."""
    # The dates in updates.csv can be a day later than GitHub's
    before = (datetime.date.fromisoformat(saved) - datetime.timedelta(1)).isoformat()
    new = []
    for time, tag, link in sorted(releases, reverse=True):
        date = time[:10]
        if re.match(IGNORE.get(name, r"(?!)"), tag):
            continue
        if date <= saved:
            # Several releases on one day: those before the first known version are new
            if not versions or not digits(tag) or date < before or any(same(tag, v) for v in versions):
                break
        new.append((date, tag, link))
    return new


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main():
    known = {}
    for row in read("updates.csv"):
        for name in row["emulators"].split("; "):
            known.setdefault(name, []).append((row["date"], row["version"]))
    sources = {}
    for row in read("emulators.csv"):
        repos = dict.fromkeys(re.findall(r"https://github\.com/([\w.-]+/[\w.-]+)", row["links"]))
        sources[row["name"]] = [(project, r) for r in repos if not r.lower().startswith(OWN)]
        sources[row["name"]] += [(thread, t) for t in THREADS.get(row["name"], ()) if not ON_GITHUB]
        known.setdefault(row["name"], [(row["added"], "")])

    found, failed = {}, []
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        jobs = {s: pool.submit(s[0], s[1]) for s in dict.fromkeys(s for all in sources.values() for s in all)}
    for source, job in jobs.items():
        try:
            found[source] = job.result()
        except Exception as error:
            failed.append(source[1] if source[0] is project else f"forum thread {source[1]}")
            print(f"{failed[-1]}: {error}", file=sys.stderr)

    lines = []
    for name in sorted(sources, key=str.lower):
        saved = max(date for date, _ in known[name])
        versions = [v for _, v in known[name] if v]
        new = sorted((r for s in sources[name] for r in newer(found.get(s, []), name, saved, versions)), reverse=True)
        if new:
            date, tag, link = new[0]
            more = f" and {len(new) - 1} more" if len(new) > 1 else ""
            last = f"{versions[0]} of {saved}" if versions else f"none, added {saved}"
            lines.append(f"| {name} | {last} | [{tag}]({link}) of {date}{more} |")

    print(f"{len(lines)} emulator{' needs' if len(lines) == 1 else 's need'} a reevaluation\n")
    if lines:
        print("| Emulator | In updates.csv | Newest release |\n|---|---|---|")
        print("\n".join(lines))
    if ON_GITHUB:
        print(f"\nNot checked, because their builds are announced in the forum: {', '.join(THREADS)}")
    if failed:
        print("\nCould not be read: " + ", ".join(sorted(failed)))


if __name__ == "__main__":
    main()
