"""Find every repo you've contributed PRs to, rank by merged PRs, list open PRs, and rewrite the README.

Counts come from the GraphQL `user.pullRequests` connection, not the search API:
GitHub search silently misses some PRs (e.g. every PR in stablyai/orca), which made
repos vanish from the list and their search-backed badges read 0.
"""
import json
import os
import re
import urllib.request

USER = "anmol0b"

# A repo shows up once you have at least this many merged PRs in it...
MIN_MERGED = 1
# ...and it has at least this many stars (keeps small personal repos out).
MIN_STARS = 20

# Never show these. Use "owner" to hide a whole org, or "owner/repo" for one repo.
EXCLUDE = {
    "Elyndor-Labs",        # your own team, already shown under Solana
    "Sanjay8602/AutoGPT",  # a fork, not the real AutoGPT
}

# (label, GraphQL state), in the order they're listed
STATES = [
    ("merged", "MERGED"),
    ("open", "OPEN"),
]

START, END = "<!-- OSS:START -->", "<!-- OSS:END -->"
OPEN_START, OPEN_END = "<!-- OPEN:START -->", "<!-- OPEN:END -->"

QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    pullRequests(first: 100, after: $after) {
      pageInfo { hasNextPage endCursor }
      nodes {
        state
        number
        title
        url
        isDraft
        createdAt
        repository { nameWithOwner stargazerCount isPrivate owner { login } }
      }
    }
  }
}
"""


def graphql(variables):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is required (GraphQL API needs auth)")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]


def all_prs():
    """Every PR you authored, across all pages."""
    prs, after = [], None
    while True:
        conn = graphql({"login": USER, "after": after})["user"]["pullRequests"]
        prs += conn["nodes"]
        if not conn["pageInfo"]["hasNextPage"]:
            return prs
        after = conn["pageInfo"]["endCursor"]


def excluded(repo):
    return repo in EXCLUDE or repo.split("/")[0] in EXCLUDE


def line(repo, counts):
    parts = [f"{counts.get(state, 0)} {label}" for label, state in STATES if counts.get(state, 0)]
    name = repo.split("/")[1]
    return f"- [{name}](https://github.com/{repo}): " + " · ".join(parts)


def open_section(open_prs):
    """Open, non-draft PRs grouped by repo, most open first, each repo collapsed."""
    by_repo = {}
    for pr in open_prs:
        by_repo.setdefault(pr["repository"]["nameWithOwner"], []).append(pr)
    blocks = []
    for repo in sorted(by_repo, key=lambda r: (-len(by_repo[r]), r.lower())):
        prs = sorted(by_repo[repo], key=lambda p: p["createdAt"], reverse=True)
        items = "\n".join(f"- [#{p['number']}]({p['url']}): {escape(p['title'])}" for p in prs)
        name = repo.split("/")[1]
        blocks.append(f"<details>\n<summary>{name}: {len(prs)} open</summary>\n\n{items}\n\n</details>")
    return "\n\n".join(blocks)


def escape(text):
    return text.replace("<", "&lt;").replace(">", "&gt;")


def replace_block(readme, start, end, body):
    return re.sub(re.escape(start) + r".*?" + re.escape(end),
                  lambda _: f"{start}\n{body}\n{end}", readme, flags=re.S)


def main():
    counts, stars, open_prs = {}, {}, []
    for pr in all_prs():
        r = pr["repository"]
        repo = r["nameWithOwner"]
        if r["isPrivate"] or r["owner"]["login"].lower() == USER.lower() or excluded(repo):
            continue
        stars[repo] = r["stargazerCount"]
        c = counts.setdefault(repo, {})
        c[pr["state"]] = c.get(pr["state"], 0) + 1
        if pr["state"] == "OPEN" and not pr["isDraft"] and r["stargazerCount"] >= MIN_STARS:
            open_prs.append(pr)

    shown = [r for r, c in counts.items()
             if c.get("MERGED", 0) >= MIN_MERGED and stars[r] >= MIN_STARS]
    shown.sort(key=lambda r: (-counts[r].get("MERGED", 0), -sum(counts[r].values()), r.lower()))
    body = "\n".join(line(r, counts[r]) for r in shown)

    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    readme = replace_block(readme, START, END, body)
    readme = replace_block(readme, OPEN_START, OPEN_END, open_section(open_prs))
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme)

    for r in shown:
        print(f"{counts[r].get('MERGED', 0):>3} merged  {r}")
    print(f"{len(open_prs):>3} open PRs listed")


if __name__ == "__main__":
    main()
