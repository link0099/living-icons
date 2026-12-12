"""Export a standalone Living Icons Studio, optionally with a named state plan."""
import argparse
import json
from pathlib import Path
import shutil

STUDIO = Path(__file__).resolve().parents[1] / "studio.html"
ICONS = ("cloud", "bulb", "paper", "mail", "heart", "drop", "bell", "lock", "update")
POSES = ("idle", "waiting", "active", "success", "error", "disabled")


def read_plan(path, icon_override=None):
    plan = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(plan, dict):
        raise ValueError("Expected a plan object.")
    icon = icon_override or plan.get("icon")
    if icon not in ICONS:
        raise ValueError("Choose a built-in icon with --icon " + "|".join(ICONS))
    rows = plan.get("states")
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a non-empty list of states.")
    states = []
    ids = set()
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"states[{index}] must be an object.")
        for field in ("id", "label", "pose"):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError(f"states[{index}].{field} must be a non-empty string.")
        if row["id"] in ids:
            raise ValueError(f"states[{index}] has a duplicate id.")
        if row["pose"] not in POSES:
            raise ValueError(f"states[{index}] has an unknown pose.")
        ids.add(row["id"])
        states.append({key: row[key] for key in ("id", "label", "pose")})
    return {"icon": icon, "states": states}


def export_studio(target, plan_path=None, icon_override=None):
    if plan_path is None:
        if target != STUDIO:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(STUDIO, target)
        return
    if target in (STUDIO, plan_path):
        raise ValueError("Choose an output path distinct from the template and plan.")
    plan = read_plan(plan_path, icon_override)
    # HTML parses closing script tags even in non-executable JSON script elements.
    payload = json.dumps(plan, separators=(",", ":")).replace("<", r"\u003c")
    before, marker, after = STUDIO.read_text(encoding="utf-8").partition("</head>")
    if not marker:
        raise ValueError("Missing Studio document head.")
    data = f'<script id="li-plan" type="application/json">{payload}</script>\n'
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(before + data + marker + after, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Standalone HTML output path")
    parser.add_argument("--plan", type=Path, help="JSON output from plan_states.py")
    parser.add_argument("--icon", choices=ICONS, help="Use this artwork for the plan")
    args = parser.parse_args()
    if args.icon and not args.plan:
        parser.error("--icon requires --plan")
    target = args.output.expanduser().resolve()
    plan_path = args.plan.expanduser().resolve() if args.plan else None
    try:
        export_studio(target, plan_path, args.icon)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(target)


if __name__ == "__main__":
    main()
