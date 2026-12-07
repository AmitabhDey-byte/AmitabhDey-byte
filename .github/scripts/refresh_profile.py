"""Refresh the profile's public GitHub statistics and contribution calendar."""

import json
import os
import re
from bisect import bisect_right
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
ACCOUNT = "AmitabhDey-byte"


def fetch(url):
    headers = {"User-Agent": "AmitabhDey-profile"}
    token = os.environ.get("GH_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    request = Request(url, headers=headers)
    with urlopen(request, timeout=30) as response:
        return response.read().decode()


def public_repositories():
    repos = []
    page = 1
    while True:
        batch = json.loads(fetch(
            f"https://api.github.com/users/{ACCOUNT}/repos?type=owner&per_page=100&page={page}"
        ))
        repos.extend(batch)
        if len(batch) < 100:
            return repos
        page += 1


class Calendar(HTMLParser):
    """Read GitHub's dated cells and their accessible contribution counts."""

    def __init__(self):
        super().__init__()
        self.cells = {}
        self.labels = {}
        self.label = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.cells[date.fromisoformat(attrs["data-date"])] = attrs["id"]
        if tag == "tool-tip":
            self.label = attrs.get("for")

    def handle_data(self, data):
        if self.label:
            match = re.match(r"(No|[\d,]+) contributions?\b", data.strip(), re.I)
            if match:
                number = match[1].replace(",", "")
                self.labels[self.label] = 0 if number.lower() == "no" else int(number)

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.label = None


def contribution_window(end):
    calendar = Calendar()
    calendar.feed(fetch(f"https://github.com/users/{ACCOUNT}/contributions"))
    dates = sorted(day for day in calendar.cells if day <= end)
    if (not 365 <= len(dates) <= 367 or dates[-1] != end
            or (dates[-1] - dates[0]).days != len(dates) - 1):
        raise ValueError("GitHub returned an incomplete contribution calendar")
    return [(day, calendar.labels[calendar.cells[day]]) for day in dates]


def contribution_grid(days):
    bands = [
        ("0", "#2b3934"),
        ("1–2", "#4d7965"),
        ("3–5", "#8ab69a"),
        ("6–9", "#e6b88e"),
        ("10+", "#ff825e"),
    ]
    start_date = days[0][0]
    end_date = days[-1][0]
    sunday_offset = (start_date.weekday() + 1) % 7
    total = sum(count for _, count in days)
    parts = [
        '  <g class="mono" fill="#bdcfc5">',
        '    <text x="40" y="409" class="serif" font-size="43" fill="#efece4">Contribution grid</text>',
        f'    <text x="1158" y="404" text-anchor="end" font-size="26" fill="#efece4">'
        f'<tspan fill="#f6a382" font-weight="bold">{total:,}</tspan> contributions in the last year</text>',
    ]
    for weekday, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(f'    <text x="39" y="{474 + weekday * 22}" font-size="19">{label}</text>')

    for index, (day, count) in enumerate(days):
        week, weekday = divmod(sunday_offset + index, 7)
        x = 104 + week * 20
        y = 460 + weekday * 22
        if day.day == 1 or (index == 0 and day.day <= 15):
            month_x = min(x, 1118)
            parts.append(f'    <text x="{month_x}" y="448" font-size="20">{day:%b}</text>')
        color = bands[bisect_right((1, 3, 6, 10), count)][1]
        parts.append(
            f'    <rect class="day" x="{x}" y="{y}" width="16" height="17" rx="2" '
            f'fill="{color}"><title>{day}: {count} {"contribution" if count == 1 else "contributions"}'
            '</title></rect>'
        )

    parts.extend([
        '    <path id="snake-route" class="snake" d="M112 491H252V535H412V579H572V513H752V557H932V513H1132" '
        'pathLength="100" stroke-dasharray="4 96" stroke="#ffe0bd" stroke-width="5" '
        'stroke-linejoin="round" stroke-linecap="round" fill="none" pointer-events="none" aria-hidden="true"/>',
        '    <g class="snake-head" pointer-events="none" aria-hidden="true">',
        '      <rect x="-5" y="-5" width="13" height="10" rx="4" fill="#ffc48f"/>',
        '      <path d="M3-2h2m-2 4h2" stroke="#42271e" stroke-width="1.5"/>',
        '      <animateMotion dur="16s" rotate="auto" repeatCount="indefinite">'
        '<mpath xlink:href="#snake-route"/></animateMotion>',
        '    </g>',
        '    <path d="M40 625H1160" stroke="#3c4b45"/>',
        f'    <text x="40" y="655" font-size="19">{start_date:%b %d, %Y} – {end_date:%b %d, %Y}</text>',
        '    <text x="645" y="655" font-size="19">Contributions per day</text>',
    ])
    for index, (label, color) in enumerate(bands):
        x = 904 + index * 57
        parts.append(f'    <rect x="{x}" y="642" width="13" height="14" rx="2" fill="{color}"/>')
        parts.append(f'    <text x="{x + 18}" y="655" font-size="16">{label}</text>')
    parts.append("  </g>")
    return "\n".join(parts)


def activity_summary(days):
    recent_days = days[-112:]
    totals = [sum(count for _, count in recent_days[index:index + 7])
              for index in range(0, 112, 7)]
    busiest_week = max(1, max(totals))
    active_days = sum(count > 0 for _, count in days)
    _, peak = max(days, key=lambda entry: entry[1])
    parts = [
        '  <g class="mono">',
        '    <rect x="40" y="685" width="710" height="134" rx="5" fill="#1e2a26" stroke="#3c4d45"/>',
        '    <text x="61" y="733" class="serif" font-size="30" fill="#efece4">Weekly activity</text>',
        '    <text x="63" y="766" font-size="19" fill="#bdcfc5">Last 16 weeks</text>',
        '    <path d="M306 799H724M306 766H724M306 733H724" stroke="#42534b" stroke-dasharray="2 5"/>',
        '    <rect x="766" y="685" width="394" height="134" rx="5" fill="#1e2a26" stroke="#3c4d45"/>',
        '    <path d="M961 710v83" stroke="#42534b"/>',
        '    <text x="789" y="726" font-size="20" fill="#bdcfc5">Active days</text>',
        f'    <text x="789" y="777" font-size="42" fill="#efece4">{active_days}</text>',
        '    <text x="985" y="726" font-size="20" fill="#bdcfc5">Peak day</text>',
        f'    <text x="985" y="777" font-size="42" fill="#f6a382">{peak}</text>',
        '    <text x="987" y="801" font-size="16" fill="#bdcfc5">contributions</text>',
    ]
    for index, total in enumerate(totals):
        x = 310 + index * 26
        height = max(3, round(65 * total / busiest_week))
        color = "#f6a382" if total == busiest_week else "#8ab69a"
        start = recent_days[index * 7][0]
        end = recent_days[index * 7 + 6][0]
        parts.append(
            f'    <rect class="weekly-bar" style="--delay:{index * 44}ms" x="{x}" y="{798 - height}" '
            f'width="16" height="{height}" rx="2" fill="{color}">'
            f'<title>{start} to {end}: {total} contributions</title></rect>'
        )
    parts.append("  </g>")
    return "\n".join(parts)


def stats(repos, days):
    originals = [repo for repo in repos if not repo["fork"]]
    stars = sum(repo["stargazers_count"] for repo in originals)
    counts = Counter(repo["language"] for repo in originals if repo["language"])
    active_days = sum(count > 0 for _, count in days)
    contributions = sum(count for _, count in days)
    lines = [
        "| Public repos | Original repos | Stars on originals |",
        "| :---: | :---: | :---: |",
        f"| **{len(repos)}** | **{len(originals)}** | **{stars}** |",
        "",
        f"**{contributions:,} contributions** across **{active_days} active days** "
        f"from {days[0][0]} through {days[-1][0]}. "
        f"[Contribution history ↗](https://github.com/{ACCOUNT}?tab=overview)",
        "", "<details>", "<summary><b>Primary languages by original repository</b></summary>",
        "", "| Language | Repositories |", "| --- | ---: |",
    ]
    for language, count in sorted(counts.items(), key=lambda entry: (-entry[1], entry[0])):
        lines.append(f"| {language} | {count} |")
    lines.extend(["", "</details>"])
    return "\n".join(lines)


def replace_section(path, name, content):
    text = path.read_text(encoding="utf-8")
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"Missing or duplicate {name} markers in {path.name}")
    before, rest = text.split(start)
    _, after = rest.split(end)
    return before + start + "\n" + content + "\n" + end + after


def main():
    days = contribution_window(datetime.now(timezone.utc).date())
    repos = public_repositories()
    banner = ROOT / "assets/samurai-calendar.svg"
    readme = ROOT / "README.md"
    activity = "\n".join((contribution_grid(days), activity_summary(days)))
    updates = {banner: replace_section(banner, "activity", activity),
               readme: replace_section(readme, "stats", stats(repos, days))}
    for path, content in updates.items():
        path.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
