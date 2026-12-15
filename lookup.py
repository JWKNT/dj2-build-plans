"""Print plan rows with an anchor supplied locally. Python 3, standard library only."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    projects = {p["id"]: p for p in json.loads((ROOT/"index.json").read_text())["projects"]}
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project", choices=projects)
    cli.add_argument("anchor", nargs=3, type=int, metavar="XYZ")
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--phase")
    group.add_argument("--changes", action="store_true")
    args = cli.parse_args()
    entry = projects[args.project]
    plan = json.loads((ROOT/entry["plan"]).read_text())
    if plan["revision"] != entry["revision"] or plan["project"] != entry["id"]:
        cli.error("Index and plan differ")
    if args.phase and args.phase not in plan["phases"]:
        cli.error("Choose a phase from " + ", ".join(plan["phases"]))
    for x, y, z, code, label in plan["changes" if args.changes else "blocks"]:
        if args.phase and args.phase != label:
            continue
        block = plan["palette"][code]
        row = dict(project=plan["project"], revision=plan["revision"], status=plan["status"],
                   xyz=[a + d for a, d in zip(args.anchor, (x,y,z))],
                   kind="expected-existing" if args.changes else "target",
                   id=block["id"], meta=block["meta"], properties=block["properties"])
        row["instruction" if args.changes else "phase"] = label
        print(json.dumps(row, separators=(",", ":")))

if __name__ == "__main__":
    main()
