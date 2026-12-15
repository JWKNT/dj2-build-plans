"""Walk the existing lake staircase with a local, operator-configured Companion v4.1.

Default mode reads the local anchor and prints the endpoints. Only --walk starts
movement. The command finishes on the center lane, before the portal paths.
"""
import argparse
from math import dist
from pathlib import Path
import sys
import time

def station(site, row):
    if type(row) is not int or not 0 <= row <= 63:
        raise ValueError("Choose a stair row from 0 to 63")
    return site["x"] - 22 + row, min(126, 127 - row), site["z"] + 3

def ready(state, player):
    if not (state["isolated"] and state["continuous"] and state["inWorld"]
            and state["name"] == player and state["dimension"] == 0 and not state["screen"]
            and not state["reason"] and state["hp"] == 20 and state["food"] >= 14):
        raise RuntimeError("Check the client, connection, isolation, health and food")

def locate(state, site, player):
    ready(state, player)
    if state["moving"] or not state["ground"] or state["ladder"]:
        raise RuntimeError("Stand still on a tread")
    x, y, z = state["xyz"]
    row = round(x - .5) - station(site, 0)[0]
    a, b, c = station(site, row)
    if dist((x, y, z), (a + .5, b, c + .5)) > .21 or abs(y - b) > .01:
        raise RuntimeError("Center on the high half of a tread in the middle lane")
    return row

def walk(call, site, player, end, sleep=time.sleep):
    station(site, end)
    row = locate(call("state"), site, player)
    while row != end:
        if locate(call("state"), site, player) != row:
            raise RuntimeError("Position changed before walking")
        x, y, z = station(site, row)
        next_row = row + (1 if end > row else -1)
        target = station(site, next_row)
        call("base", x - 2, y - 3, z - 2, x + 2, y + 4, z + 2)
        if call("block-light", *target) < 8:
            raise RuntimeError("Check light at the next tread")
        if call("shop-flight", *target) != "Stair":
            raise RuntimeError("Step declined")
        for _ in range(48):
            sleep(.1)
            state = call("state")
            ready(state, player)
            if not state["moving"]:
                break
        else:
            call("cancel")
            raise RuntimeError("Step timed out. Inspect footing")
        sleep(.35)
        if locate(call("state"), site, player) != next_row:
            raise RuntimeError("Stopped short. Check footing and traffic")
        row = next_row
        print("Reached row", row, flush=True)
    return row

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kit", type=Path, required=True, help="Your trusted local DJ2-Companion folder")
    parser.add_argument("--to", type=int, metavar="ROW", help="0 at the top, 63 at the lake")
    parser.add_argument("--walk", action="store_true", help="Move using the live isolated client")
    args = parser.parse_args()
    kit = args.kit.resolve(strict=True)
    if not all((kit / name).is_file() for name in ("atelier.py", "companion.py", "site.json")):
        parser.error("Choose a configured Linux Companion v4.1 folder")
    if args.walk and args.to is None:
        parser.error("Choose --to ROW before walking")
    if args.to is not None and not 0 <= args.to <= 63:
        parser.error("Row must be 0 through 63")
    if not args.walk:
        import json
        site = json.loads((kit / "site.json").read_text())
        for row in sorted({0, 63, args.to or 0}):
            print("Row", row, "feet", *station(site, row))
        return
    sys.path.insert(0, str(kit))
    import atelier
    if Path(atelier.__file__).resolve() != kit / "atelier.py":
        parser.error("Check the kit path")
    print("Finished at row", walk(atelier.call, atelier.SITE, atelier.NAME, args.to))

if __name__ == "__main__":
    main()
