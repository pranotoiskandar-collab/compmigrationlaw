"""Tell IndexNow (Bing and others) which theimr.org pages are new or changed.

Run by .github/workflows/indexnow.yml after each merge to main:

1. Wait until the live site shows this commit in /indexnow/build.txt (Netlify has
   finished publishing), checking once a minute for up to 40 minutes.
2. Download the live /indexnow/manifest.json once and compare it with the one saved
   by the previous run. New addresses and pages whose fingerprint changed are sent.
   With no earlier copy (the first run), every address is sent once.
3. Send them to api.indexnow.org in groups of at most 10,000 (the IndexNow limit),
   then save the new manifest for the next run.

Usage: python3 tools/indexnow_send.py <commit sha> <previous manifest path> <new manifest path>
"""
import json
import pathlib
import sys
import time
import urllib.error
import urllib.request

BASE = "https://theimr.org"
HOST = "theimr.org"
KEY = "fde42d4338a37c5ce21d530275cf8ac8"
ENDPOINT = "https://api.indexnow.org/indexnow"
BATCH = 10000
HEADERS = {"User-Agent": "theimr-indexnow/1.0"}


def fetch(url):
    req = urllib.request.Request(url + ("&" if "?" in url else "?") + "t=%d" % time.time(), headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8")


def wait_for_build(sha, minutes=40):
    for i in range(minutes):
        try:
            live = fetch(f"{BASE}/indexnow/build.txt").strip()
            if live == sha:
                print(f"live site is on {sha[:10]}")
                return True
            print(f"live site still on {live[:10] or '(none)'}; waiting")
        except urllib.error.URLError as e:
            print(f"build.txt not readable yet ({e}); waiting")
        time.sleep(60)
    return False


def send(urls):
    for start in range(0, len(urls), BATCH):
        chunk = urls[start:start + BATCH]
        body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": chunk}).encode()
        req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                     headers={**HEADERS, "Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                print(f"sent {len(chunk)} addresses: HTTP {r.status}")
        except urllib.error.HTTPError as e:
            # 200/202 = accepted; 422/403 mean a key or URL problem worth seeing in the log
            print(f"IndexNow refused {len(chunk)} addresses: HTTP {e.code} {e.read()[:300]!r}")
            raise SystemExit(1)


def main():
    sha, old_path, new_path = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
    if not wait_for_build(sha):
        print("the new version did not go live within 40 minutes; nothing sent")
        raise SystemExit(1)
    new = json.loads(fetch(f"{BASE}/indexnow/manifest.json"))
    old = json.loads(old_path.read_text()) if old_path.is_file() else None
    pages = new["pages"]
    if old is None:
        changed = sorted(pages)
        print(f"no earlier manifest: sending all {len(changed)} addresses once")
    else:
        before = old.get("pages", {})
        changed = sorted(p for p, h in pages.items() if before.get(p) != h)
        print(f"{len(changed)} of {len(pages)} addresses new or changed since build {old.get('build', '?')[:10]}")
    if changed:
        send([BASE + p for p in changed])
    new_path.parent.mkdir(parents=True, exist_ok=True)
    new_path.write_text(json.dumps(new))


if __name__ == "__main__":
    main()
