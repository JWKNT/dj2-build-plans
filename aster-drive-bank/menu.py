"""Write menu.md from recursive-orders.json and names.json. Run after adding a pattern."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
GROUPS = [
    ("Solar panels", r"Solar Panel|Photovoltaic Cell"),
    ("Machines", r"Smelter|SAG Mill|Metallurgic Infuser|Crusher$|Enrichment Chamber|Assembler$|Assemblicator|Entangloporter|Transceiver|ME Interface|Growth Accelerator|^Furnace|^Chest$|Crafting Table"),
    ("ME storage, CPUs and cards", r"Crafting Storage|Storage Component|Crafting Unit|Co-Processing|Card$|Blank Pattern|Annihilation|Formation"),
    ("Conduits and cables", r"Conduit(?! Binder)|Cable|Quartz Fiber"),
    ("Frames and casings", r"Chassis|Frame|Casing|Machine Block|Machine Case|Crafting Base|Mirror|Reception Coil|Piston"),
    ("Circuits, processors and capacitors", r"Circuit|Processor|Capacitor|Printed Silicon"),
    ("Gears, plates and rods", r"Gear$|Plate$|Rod$|Stick$|Rope$|Axe$|Pickaxe$|Sheetmetal"),
    ("Glass and dyes", r"Glass$|Dye|Cactus Green|Lapis Lazuli"),
    ("Metals and alloys", r"Ingot|Alloy|Enderium Base|Block of (?:Steel|Enderium)|Dark Steel Block|Red Iron Compound"),
    ("Crystals and gems", r"Crystal|Core \(|Prismarine|Diamond$|Black Quartz$|Nether Quartz$|Fluix Seed|Piezallity"),
    ("Dusts and powders", r"Dust|Powder|Blend|Pulverized|Crushed|Composite|Conduit Binder|^Redstone$|Compressed|Grout"),
    ("Stone, wood and lights", r"Slab|Planks|Stone|Brick|Clay|Lantern|Obsidian|Soul Sand|Fluix Block|Block of|Quartz Block"),
    ("Everything else", r""),
]
TIERS = {name: n for n, name in enumerate(
    "I II III IV V VI VII VIII IX X XI Wyvern Draconic Chaotic Neutronium Infinity".split())}


def load(name):
    return json.loads((ROOT / name).read_text())


def labels(names):
    """Add the item ID wherever two items share a display name."""
    values = list(names.values())
    return {k: f"{v} (`{k}`)" if values.count(v) > 1 else v for k, v in names.items()}


def order(name, key):
    """Sort sizes by number and solar panels or cells by tier."""
    tier = next((TIERS[w] for w in name.split() if w in TIERS), 0) if "Solar" in name or "Cell" in name else 0
    kind = "Cell" in name
    size = re.match(r"\d+", name)
    return kind, tier, int(size.group()) if size else 0, name, key


def rows():
    """Yield group title and its sorted (name, id, yield, ingredients) rows."""
    names, recipes = load("names.json"), load("recursive-orders.json")["recipes"]
    groups = {title: [] for title, _ in GROUPS}
    for key, rule in recipes.items():
        title = next(t for t, pattern in GROUPS if re.search(pattern, names[key]))
        groups[title].append((names[key], key, rule["yieldPerOperation"], rule["ingredients"]))
    return {title: sorted(found, key=lambda r: order(r[0], r[1])) for title, found in groups.items() if found}


def raw():
    """Return ingredients with no pattern as (name, id, number of recipes using it)."""
    names, recipes = load("names.json"), load("recursive-orders.json")["recipes"]
    count = {}
    for rule in recipes.values():
        for key in rule["ingredients"]:
            if key not in recipes:
                count[key] = count.get(key, 0) + 1
    return sorted(((names[k], k, n) for k, n in count.items()), key=lambda r: (-r[2], r[0], r[1]))


def render():
    names, groups = load("names.json"), rows()
    total = sum(map(len, groups.values()))
    names = labels(names)
    out = ["# What ME can make", "",
           f"**{total} items on request.** Open any ME terminal, search the name, middle-click the item and enter an amount. "
           "ME makes the missing parts first. The preview lists anything it cannot supply in red.", "",
           "Per craft is the smallest batch. Ask for any number and ME rounds up.", "",
           " · ".join(f"[{t}](#{re.sub(r'[^a-z0-9 -]', '', t.lower()).replace(' ', '-')})" for t in groups)
           + " · [Raw stock](#raw-stock)", ""]
    for title, found in groups.items():
        out += [f"## {title}", "", "| Item | Per craft | Made from |", "|---|---:|---|"]
        for _, key, made, parts in found:
            listed = ", ".join(f"{n} × {names[k]}" for k, n in sorted(parts.items(), key=lambda p: (-p[1], names[p[0]])))
            out.append(f"| {names[key]} | {made} | {listed} |")
        out.append("")
    out += ["## Raw stock", "",
            "These have no pattern. Farms, the quarry, the ore line and players supply them. A shortage here stops the orders that use them.", "",
            "| Item | Recipes using it |", "|---|---:|"]
    out += [f"| {name} | {n} |" for name, _, n in raw()]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    (ROOT / "menu.md").write_text(render())
    print("menu.md", sum(map(len, rows().values())), "items,", len(raw()), "raw")
