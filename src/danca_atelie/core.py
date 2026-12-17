
"""Core: dance project creation plan. Pure and testable."""
import math

DEMO = {"theme": "Tide and Ribbon", "dancers": 12, "minutes": 25,
        "level": "intermediate", "weeks": 8, "sessionsPerWeek": 3,
        "props": ["ribbons", "chairs"]}
SESSION_HOURS = 1.5
STUDIO_PER_HOUR = 40
COSTUME_PER_DANCER = 60
PROP_EACH = 25

def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    dancers = int(data.get("dancers") or 0)
    weeks = int(data.get("weeks") or 0)
    per_week = int(data.get("sessionsPerWeek") or 0)
    minutes = float(data.get("minutes") or 0)
    if dancers <= 0 or weeks <= 0 or per_week <= 0 or minutes <= 0:
        raise ValueError("dancers, weeks, sessionsPerWeek and minutes must be > 0")
    props = [str(p) for p in (data.get("props") or []) if str(p).strip()]
    sessions = weeks * per_week
    hours = round(sessions * SESSION_HOURS, 1)
    explore = max(1, round(sessions * 0.25))
    polish = max(1, round(sessions * 0.25))
    build = max(1, sessions - explore - polish)
    phases = [
        {"name": "Explore", "sessions": explore, "weeks": round(explore / per_week, 1)},
        {"name": "Build", "sessions": build, "weeks": round(build / per_week, 1)},
        {"name": "Polish", "sessions": polish, "weeks": round(polish / per_week, 1)},
    ]
    leads = 2 if dancers >= 4 else 1
    soloists = min(max(0, dancers - leads), math.ceil(dancers / 4))
    ensemble = max(0, dancers - leads - soloists)
    budget_parts = {
        "studio": round(hours * STUDIO_PER_HOUR),
        "costumes": dancers * COSTUME_PER_DANCER,
        "props": len(props) * PROP_EACH,
    }
    warnings = []
    if weeks < 4:
        warnings.append("tight_schedule")
    if dancers > 20:
        warnings.append("large_cast")
    if not props:
        warnings.append("no_props")
    if minutes > 40:
        warnings.append("long_piece")
    return {
        "theme": str(data.get("theme") or "Untitled"),
        "level": str(data.get("level") or ""),
        "dancers": dancers, "minutes": minutes, "weeks": weeks,
        "sessions": sessions, "rehearsalHours": hours, "phases": phases,
        "casting": {"leads": leads, "soloists": soloists, "ensemble": ensemble},
        "budgetParts": budget_parts, "budget": sum(budget_parts.values()),
        "props": props, "warnings": warnings,
    }

def summary(p):
    return {
        "metrics": {"sessions": p["sessions"], "rehearsalHours": p["rehearsalHours"],
                    "budget": p["budget"], "castSize": p["dancers"]},
        "items": [{"name": ph["name"],
                   "detail": f"{ph['weeks']} weeks · {p['theme']}",
                   "value": ph["sessions"]} for ph in p["phases"]],
        "warnings": p["warnings"], "casting": p["casting"],
        "budgetParts": p["budgetParts"],
    }

def chart_svg(p):
    max_s = max(ph["sessions"] for ph in p["phases"])
    h = 90 + len(p["phases"]) * 54
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 {h}" role="img" aria-label="Sessions per phase">',
           f'<rect width="760" height="{h}" fill="#21100c"/>',
           '<text x="36" y="48" font-family="sans-serif" font-size="26" font-weight="700" fill="#ffffff">ARA 1354 · sessions per phase</text>']
    for i, ph in enumerate(p["phases"]):
        y = 76 + i * 54
        wdt = round(ph["sessions"] / max_s * 400)
        out.append(f'<text x="36" y="{y + 20}" font-family="sans-serif" font-size="17" fill="#ffe3d6">{ph["name"]}</text>')
        out.append(f'<rect x="270" y="{y}" width="{wdt}" height="26" rx="13" fill="#ff7f50"/>')
        out.append(f'<text x="{284 + wdt}" y="{y + 20}" font-family="sans-serif" font-size="17" font-weight="700" fill="#fbbf24">{ph["sessions"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
