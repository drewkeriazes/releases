"""Fill each `<!-- latest:<prefix> -->` block in README.md with the newest release tagged `<prefix>/X.Y.Z`, and keep
GitHub's Latest badge on the newest app release so a resort pack release never takes it.

Usage: python readme_latest.py <owner/repo> <README path>. Needs `gh` signed in (GH_TOKEN in Actions)."""
import json
import re
import subprocess
import sys

BLOCK = re.compile(r"(<!-- latest:(?P<prefix>[\w./-]+) -->\n).*?(<!-- /latest -->)", re.S)
# asset names the README spells out; any other asset is listed by its file name
LABELS = {"-win.zip": "Windows", "-mac.zip": "Mac (Apple Silicon)", "SHA256SUMS.txt": "SHA256 sums"}


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def version(tag, prefix):
    """(1, 2, 3) for `<prefix>/1.2.3`, None for any other tag."""
    m = re.fullmatch(re.escape(prefix) + r"/(\d+)\.(\d+)\.(\d+)", tag)
    return tuple(int(n) for n in m.groups()) if m else None


def newest(releases, prefix):
    tagged = [(version(r["tag_name"], prefix), r) for r in releases if not r["draft"] and not r["prerelease"]]
    tagged = [(v, r) for v, r in tagged if v]
    return max(tagged, key=lambda t: t[0])[1] if tagged else None


def label(name):
    return next((text for end, text in LABELS.items() if name.endswith(end)), name)


def order(name):
    """LABELS order first (Windows, Mac, sums), then the rest by name."""
    return next((i for i, end in enumerate(LABELS) if name.endswith(end)), len(LABELS)), name


def block(release):
    if not release:
        return "No release yet.\n"
    ver = release["tag_name"].rsplit("/", 1)[1]
    links = " | ".join(f"[{label(a['name'])}]({a['browser_download_url']})" for a in sorted(release["assets"], key=lambda a: order(a["name"])))
    return f"**Latest: {ver}** ({release['published_at'][:10]}): {links} | [Notes]({release['html_url']})\n"


def main(repo, readme_path):
    releases = json.loads(gh("api", "--paginate", "--slurp", f"repos/{repo}/releases"))
    releases = [r for page in releases for r in page]
    with open(readme_path, encoding="utf-8") as f:
        text = f.read()
    shown = {m["prefix"]: newest(releases, m["prefix"]) for m in BLOCK.finditer(text)}
    text = BLOCK.sub(lambda m: m[1] + block(shown[m["prefix"]]) + m[3], text)
    with open(readme_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    apps = [r for r in shown.values() if r]
    if apps:
        latest = max(apps, key=lambda r: r["published_at"])
        try:
            current = json.loads(gh("api", f"repos/{repo}/releases/latest"))["id"]
        except subprocess.CalledProcessError:  # 404: nothing is Latest yet
            current = None
        if current != latest["id"]:
            gh("api", "-X", "PATCH", f"repos/{repo}/releases/{latest['id']}", "-f", "make_latest=true")
            print(f"Marked {latest['tag_name']} Latest")


if __name__ == "__main__":
    main(*sys.argv[1:])
