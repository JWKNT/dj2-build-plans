"""Print plan rows with an anchor supplied locally. Python 3, standard library only."""
import argparse
import hashlib
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def main():
    index = json.loads((ROOT/"index.json").read_text())
    projects = {p["id"]: p for p in index["projects"] + index.get("assemblies", [])}
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("project", choices=projects)
    cli.add_argument("anchor", nargs=3, type=int, metavar="XYZ")
    group = cli.add_mutually_exclusive_group()
    group.add_argument("--phase")
    group.add_argument("--reserved", action="store_true", help="Show reserved cells for furniture, cables and access")
    group.add_argument("--changes", action="store_true")
    group.add_argument("--handoff", action="store_true", help="Only the current delegated subset")
    cli.add_argument("--remaining", action="store_true", help="Omit targets verified in the latest progress snapshot")
    cli.add_argument("--materials", action="store_true", help="Summarize target states without printing coordinates")
    args = cli.parse_args()
    if args.changes and args.materials:
        cli.error("Materials are counted for targets only")
    entry = projects[args.project]
    if "sources" in entry:
        source = json.loads((ROOT/entry["sources"]).read_text())
        fingerprints = dict(source["attachments"])
        for slug, part in source["projects"].items():
            if part["revision"] != projects[slug]["revision"] or part["path"] != projects[slug]["plan"]:
                cli.error("Assembly needs rebuilding for " + slug)
            fingerprints[part["path"]] = part["sha256"]
        for path, digest in fingerprints.items():
            if hashlib.sha256((ROOT/path).read_bytes().replace(b"\r\n", b"\n")).hexdigest() != digest:
                cli.error("Assembly source changed in " + path)
    if args.reserved:
        if "reservations" not in entry or args.remaining or args.materials:
            cli.error("Use --reserved alone with a plan that lists reservations")
        reservations = json.loads((ROOT/entry["reservations"]).read_text())
        if reservations["anchor"] != entry["anchor"] or reservations["axes"] != ["east", "up", "south"]:
            cli.error("Reservation anchor or axes differ")
        for x, y, z, reason in reservations["cells"]:
            print(json.dumps(dict(project=args.project, kind="reserved", reason=reason,
                                  xyz=[a + d for a, d in zip(args.anchor, (x,y,z))])))
        return
    plan = json.loads((ROOT/entry["plan"]).read_text())
    if plan["revision"] != entry["revision"] or plan["project"] != entry["id"]:
        cli.error("Index and plan differ")
    if args.phase and args.phase not in plan["phases"]:
        cli.error("Choose a phase from " + ", ".join(plan["phases"]))
    rows = plan["changes" if args.changes else "blocks"]
    if args.handoff:
        job = entry.get("handoff")
        if not job or job["revision"] != plan["revision"] or plan["status"] != "In progress":
            cli.error("No active handoff for this revision")
        if "positions" in job:
            if len(job["positions"]) != job["count"]:
                cli.error("Handoff target count differs")
            rows = [r for r in rows if r[:3] in job["positions"] and job.get("code", r[3]) == r[3]]
        else:
            rows = [r for r in rows if r[-1] == job["phase"] and r[:3] not in job["exclude"]
                    and job.get("code", r[3]) == r[3] and r[1] <= job.get("max_dy", r[1])
                    and job.get("min_dx", r[0]) <= r[0] <= job.get("max_dx", r[0])]
        if len(rows) != job["count"] or len({tuple(r[:3]) for r in rows}) != len(rows):
            cli.error("Handoff size or position conflict")
    if args.remaining:
        path = (ROOT/entry["plan"]).with_name("progress.json")
        if args.changes or not path.is_file():
            cli.error("Choose a target list with a progress snapshot")
        progress = json.loads(path.read_text())
        if progress["revision"] != plan["revision"]:
            cli.error("Progress belongs to a different revision")
        done = set(progress["completed_phases"])
        checked = {tuple(p) for p in progress["checked"]}
        available = {tuple(r[:3]) for r in plan["blocks"] if r[-1] not in done}
        if (not done.issubset(plan["phases"]) or len(checked) != len(progress["checked"])
                or not checked.issubset(available)):
            cli.error("Progress contains invalid or duplicate targets")
        rows = [r for r in rows if r[-1] not in done and tuple(r[:3]) not in checked]
    if args.materials:
        counts = Counter(code for x, y, z, code, label in rows if not args.phase or label == args.phase)
        for code, n in sorted(counts.items()):
            item = plan["palette"][code]
            print(json.dumps(dict(project=plan["project"], revision=plan["revision"], key=code,
                                  id=item["id"], meta=item["meta"], properties=item["properties"],
                                  count=n), separators=(",", ":")))
        return
    for x, y, z, code, label in rows:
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
