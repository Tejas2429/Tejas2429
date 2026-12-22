import json, os, urllib.request
from pathlib import Path

repos = []
for page in range(1, 101):
    request = urllib.request.Request(
        f"https://api.github.com/users/Tejas2429/repos?type=owner&per_page=100&page={page}")
    if os.getenv("GH_TOKEN"):
        request.add_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
    with urllib.request.urlopen(request, timeout=30) as response:
        batch = json.load(response)
    repos.extend(r for r in batch if not r["private"] and not r["fork"])
    if len(batch) < 100:
        break
if not repos:
    raise ValueError("No public repositories returned")
metrics = [(len(repos), "Public repositories"),
           (sum(r["language"] == "Python" for r in repos), "Python repositories"),
           (len({r["language"] for r in repos if r["language"]}), "Primary languages")]
svg = '<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="150" viewBox="0 0 1200 150"><rect width="1200" height="150" rx="20" fill="#fff3e6"/><path d="M400 32v86M800 32v86" stroke="#efcca9"/><g text-anchor="middle" font-family="Arial, sans-serif">'
for i, (count, label) in enumerate(metrics):
    x = 200 + i * 400
    svg += f'<text x="{x}" y="72" fill="#a3440e" font-size="52" font-weight="bold">{count}</text><text x="{x}" y="116" fill="#563120" font-size="26">{label}</text>'
Path("assets/stats.svg").write_text(svg + "</g></svg>\n", encoding="utf8")
print(metrics)
