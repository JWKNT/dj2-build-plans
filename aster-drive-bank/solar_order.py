"""Count solar parts for one ME order. Pass an optional JSON map of stocked item IDs to quantities."""
import argparse
from collections import Counter
import copy
import json
from pathlib import Path


def order(tier, amount, stock=None, upstream=False, installed=False, diamond_charge=None, daybreak=False,
          osmium_stock=None, spare_first=False):
    records = json.loads(Path(__file__).with_name("solar-grids.json").read_text())
    by_item = {r["result"]: r for r in records["patterns"]}
    joint = {}
    spares = {}
    activations = {}
    if installed:
        by_item = {}
    if upstream or installed:
        data = json.loads(Path(__file__).with_name("recursive-orders.json").read_text())
        for key, row in data["recipes"].items():
            by_item.setdefault(key, {"count": row["yieldPerOperation"], "inputs": row["ingredients"]})
        if not installed:
            for row in records["plannedBranch"] + records["futureEnderParts"]:
                by_item.setdefault(row["result"], row)
        for key, row in data["fallbackRecipes"].items():
            spares[key] = {"count": row["yieldPerOperation"], "inputs": row["ingredients"]}
        if spare_first:
            # Replays orders from before the preferred recipe was installed.
            by_item.update(spares)
            spares = {}
            row = data["previousObsidianRecipe"]
            by_item["minecraft:obsidian@0"] = {"count": row["yieldPerOperation"], "inputs": row["ingredients"]}
        for group in data["jointProducts"]:
            for product in group["outputs"]:
                joint[product] = group["outputs"]
    workshop = {}
    if daybreak:
        if not (installed or upstream):
            raise ValueError("Select --installed or --upstream for Daybreak planning")
        for row in records["daybreak"]:
            if row["result"] not in by_item:
                by_item[row["result"]] = row
                workshop[row["result"]] = row
    inventory = Counter(stock or {})
    jobs, costs = Counter(), Counter()
    if not 1 <= tier <= len(records["tiers"]) or amount <= 0:
        raise ValueError("Choose tier 1 through 13 and a positive number of panels")
    panel = records["tiers"][tier - 1]["item"]
    if any(type(n) is not int or n < 0 for n in inventory.values()):
        raise ValueError("Use nonnegative integer stock counts")

    def get(key, count, stack):
        # The request is for new panels. Only intermediate stock offsets demand.
        available = min(count, inventory[key]) if stack else 0
        inventory[key] -= available
        remaining = count - available
        if not remaining:
            return
        spare = spares.get(key)
        if spare:
            # ME tries the preferred recipe first. If that runs short, use the stocked
            # ingredients of the second recipe and list the rest as preferred supplies.
            counts = [(live, live.copy()) for live in (inventory, jobs, costs)]
            started = copy.deepcopy(activations)
            make(key, remaining, stack, by_item.get(key))
            if costs == counts[2][1]:
                return
            for live, saved in counts:
                live.clear()
                live.update(saved)
            activations.clear()
            activations.update(started)
            runs = min(inventory[part] // n for part, n in spare["inputs"].items())
            covered = min(remaining, runs * spare["count"])
            if covered:
                make(key, covered, stack, spare)
                remaining -= covered
            if not remaining:
                return
        make(key, remaining, stack, by_item.get(key))

    def make(key, remaining, stack, pattern):
        inputs = pattern and (pattern.get("inputs") or Counter(i for i in pattern["grid"] if i))
        # ME skips a recipe that needs an item already being made above it, such as ingot to dust to ingot.
        if not pattern or any(part in stack + (key,) for part in inputs):
            costs[key] += remaining
            return
        size = pattern["count"]
        times = (remaining + size - 1) // size
        if "useOneOf" in pattern:
            action = activations.setdefault(key, {"items": 0, "useOneOf": pattern["useOneOf"]})
            action["items"] += times
        for part, n in inputs.items():
            get(part, times * n, stack + (key,))
        for product, units in joint.get(key, {key: size}).items():
            jobs[product] += units * times
            inventory[product] += units * times
        inventory[key] -= remaining

    get(panel, amount, ())
    result = {"make": dict(jobs), "supply": dict(costs), "remaining": dict(+inventory)}
    if tier >= 9 and (installed or upstream):
        # Keep off-network work separate. Use only the stock left after the ME job.
        recipes = json.loads(Path(__file__).with_name('wyvern-supply.json').read_text())
        cores, energy, basic = recipes
        rune = costs[cores['result']]
        laser = costs[energy['result']]
        if rune or laser:
            need = Counter()
            for recipe, count in ((cores, rune), (energy, laser)):
                for item, units in recipe['inputs'].items():
                    need[item] += count * units
            craft = max(0, need.pop(basic['result']) - inventory[basic['result']])
            for item, units in basic['inputs'].items():
                need[item] += craft * units
            result['wyvernPreparation'] = {
                'altarRuns': rune, 'mana': rune * cores['mana'],
                'laserRuns': laser, 'machineTicks': laser * energy['ticks'],
                'machineEnergy': laser * energy['ticks'] * energy['energyPerTick'],
                'laserEnergy': laser * energy['laserEnergy'], 'draconicCoresToCraft': craft,
                'shortfall': dict(need - inventory),
            }
    if daybreak:
        batches = []
        for key, row in workshop.items():
            if key in jobs:
                batches.append({"item": key, "quantity": jobs[key], "station": row["method"],
                                "inputs": {k: n * jobs[key] for k, n in row["inputs"].items()}})
                del result["make"][key]
        result["daybreak"] = batches
    # This companion estimate leaves the ME bill unchanged. Each spin returns
    # its blaze powder. Run one four-item batch at a time to reuse the powder.
    slime = costs["minecraft:slime_ball@0"]
    if slime:
        batches = (slime + 3) // 4
        result["riceAlternative"] = {
            "vanillaSlimeballsNeeded": slime,
            "fullBatches": batches,
            "rice": 6 * batches,
            "waterBucketFills": batches,
            "blazePowderToBorrow": 4,
            "blazePowderToReturn": 4,
            "extraSlimeballs": 4 * batches - slime,
        }
    # Estimate only the shortfall after consuming stock. These manual routes
    # do not add recipes or subtract ingredients from the ME quote.
    # The Arc Furnace now supplies leather. Its five inputs are in the ME bill.
    leather = jobs["contenttweaker:industrial_leather@0"]
    if leather:
        def scraps(item):
            held = min((stock or {}).get(item, 0), leather)
            batches = (leather - held + 7) // 8
            return {"useStored": held, "wholeHides": 2 * batches,
                    "surplusScraps": 8 * batches + held - leather}

        result["industrialLeather"] = {
            "needed": leather, "treatedLeather": leather, "stalicripe": leather,
            "sugar": leather, "buffalo": scraps("contenttweaker:buffao_hide_scrap@0"),
            "imp": scraps("contenttweaker:imp_leather_scrap@0"),
            "sodiumIfUsingInjection": 200 * leather,
        }
    # Include chamber demand from scheduled work and any manual supply.
    crystal = "contenttweaker:steaming_restonia_crystal@0"
    steam = jobs[crystal] + costs[crystal]
    if steam:
        result["steamingRestonia"] = {
            "empoweredRestonia": steam, "steamMB": 1000 * steam,
            "dtFuelInput": 240 * steam, "dtFuelReturned": 180 * steam,
            "dtFuelRequiredWithRecycling": 240 + 60 * (steam - 1),
        }
    obsidian = jobs["minecraft:obsidian@0"]
    if obsidian:
        result["obsidianFoundry"] = {
            "batches": obsidian, "cobblestone": obsidian,
            "lavaMB": 1000 * obsidian, "waterMB": 1000 * obsidian,
        }
    if activations:
        result["worldActivation"] = activations
    if jobs["minecraft:diamond@0"]:
        result["diamondMill"] = {
            "oreToProcess": jobs["minecraft:diamond@0"] // 2,
            "guaranteedDiamonds": jobs["minecraft:diamond@0"],
        }
    if diamond_charge is not None:
        if not (installed or upstream) or type(diamond_charge) is not int or diamond_charge < 0:
            raise ValueError("Supply the diamond charge in infusion units and select --upstream or --installed")
        operations = jobs["mekanism:otherdust@5"] + jobs["mekanism:reinforcedalloy@0"]
        units = max(0, 10 * operations - diamond_charge)
        discs = (units + 79) // 80
        stored = min(inventory["mekanism:compresseddiamond@0"], discs)
        new = discs - stored
        result["diamondInfuser"] = {
            "operations": operations, "chargeUsed": operations * 10,
            "chargeBefore": diamond_charge, "storedDiscsToUse": stored,
            "discsToOrderSeparately": new,
            "additionalRawDiamondsNeeded": max(0, new - inventory["minecraft:diamond@0"]),
            "chargeAfter": diamond_charge + discs * 80 - operations * 10,
        }
        extra = result["diamondInfuser"]["additionalRawDiamondsNeeded"]
        ore = (extra + 1) // 2
        result["diamondInfuser"].update(
            extraOreToProcess=ore,
            extraOreToGather=max(0, ore - inventory["minecraft:diamond_ore@0"]),
        )
    if osmium_stock is not None:
        if not (installed or upstream) or type(osmium_stock) is not int or osmium_stock < 0:
            raise ValueError("Supply whole compressor ingots and select --upstream or --installed")
        operations = jobs["mekanism:ingot@0"]
        feed = max(0, operations - osmium_stock)
        available = min(feed, inventory["mekanism:ingot@1"])
        missing = feed - available
        ore = (missing + 2) // 3
        result["osmiumCompressor"] = {
            "refinedObsidianIngots": operations, "loadedIngots": osmium_stock,
            "ingotsToLoad": feed, "useRemainingMEIngots": available,
            "extraIngotsNeeded": missing, "oreToTriple": ore,
            "extraOreToGather": max(0, ore - inventory["mekanism:oreblock@0"]),
            "richSlagNeeded": ore,
        }
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tier", type=int, choices=range(1, 14))
    parser.add_argument("amount", type=int)
    parser.add_argument("--stock", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--installed", action="store_true",
                      help="Use only the published ME patterns and list missing recipes as supplies")
    mode.add_argument("--upstream", action="store_true",
                        help="Include ME recipes and planned glass, dye and Ender Core recipes")
    parser.add_argument("--daybreak", action="store_true",
                        help="Plan solar crystal steps still outside ME")
    parser.add_argument("--diamond-charge", type=int, metavar="UNITS",
                        help="Report extra Compressed Diamond for the infuser, 80 units per disc")
    parser.add_argument("--osmium-stock", type=int, metavar="INGOTS",
                        help="Budget Refined Obsidian using osmium already in the compressor")
    parser.add_argument("--spare-first", action="store_true",
                        help="Use the older second recipes, as recorded orders did")
    args = parser.parse_args()
    if args.osmium_stock is not None and (args.osmium_stock < 0 or not (args.installed or args.upstream)):
        parser.error("--osmium-stock needs nonnegative ingots and either --installed or --upstream")
    if args.daybreak and not (args.installed or args.upstream):
        parser.error("--daybreak needs --installed or --upstream")
    if args.diamond_charge is not None and (args.diamond_charge < 0 or not (args.installed or args.upstream)):
        parser.error("--diamond-charge needs nonnegative units and either --installed or --upstream")
    stock = json.loads(args.stock.read_text()) if args.stock else {}
    print(json.dumps(order(args.tier, args.amount, stock, args.upstream, args.installed, args.diamond_charge,
                           args.daybreak, args.osmium_stock, args.spare_first), indent=2))
