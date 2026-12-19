#!/usr/bin/env python3
"""Regenerate the Open-source section of the profile README from live GitHub data.

Lists PRs authored by shubhammittal92 in repositories he does NOT own, split into
merged vs open, and rewrites:
  - the table between <!-- OSS:START --> / <!-- OSS:END -->
  - the "N PRs (M merged)" shields badge
  - the "N open-source PRs, M merged" About line

Run by .github/workflows/update-oss.yml (daily + on demand). Needs `gh` auth via GH_TOKEN.
"""
import json
import re
import subprocess
from pathlib import Path

USER = "shubhammittal92"
README = Path("README.md")

# Hand-written descriptions for known PRs; any PR not listed falls back to a cleaned title,
# so new contributions appear automatically without a manual edit.
DESC = {
    "oscarbol09/jvm-mcp#364": "Accept commas in JDBC URL query parameters",
    "oscarbol09/jvm-mcp#317": "Fix Postgres URL scheme + malformed-URL handling",
    "oscarbol09/jvm-mcp#291": "Honor `PGDATABASE` in the pg CLI + MCP handler",
    "oscarbol09/jvm-mcp#288": "Infer Java version for macOS / SDKMAN / asdf layouts",
    "oscarbol09/jvm-mcp#287": "Handle missing `jdk.attach` module without crashing",
    "oscarbol09/jvm-mcp#486": "Case-insensitive glob matching for non-ASCII (Unicode) names",
    "oscarbol09/jvm-mcp#487": "Report the actual matched endpoint in the ActuatorProbe result URL",
    "oscarbol09/jvm-mcp#557": "Enforce UTF-8 on the PrintStream MCP transport overload",
    "payloadcms/payload#20038": "Return 403 instead of 500 when a session is revoked mid-refresh",
    "wanasit/chrono#708": 'Parse "day after tomorrow" / "day before yesterday" correctly',
    "apache/incubator-xtable#1058": "Convert Paimon partition values to typed values during sync",
    "apache/incubator-xtable#1057": "Reconcile Iceberg identifier fields when a record key becomes nullable",
    "elysiajs/elysia#2073": "Await a Promise returned by a multiline / parenthesized route handler",
    "quarkusio/quarkus#59391": "Keep a sub-resource locator reachable when a resource method shares its template",
    "graphql-java/graphql-java#4581": "Fix a @defer fragment that repeats a DataLoader-backed field hanging forever",
}

_PREFIX = re.compile(r"^[a-z]+(\([^)]*\))?:\s*")  # conventional-commit prefix, e.g. "fix(mcp): "
_ISSUE = re.compile(r"\s*\(#\d+\)\s*$")  # trailing "(#123)"


def clean(title: str) -> str:
    t = _ISSUE.sub("", _PREFIX.sub("", title)).strip().rstrip(".")
    return t[:1].upper() + t[1:] if t else t


def fetch():
    raw = subprocess.check_output(
        ["gh", "search", "prs", "--author", USER, "--limit", "100",
         "--json", "repository,number,title,state,url"],
        text=True,
    )
    prs = []
    for p in json.loads(raw):
        repo = p["repository"]["nameWithOwner"]
        if repo.startswith(f"{USER}/") or p["state"] not in ("merged", "open"):
            continue
        prs.append(p)
    return prs


def main():
    prs = fetch()
    merged = sorted((p for p in prs if p["state"] == "merged"),
                    key=lambda p: (p["repository"]["nameWithOwner"], -p["number"]))
    opened = sorted((p for p in prs if p["state"] == "open"),
                    key=lambda p: (p["repository"]["nameWithOwner"], -p["number"]))
    projects = len({p["repository"]["nameWithOwner"] for p in prs})
    total, m, o = len(prs), len(merged), len(opened)

    rows = ["| Project | PR | What it fixed |", "| :--- | :---: | :--- |"]
    for p in merged + opened:
        repo = p["repository"]["nameWithOwner"]
        key = f"{repo}#{p['number']}"
        tick = " \u2705" if p["state"] == "merged" else ""
        desc = DESC.get(key, clean(p["title"]))
        rows.append(f"| **{repo}** | [#{p['number']}]({p['url']}){tick} | {desc} |")

    summary = (
        f'<p align="center"><b>{m} merged \u00b7 {o} open</b> \u2014 {total} PRs across '
        f'{projects} actively-maintained projects.<br/>'
        f'<i>Every fix starts with a failing regression test, then the change.</i></p>'
    )
    block = summary + "\n\n" + "\n".join(rows)

    text = README.read_text()
    text = re.sub(r"(?s)<!-- OSS:START -->.*?<!-- OSS:END -->",
                  f"<!-- OSS:START -->\n{block}\n<!-- OSS:END -->", text)
    # Keep the badge and About counts in sync.
    text = re.sub(r"Open--source-\d+%20PRs%20\(\d+%20merged\)",
                  f"Open--source-{total}%20PRs%20({m}%20merged)", text)
    text = re.sub(r"\*\*\d+ open-source PRs, \d+ merged\*\*",
                  f"**{total} open-source PRs, {m} merged**", text)
    README.write_text(text)
    print(f"OSS updated: {total} PRs ({m} merged, {o} open) across {projects} projects")


if __name__ == "__main__":
    main()
