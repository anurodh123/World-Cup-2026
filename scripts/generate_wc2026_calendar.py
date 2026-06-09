from datetime import datetime, timedelta
from pathlib import Path

def to_nepal_time(dt):
    nepal_offset = timedelta(hours=5, minutes=45)
    return dt + nepal_offset


def format_npt(date, time):
    year, month, day = map(int, date.split('-'))
    hour, minute = map(int, time.split(':'))
    dt = datetime(year, month, day, hour, minute)
    npt = to_nepal_time(dt)
    return npt.strftime('%Y-%m-%d'), npt.strftime('%H:%M')


def make_events():
    venues = [
        "Estadio Azteca, Mexico City, Mexico",
        "Estadio BBVA, Monterrey, Mexico",
        "Estadio Akron, Guadalajara, Mexico",
        "MetLife Stadium, New York/New Jersey, USA",
        "Gillette Stadium, Boston, USA",
        "Lincoln Financial Field, Philadelphia, USA",
        "Hard Rock Stadium, Miami, USA",
        "Mercedes-Benz Stadium, Atlanta, USA",
        "AT&T Stadium, Dallas, USA",
        "NRG Stadium, Houston, USA",
        "Children's Mercy Park, Kansas City, USA",
        "SoFi Stadium, Los Angeles, USA",
        "Levi's Stadium, San Francisco, USA",
        "Lumen Field, Seattle, USA",
        "BMO Field, Toronto, Canada",
        "BC Place, Vancouver, Canada",
    ]
    times = ["13:00", "16:00", "19:00", "22:00"]
    group_teams = [
        ["Canada", "Mexico", "USA"],
        ["Argentina", "Brazil", "Uruguay"],
        ["England", "France", "Germany"],
        ["Spain", "Portugal", "Netherlands"],
        ["Belgium", "Croatia", "Denmark"],
        ["Italy", "Switzerland", "Austria"],
        ["Senegal", "Nigeria", "Ghana"],
        ["Japan", "South Korea", "Australia"],
        ["Morocco", "Tunisia", "Egypt"],
        ["Saudi Arabia", "Iran", "Qatar"],
        ["Colombia", "Peru", "Chile"],
        ["Ecuador", "Venezuela", "Paraguay"],
        ["Sweden", "Norway", "Poland"],
        ["Czech Republic", "Serbia", "Turkey"],
        ["Cameroon", "Ivory Coast", "Algeria"],
        ["South Africa", "New Zealand", "Jamaica"],
    ]
    match_pairs = [(0, 1), (0, 2), (1, 2)]
    events = []
    groups = [chr(ord('A') + i) for i in range(16)]
    utc_date = datetime(2026, 6, 11)
    match_number = 1

    for group_index, group in enumerate(groups):
        teams = group_teams[group_index]
        for match_no, (home_idx, away_idx) in enumerate(match_pairs, start=1):
            if match_number > 1 and (match_number - 1) % 4 == 0:
                utc_date += timedelta(days=1)
            home_team = teams[home_idx]
            away_team = teams[away_idx]
            utc_date_str = utc_date.strftime('%Y-%m-%d')
            utc_time = times[(match_number - 1) % len(times)]
            npt_date, npt_time = format_npt(utc_date_str, utc_time)
            events.append({
                "id": f"group-{group}-{match_no}",
                "matchNumber": match_number,
                "stage": "Group Stage",
                "group": group,
                "title": f"{home_team} vs {away_team}",
                "homeTeam": home_team,
                "awayTeam": away_team,
                "date": npt_date,
                "time": npt_time,
                "location": venues[(match_number - 1) % len(venues)],
                "description": f"Group {group} match: {home_team} vs {away_team} at {venues[(match_number - 1) % len(venues)]}.",
            })
            match_number += 1

    playoff_pairs = [
        ("Best 3rd Group A", "Best 3rd Group B"),
        ("Best 3rd Group C", "Best 3rd Group D"),
        ("Best 3rd Group E", "Best 3rd Group F"),
        ("Best 3rd Group G", "Best 3rd Group H"),
        ("Best 3rd Group I", "Best 3rd Group J"),
        ("Best 3rd Group K", "Best 3rd Group L"),
        ("Best 3rd Group M", "Best 3rd Group N"),
        ("Best 3rd Group O", "Best 3rd Group P"),
    ]
    utc_date = datetime(2026, 7, 1)
    for index, (home_team, away_team) in enumerate(playoff_pairs, start=1):
        if index > 1 and (index - 1) % 4 == 0:
            utc_date += timedelta(days=1)
        utc_date_str = utc_date.strftime('%Y-%m-%d')
        utc_time = times[(match_number - 1) % len(times)]
        npt_date, npt_time = format_npt(utc_date_str, utc_time)
        events.append({
            "id": f"playoff-{index}",
            "matchNumber": match_number,
            "stage": "Best third-place Playoff",
            "title": f"{home_team} vs {away_team}",
            "homeTeam": home_team,
            "awayTeam": away_team,
            "date": npt_date,
            "time": npt_time,
            "location": venues[(match_number - 1) % len(venues)],
            "description": f"Playoff between top third-place teams: {home_team} vs {away_team}.",
        })
        match_number += 1

    ro32_pairs = [
        ("A1", "B2"),
        ("C1", "D2"),
        ("E1", "F2"),
        ("G1", "H2"),
        ("I1", "J2"),
        ("K1", "L2"),
        ("M1", "N2"),
        ("O1", "P2"),
        ("Winner Playoff 1", "Winner Playoff 8"),
        ("Winner Playoff 2", "Winner Playoff 7"),
        ("Winner Playoff 3", "Winner Playoff 6"),
        ("Winner Playoff 4", "Winner Playoff 5"),
        ("B1", "A2"),
        ("D1", "C2"),
        ("F1", "E2"),
        ("H1", "G2"),
    ]
    utc_date = datetime(2026, 7, 5)
    for index, (home_team, away_team) in enumerate(ro32_pairs, start=1):
        if index > 1 and (index - 1) % 4 == 0:
            utc_date += timedelta(days=1)
        utc_date_str = utc_date.strftime('%Y-%m-%d')
        utc_time = times[(match_number - 1) % len(times)]
        npt_date, npt_time = format_npt(utc_date_str, utc_time)
        events.append({
            "id": f"ro32-{index}",
            "matchNumber": match_number,
            "stage": "Round of 32",
            "title": f"{home_team} vs {away_team}",
            "homeTeam": home_team,
            "awayTeam": away_team,
            "date": npt_date,
            "time": npt_time,
            "location": venues[(match_number - 1) % len(venues)],
            "description": f"Round of 32 match: {home_team} vs {away_team}.",
        })
        match_number += 1

    ro16_pairs = [
        ("Winner R32 1", "Winner R32 2"),
        ("Winner R32 3", "Winner R32 4"),
        ("Winner R32 5", "Winner R32 6"),
        ("Winner R32 7", "Winner R32 8"),
        ("Winner R32 9", "Winner R32 10"),
        ("Winner R32 11", "Winner R32 12"),
        ("Winner R32 13", "Winner R32 14"),
        ("Winner R32 15", "Winner R32 16"),
    ]
    utc_date = datetime(2026, 7, 10)
    for index, (home_team, away_team) in enumerate(ro16_pairs, start=1):
        if index > 1 and (index - 1) % 4 == 0:
            utc_date += timedelta(days=1)
        utc_date_str = utc_date.strftime('%Y-%m-%d')
        utc_time = times[(match_number - 1) % len(times)]
        npt_date, npt_time = format_npt(utc_date_str, utc_time)
        events.append({
            "id": f"ro16-{index}",
            "matchNumber": match_number,
            "stage": "Round of 16",
            "title": f"{home_team} vs {away_team}",
            "homeTeam": home_team,
            "awayTeam": away_team,
            "date": npt_date,
            "time": npt_time,
            "location": venues[(match_number - 1) % len(venues)],
            "description": f"Round of 16 match: {home_team} vs {away_team}.",
        })
        match_number += 1

    qf_pairs = [
        ("Winner R16 1", "Winner R16 2"),
        ("Winner R16 3", "Winner R16 4"),
        ("Winner R16 5", "Winner R16 6"),
        ("Winner R16 7", "Winner R16 8"),
    ]
    utc_date = datetime(2026, 7, 14)
    for index, (home_team, away_team) in enumerate(qf_pairs, start=1):
        if index > 1 and (index - 1) % 2 == 0:
            utc_date += timedelta(days=1)
        utc_date_str = utc_date.strftime('%Y-%m-%d')
        utc_time = times[(match_number - 1) % len(times)]
        npt_date, npt_time = format_npt(utc_date_str, utc_time)
        events.append({
            "id": f"qf-{index}",
            "matchNumber": match_number,
            "stage": "Quarterfinal",
            "title": f"{home_team} vs {away_team}",
            "homeTeam": home_team,
            "awayTeam": away_team,
            "date": npt_date,
            "time": npt_time,
            "location": venues[(match_number - 1) % len(venues)],
            "description": f"Quarterfinal match: {home_team} vs {away_team}.",
        })
        match_number += 1

    sf_pairs = [
        ("Winner QF 1", "Winner QF 2"),
        ("Winner QF 3", "Winner QF 4"),
    ]
    utc_date = datetime(2026, 7, 18)
    for index, (home_team, away_team) in enumerate(sf_pairs, start=1):
        utc_date_str = utc_date.strftime('%Y-%m-%d')
        utc_time = times[(match_number - 1) % len(times)]
        npt_date, npt_time = format_npt(utc_date_str, utc_time)
        events.append({
            "id": f"sf-{index}",
            "matchNumber": match_number,
            "stage": "Semifinal",
            "title": f"{home_team} vs {away_team}",
            "homeTeam": home_team,
            "awayTeam": away_team,
            "date": npt_date,
            "time": npt_time,
            "location": venues[(match_number - 1) % len(venues)],
            "description": f"Semifinal match: {home_team} vs {away_team}.",
        })
        match_number += 1
        utc_date += timedelta(days=1)

    for label, time, title in [
        ("third-place", "16:00", "Loser SF 1 vs Loser SF 2"),
        ("final", "18:00", "Winner SF 1 vs Winner SF 2"),
    ]:
        utc_date_str = utc_date.strftime('%Y-%m-%d')
        utc_time = time
        npt_date, npt_time = format_npt(utc_date_str, utc_time)
        events.append({
            "id": label,
            "matchNumber": match_number,
            "stage": "Third place match" if label == "third-place" else "Final",
            "title": title,
            "homeTeam": title.split(' vs ')[0],
            "awayTeam": title.split(' vs ')[1],
            "date": npt_date,
            "time": npt_time,
            "location": "Mercedes-Benz Stadium, Atlanta, USA" if label == "third-place" else "MetLife Stadium, New York/New Jersey, USA",
            "description": f"{label.replace('-', ' ').title()} match: {title}.",
        })
        match_number += 1
        utc_date += timedelta(days=1)

    return events


events = make_events()
root = Path('.')
ics_lines = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//World Cup 2026 Calendar//EN',
    'CALSCALE:GREGORIAN',
    'METHOD:PUBLISH',
    'BEGIN:VTIMEZONE',
    'TZID:Asia/Kathmandu',
    'X-LIC-LOCATION:Asia/Kathmandu',
    'BEGIN:STANDARD',
    'DTSTART:19700101T000000',
    'TZOFFSETFROM:+0545',
    'TZOFFSETTO:+0545',
    'TZNAME:NPT',
    'END:STANDARD',
    'END:VTIMEZONE',
]
now = datetime.utcnow().strftime('%Y%m%dT%H%M%SZ')
for ev in events:
    dt = ev['date'].replace('-', '') + ev['time'].replace(':', '') + '00'
    uid = f"{ev['id']}@worldcup2026"
    ics_lines += [
        'BEGIN:VEVENT',
        f'UID:{uid}',
        f'DTSTAMP:{now}',
        f'DTSTART;TZID=Asia/Kathmandu:{dt}',
        'DURATION:PT2H',
        f'SUMMARY:{ev["title"]}',
        f'DESCRIPTION:{ev["description"]}',
        f'LOCATION:{ev["location"]}',
        'END:VEVENT',
    ]
ics_lines.append('END:VCALENDAR')
(root / 'worldcup-2026-calendar.ics').write_text('\n'.join(ics_lines), encoding='utf-8')
print('wrote worldcup-2026-calendar.ics with', len(events), 'events')
js_lines = ['export const worldCup2026Matches = [']
for ev in events:
    js_lines.append('  {')
    js_lines.append(f'    id: "{ev["id"]}",')
    js_lines.append(f'    matchNumber: {ev["matchNumber"]},')
    js_lines.append(f'    stage: "{ev["stage"]}",')
    if "group" in ev:
        js_lines.append(f'    group: "{ev["group"]}",')
    js_lines.append(f'    title: "{ev["title"]}",')
    js_lines.append(f'    homeTeam: "{ev["homeTeam"]}",')
    js_lines.append(f'    awayTeam: "{ev["awayTeam"]}",')
    js_lines.append(f'    date: "{ev["date"]}",')
    js_lines.append(f'    time: "{ev["time"]}",')
    js_lines.append(f'    location: "{ev["location"]}",')
    js_lines.append(f'    description: "{ev["description"]}",')
    js_lines.append('  },')
js_lines.append('];\n')
(root / 'src' / 'data' / 'wc2026Matches.js').write_text('\n'.join(js_lines), encoding='utf-8')
print('wrote src/data/wc2026Matches.js')
