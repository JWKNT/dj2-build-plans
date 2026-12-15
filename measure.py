"""Compare a local companion scene with a relative layout, one cell per block."""
import argparse
import json
from math import floor, hypot
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def draw(scene, radius=6, target=None, plan=None, anchor=None):
    px, py, pz = map(floor, scene["xyz"])
    visible = {tuple(map(int, k.split(","))): v.split("[")[0]
               for k, v in scene["surface"].items()}
    occupied = {tuple(map(int, p.split(","))) for p in scene.get("occupied", [])}
    overlay = {}
    if plan:
        ax, ay, az = anchor
        overlay = {(ax+x, az+z): code for x, y, z, code, _ in plan["blocks"]
                   if ay+y == py-1}
    out = [f"Feet {px} {py} {pz}    Floor Y {py-1}    North up"]
    mark = None
    if target:
        tx, ty, tz = target
        dx, dy, dz = tx-px, ty-py, tz-pz
        mark = tx, tz
        out += [f"Target block {tx} {ty} {tz}    East {dx:+}   Up {dy:+}   South {dz:+}",
                f"Horizontal distance {hypot(dx,dz):.2f}    Grid steps {abs(dx)+abs(dz)}"]
        if max(abs(dx), abs(dz)) > radius:
            out.append("Target outside view")
    offsets = range(-radius, radius+1)
    header = "        " + "".join(f"{d:+3}" for d in offsets)
    out += ["Visible cells     Columns east, rows south", header]
    for j in offsets:
        z = pz+j
        row = f"{j:+3}     "
        for i in offsets:
            x = px+i
            obstacle = any(visible.get((x, h, z), "minecraft:air") != "minecraft:air"
                           for h in (py, py+1))
            ground = visible.get((x, py-1, z), "minecraft:air") != "minecraft:air"
            symbol = ("@" if i == j == 0 else "!" if (x,z) in occupied else
                      "#" if obstacle else "." if ground else "?")
            row += f"[{symbol}]" if mark == (x,z) else f" {symbol} "
        out.append(row + f"  Z {z}")
    out += ["@ feet   ! occupied   # obstruction   . observed below   ? unknown",
            "Brackets mark the target column. Check the actual support before moving."]
    if plan:
        out += ["Planned floor only    + marks you, brackets mark the target", header]
        for j in offsets:
            row = f"{j:+3}     "
            for i in offsets:
                q = px+i, pz+j
                code = overlay.get(q, "-")
                row += f"[{code}]" if mark == q else f"+{code} " if i == j == 0 else f" {code} "
            out.append(row + f"  Z {pz+j}")
        out.extend(f"{c}  {v['id']}@{v['meta']}" for c,v in plan["palette"].items())
    return "\n".join(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", type=Path, help="Local scene.json from the companion")
    parser.add_argument("--radius", type=int, default=6, choices=range(1,17))
    parser.add_argument("--target", type=int, nargs=3, metavar=("X","Y","Z"))
    parser.add_argument("--project", choices=[r["id"] for r in json.loads((ROOT/"index.json").read_text())["projects"]])
    parser.add_argument("--anchor", type=int, nargs=3, metavar=("X","Y","Z"))
    args = parser.parse_args()
    if bool(args.project) != bool(args.anchor):
        parser.error("Supply both --project and --anchor for the comparison")
    plan = json.loads((ROOT/args.project/"plan.json").read_text()) if args.project else None
    scene = json.loads(args.scene.read_text())
    print(draw(scene, args.radius, args.target, plan, args.anchor))
