"""Refresh only the numeric labels from GitHub's signed-out contribution calendar."""
import re
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
from xml.etree import ElementTree

URL = "https://github.com/users/wtfazik/contributions"


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.labels = {}
        self.key = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "data-date" in a:
            self.cells[a["id"]] = date.fromisoformat(a["data-date"])
        if tag == "tool-tip":
            self.key = a.get("for")

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.key = None

    def handle_data(self, text):
        if self.key:
            self.labels[self.key] = self.labels.get(self.key, "") + text


def totals(html):
    page = Calendar()
    page.feed(html)
    page.close()
    dates = sorted(page.cells.values())
    if len(dates) not in (365, 366) or any(
        b - a != timedelta(days=1) for a, b in zip(dates, dates[1:])
    ):
        raise ValueError("Calendar missing or incomplete")
    counts = []
    for key in page.cells:
        label = page.labels.get(key, "").strip()
        match = re.match(r"^(No|[0-9][0-9,]*) contributions? on ", label)
        if not match:
            raise ValueError("Unexpected GitHub tooltip format")
        raw = match[1].replace(",", "")
        counts.append(0 if raw == "No" else int(raw))
    return sum(counts), sum(n > 0 for n in counts)


def render(svg, contributions, days):
    for name, number in (("contributions", contributions), ("days", days)):
        pattern = rf'(<text id="{name}"[^>]*>)[0-9,]+(</text>)'
        svg, n = re.subn(pattern, lambda m: f"{m[1]}{number:,}{m[2]}", svg)
        if n != 1:
            raise ValueError("Missing or duplicate label")
    ElementTree.fromstring(svg)
    return svg


if __name__ == "__main__":
    request = Request(URL, headers={"Accept-Language": "en-US", "User-Agent": "wtfazik-profile-calendar"})
    with urlopen(request, timeout=25) as response:
        stats = totals(response.read().decode("utf-8"))
    dest = Path(__file__).resolve().parents[1] / "activity.svg"
    original = dest.read_text(encoding="utf-8")
    updated = render(original, *stats)
    if original != updated:
        dest.write_text(updated, encoding="utf-8")
    print(f"Public calendar: {stats[0]} contributions on {stats[1]} days")
