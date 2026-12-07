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


SHADES = ("#2b3934", "#4d7965", "#8ab69a", "#e6b88e", "#ff825e")


def svg_document(title, width, height, content, animation=""):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img">',
        f'  <title>{title}</title>',
        '  <style>',
        '    .mono {font-family:Consolas,Menlo,monospace}',
        '    .serif {font-family:Georgia,"Times New Roman",serif}',
        animation,
        '  </style>',
        f'  <rect width="{width}" height="{height}" rx="6" fill="#171b1b"/>',
        *content,
        '</svg>',
    ]) + "\n"


def day_cells(days, x, y, column_step, row_step, offset=0):
    for index, (day, count) in enumerate(days):
        week, weekday = divmod(index + offset, 7)
        color = SHADES[bisect_right((1, 3, 6, 10), count)]
        unit = "contribution" if count == 1 else "contributions"
        yield (f'  <rect class="day" x="{x + week * column_step}" y="{y + weekday * row_step}" '
               f'width="{column_step - 4}" height="{row_step - 5}" rx="2" fill="{color}">'
               f'<title>{day}: {count} {unit}</title></rect>')


def contribution_grid(days):
    start_date, end_date = days[0][0], days[-1][0]
    sunday_offset = (start_date.weekday() + 1) % 7
    parts = ['  <g class="mono" fill="#bdcfc5">']
    for weekday, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(f'    <text x="39" y="{66 + weekday * 22}" font-size="19">{label}</text>')
    for index, (day, _) in enumerate(days):
        if day.day == 1 or (index == 0 and day.day <= 15):
            x = min(104 + (sunday_offset + index) // 7 * 20, 1118)
            parts.append(f'    <text x="{x}" y="42" font-size="20">{day:%b}</text>')
    parts.extend(day_cells(days, 104, 52, 20, 22, sunday_offset))
    parts.extend([
        '    <path d="M40 215H1160" stroke="#3c4b45"/>',
        f'    <text x="40" y="245" font-size="19">{start_date:%b %d, %Y} – {end_date:%b %d, %Y}</text>',
        '    <text x="645" y="245" font-size="19">Contributions per day</text>',
    ])
    for index, (label, color) in enumerate(zip(("0", "1–2", "3–5", "6–9", "10+"), SHADES)):
        x = 904 + index * 57
        parts.append(f'    <rect x="{x}" y="232" width="13" height="14" rx="2" fill="{color}"/>')
        parts.append(f'    <text x="{x + 18}" y="245" font-size="16">{label}</text>')
    parts.append('  </g>')
    return svg_document("GitHub contribution calendar", 1200, 268, parts)


def cyber_snake(days):
    parts = list(day_cells(days[-196:], 24, 18, 25, 20))
    parts.extend([
        '  <path id="snake-route" class="snake" d="M34 46H134V86H234V126H334V66H434V106H534V46H634V86H709" '
        'pathLength="100" stroke-dasharray="5 95" stroke="#ffe0bd" stroke-width="6" '
        'stroke-linejoin="round" stroke-linecap="round" fill="none" pointer-events="none"/>',
        '  <g class="snake-head" pointer-events="none">',
        '    <rect x="-6" y="-5" width="14" height="10" rx="4" fill="#ffc48f"/>',
        '    <path d="M3-2h2m-2 4h2" stroke="#42271e" stroke-width="1.5"/>',
        '    <animateMotion dur="13s" rotate="auto" repeatCount="indefinite">'
        '<mpath xlink:href="#snake-route"/></animateMotion>',
        '  </g>',
    ])
    return svg_document("Cyber Snake on the past 28 weeks of contributions", 744, 173, parts, """
    .snake {animation:crawl 13s linear infinite}
    @keyframes crawl {from{stroke-dashoffset:5}to{stroke-dashoffset:-95}}
    @media(prefers-reduced-motion:reduce){.snake,.snake-head{display:none}}
""")


def lab_hud(days):
    active_days = sum(count > 0 for _, count in days)
    busiest_day = max(count for _, count in days)
    recent = sum(count for _, count in days[-7:])
    parts = [
        '  <g stroke="#638677" fill="none">',
        '    <circle cx="98" cy="68" r="42"/><circle cx="98" cy="68" r="28"/><circle cx="98" cy="68" r="14"/>',
        '    <path d="M56 68h84M98 26v84" opacity=".6"/>',
        '    <path class="radar" d="M98 68L98 26" stroke="#f6a382" stroke-width="2"/>',
        '    <circle cx="113" cy="47" r="4" fill="#f6a382" stroke="none"/>',
        '  </g>',
        '  <path d="M183 24v88m336-88v88m335-88v88" stroke="#3c4b45"/>',
        '  <g class="mono">',
    ]
    for x, label, value in (
        (218, "Active days · past year", active_days),
        (555, "Peak day · past year", busiest_day),
        (890, "Contributions · past 7d", recent),
    ):
        parts.append(f'    <text x="{x}" y="53" font-size="20" fill="#bdcfc5">{label}</text>')
        parts.append(f'    <text x="{x}" y="100" font-size="40" fill="#f6a382">{value}</text>')
    parts.append('  </g>')
    return svg_document("Research lab activity HUD", 1200, 136, parts, """
    .radar {transform-origin:98px 68px;animation:sweep 5.5s linear infinite}
    @keyframes sweep {to{transform:rotate(360deg)}}
    @media(prefers-reduced-motion:reduce){.radar{animation:none}}
""")


def weekly_activity(days):
    recent_days = days[-112:]
    weeks = [recent_days[index:index + 7] for index in range(0, 112, 7)]
    totals = [sum(count for _, count in week) for week in weeks]
    peak = max(totals)
    parts = [
        '  <g class="mono" fill="#bdcfc5">',
        '    <text x="40" y="53" font-size="23">Last 16 weeks</text>',
        f'    <text x="40" y="86" font-size="19">Peak week · {peak}</text>',
        '    <path d="M325 109H1160M325 78H1160M325 47H1160" stroke="#42534b" stroke-dasharray="2 5"/>',
    ]
    for index, (total, week) in enumerate(zip(totals, weeks)):
        x = 335 + index * 51
        height = max(3, round(65 * total / max(1, peak)))
        color = "#f6a382" if total and total == peak else "#8ab69a"
        start, end = week[0][0], week[-1][0]
        parts.append(
            f'    <rect class="weekly-bar" style="--delay:{index * 130}ms" x="{x}" y="{109 - height}" '
            f'width="26" height="{height}" rx="2" fill="{color}">'
            f'<title>{start} to {end}: {total} contributions</title></rect>'
        )
    parts.append('  </g>')
    return svg_document("Contributions each week for the past 16 weeks", 1200, 128, parts, """
    .weekly-bar {animation:signal 3s ease-in-out infinite;animation-delay:var(--delay)}
    @keyframes signal {0%,100%{opacity:1}50%{opacity:.65}}
    @media(prefers-reduced-motion:reduce){.weekly-bar{animation:none}}
""")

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
    readme = ROOT / "README.md"
    updates = {
        readme: replace_section(readme, "stats", stats(repos, days)),
        ROOT / "assets/contribution-calendar.svg": contribution_grid(days),
        ROOT / "assets/cyber-snake.svg": cyber_snake(days),
        ROOT / "assets/rd-lab.svg": lab_hud(days),
        ROOT / "assets/weekly-activity.svg": weekly_activity(days),
    }
    for path, content in updates.items():
        path.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
