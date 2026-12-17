
"""CLI: demo | plan <file> | grafico [out] | serve | --version"""
import json
import sys
from . import __version__
from .core import DEMO, chart_svg, plan, summary
from .server import PORT, serve

TITLES = {
    "en": "ARA 1354 — Dance Atelier (demo, 2026-12-17)",
    "pt": "ARA 1354 — Ateliê de Dança (demo, 2026-12-17)",
    "es": "ARA 1354 — Taller de Danza (demo, 2026-12-17)",
}

def show(p, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    print(f"{p['theme']} ({p['level']}) · {p['dancers']} dancers · {p['minutes']:.0f} min")
    for ph in p["phases"]:
        print(f"- {ph['name']:<8} {ph['sessions']:>2} sessions · {ph['weeks']} weeks")
    c = p["casting"]
    print(f"casting leads={c['leads']} soloists={c['soloists']} ensemble={c['ensemble']}")
    b = p["budgetParts"]
    print(f"{p['sessions']} sessions · {p['rehearsalHours']:.0f} h · budget {p['budget']} "
          f"(studio {b['studio']} + costumes {b['costumes']} + props {b['props']})")
    for wcode in p["warnings"]:
        print("warning:", wcode)

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    lang = args[args.index("--lang") + 1] if "--lang" in args and args.index("--lang") + 1 < len(args) else "en"
    json_out = "--json" in args
    cmd = args[0] if args else "help"
    try:
        if cmd in ("--version", "version"):
            print("ara1354", __version__)
        elif cmd == "demo":
            p = plan(DEMO)
            print(json.dumps(summary(p), ensure_ascii=False)) if json_out else show(p, lang)
        elif cmd == "plan":
            with open(args[1], encoding="utf-8") as fh:
                p = plan(json.load(fh))
            print(json.dumps(summary(p), ensure_ascii=False)) if json_out else show(p, lang)
        elif cmd == "grafico":
            svg = chart_svg(plan(DEMO))
            if len(args) > 1:
                with open(args[1], "w", encoding="utf-8") as fh:
                    fh.write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve()
        else:
            print(f"ARA 1354 Dance Atelier {__version__}\nUsage:\n"
                  "  ./bin/ara1354 demo [--json] [--lang en|pt|es]\n"
                  "  ./bin/ara1354 plan exemplo/projeto.json [--json]\n"
                  "  ./bin/ara1354 grafico [out.svg]\n"
                  f"  ./bin/ara1354 serve   # http://127.0.0.1:{PORT}\n"
                  "  ./bin/ara1354 --version")
    except (ValueError, IndexError, OSError) as exc:
        print("error:", exc, file=sys.stderr)
        return 2
    return 0
