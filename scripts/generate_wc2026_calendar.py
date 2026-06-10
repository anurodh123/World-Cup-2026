from datetime import datetime, timedelta, timezone
from html import unescape
from pathlib import Path
import json
import re
from urllib.request import urlopen


SOURCE_URL = "https://worldcuply.com/schedule.html"
NPT = timezone(timedelta(hours=5, minutes=45))

GROUPS = {
    "A": ["Mexico", "South Africa", "South Korea", "Czech Republic"],
    "B": ["Canada", "Switzerland", "Qatar", "Bosnia and Herzegovina"],
    "C": ["Brazil", "Morocco", "Haiti", "Scotland"],
    "D": ["United States", "Paraguay", "Australia", "Turkey"],
    "E": ["Germany", "Curacao", "Ivory Coast", "Ecuador"],
    "F": ["Netherlands", "Japan", "Tunisia", "Sweden"],
    "G": ["Belgium", "Egypt", "Iran", "New Zealand"],
    "H": ["Spain", "Cape Verde", "Saudi Arabia", "Uruguay"],
    "I": ["France", "Senegal", "Norway", "Iraq"],
    "J": ["Argentina", "Algeria", "Austria", "Jordan"],
    "K": ["Portugal", "Uzbekistan", "Colombia", "DR Congo"],
    "L": ["England", "Croatia", "Ghana", "Panama"],
}

STAGE_NAMES = {
    "Quarter-final": "Quarterfinal",
    "Semi-final": "Semifinal",
    "Third place": "Third place match",
    "Final": "Final",
    "Round of 16": "Round of 16",
    "Round of 32": "Round of 32",
}

ASCII_TEAM_NAMES = {
    "Curaçao": "Curacao",
}


def clean_text(value):
    return unescape(value).replace("\xa0", " ").strip()


def js_string(value):
    return json.dumps(value, ensure_ascii=False)


def fetch_schedule_html():
    with urlopen(SOURCE_URL, timeout=30) as response:
        return response.read().decode("utf-8")


def stage_from_badge(badge):
    badge = clean_text(badge)
    if badge.startswith("Group "):
        return "Group Stage"
    return STAGE_NAMES[badge]


def match_id(stage, match_number, group=None):
    if group:
        return f"group-{group}-{match_number}"

    prefixes = {
        "Round of 32": "ro32",
        "Round of 16": "ro16",
        "Quarterfinal": "qf",
        "Semifinal": "sf",
        "Third place match": "third-place",
        "Final": "final",
    }

    if stage in ("Third place match", "Final"):
        return prefixes[stage]

    return f"{prefixes[stage]}-{match_number}"


def parse_matches(html):
    blocks = re.findall(
        r'<div class="match" id="match-(\d+)">(.*?)</div>\s*</div>',
        html,
        flags=re.S,
    )
    matches = []

    for match_number_text, block in blocks:
        match_number = int(match_number_text)
        badge = clean_text(re.search(r'<span class="round-badge [^"]+">([^<]+)</span>', block).group(1))
        team_names = [
            ASCII_TEAM_NAMES.get(clean_text(team), clean_text(team))
            for team in re.findall(r'<span class="tn">([^<]+)</span>', block)
        ]
        starts_at = datetime.fromisoformat(
            re.search(r'<time datetime="([^"]+)">', block).group(1)
        )
        npt = starts_at.astimezone(NPT)
        venue = clean_text(re.search(r'<span class="venue">([^<]+)</span>', block).group(1))
        stage = stage_from_badge(badge)
        group = badge[-1] if badge.startswith("Group ") else None
        home_team, away_team = team_names
        title = f"{home_team} vs {away_team}"

        match = {
            "id": match_id(stage, match_number, group),
            "matchNumber": match_number,
            "stage": stage,
            "title": title,
            "homeTeam": home_team,
            "awayTeam": away_team,
            "date": npt.strftime("%Y-%m-%d"),
            "time": npt.strftime("%H:%M"),
            "location": venue,
            "description": f"{stage}: {title} at {venue}.",
        }
        if group:
            match["group"] = group
            match["description"] = f"Group {group} match: {title} at {venue}."

        matches.append(match)

    if len(matches) != 104:
        raise ValueError(f"Expected 104 matches, parsed {len(matches)}")

    return matches


def write_matches_js(matches, path):
    lines = ["export const worldCup2026Matches = ["]
    for match in matches:
        lines.append("  {")
        for key in (
            "id",
            "matchNumber",
            "stage",
            "group",
            "title",
            "homeTeam",
            "awayTeam",
            "date",
            "time",
            "location",
            "description",
        ):
            if key not in match:
                continue
            value = match[key]
            if isinstance(value, int):
                lines.append(f"    {key}: {value},")
            else:
                lines.append(f"    {key}: {js_string(value)},")
        lines.append("  },")
    lines.append("];")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def write_groups_js(path):
    lines = ["export const worldCup2026Groups = ["]
    for group, teams in GROUPS.items():
        lines.append("  {")
        lines.append(f"    group: {js_string(group)},")
        lines.append("    teams: [")
        for position, team in enumerate(teams, start=1):
            lines.append(
                "      { "
                f"team: {js_string(team)}, position: {position}, played: 0, win: 0, "
                "draw: 0, loss: 0, gf: 0, ga: 0, gd: 0, points: 0 "
                "},"
            )
        lines.append("    ],")
        lines.append("  },")
    lines.append("];")
    lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def escape_ics(value):
    return (
        value.replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\n", "\\n")
    )


def write_ics(matches, path):
    now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//World Cup 2026 Calendar//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "BEGIN:VTIMEZONE",
        "TZID:Asia/Kathmandu",
        "X-LIC-LOCATION:Asia/Kathmandu",
        "BEGIN:STANDARD",
        "DTSTART:19700101T000000",
        "TZOFFSETFROM:+0545",
        "TZOFFSETTO:+0545",
        "TZNAME:NPT",
        "END:STANDARD",
        "END:VTIMEZONE",
    ]

    for match in matches:
        dt = match["date"].replace("-", "") + "T" + match["time"].replace(":", "") + "00"
        lines.extend(
            [
                "BEGIN:VEVENT",
                f"UID:{match['id']}@worldcup2026",
                f"DTSTAMP:{now}",
                f"DTSTART;TZID=Asia/Kathmandu:{dt}",
                "DURATION:PT2H",
                f"SUMMARY:{escape_ics(match['title'])}",
                f"DESCRIPTION:{escape_ics(match['description'])}",
                f"LOCATION:{escape_ics(match['location'])}",
                "END:VEVENT",
            ]
        )

    lines.append("END:VCALENDAR")
    path.write_text("\n".join(lines), encoding="utf-8")


def main():
    root = Path(".")
    matches = parse_matches(fetch_schedule_html())

    write_matches_js(matches, root / "src" / "data" / "wc2026Matches.js")
    write_groups_js(root / "src" / "data" / "wc2026Groups.js")
    write_ics(matches, root / "worldcup-2026-calendar.ics")
    write_ics(matches, root / "public" / "worldcup-2026-calendar.ics")
    print(f"Wrote {len(matches)} matches and calendar events")


if __name__ == "__main__":
    main()
