"""Suggest a single installed ME panel request from a stock snapshot."""
import argparse
import json
from pathlib import Path
import runpy

folder = Path(__file__).parent
order = runpy.run_path(str(folder / 'solar_order.py'))['order']
panels = [r['item'] for r in json.loads((folder/'solar-grids.json').read_text())['tiers']]
recipes = json.loads((folder/'recursive-orders.json').read_text())['recipes']


def stage(tier, amount, stock, max_starters=32, max_units=1060, osmium_stock=None,
          spare_first=False):
    """Credit stock at lower tiers and count the target as new panels."""
    if type(max_starters) is not int or max_starters < 0 or type(max_units) is not int or max_units < 1:
        raise ValueError('Choose a nonnegative starter limit and a positive output limit')
    if not isinstance(stock, dict):
        raise ValueError('Use an item ID to count mapping for stock')
    target = order(tier, amount, stock, installed=True, osmium_stock=osmium_stock, spare_first=spare_first)
    result = dict(target=panels[tier-1], additional=amount, supply=target['supply'], nextOrder=None)
    for i in range(tier-1, -1, -1):
        key = panels[i]
        size = recipes[key]['yieldPerOperation']
        # Bound the search even for a full endgame build. Each request is a whole batch.
        # Reserve at least one batch even when existing panels cover the starter cost.
        cap = max(size, min(max(32, max_starters), max_units) >> i)
        wanted = min(target['make'].get(key, 0), cap)
        wanted -= wanted % size
        for n in range(wanted, 0, -size):
            lot = order(i+1, n, stock, installed=True, osmium_stock=osmium_stock, spare_first=spare_first)
            if lot['supply']:
                continue
            if osmium_stock is not None and lot['osmiumCompressor']['ingotsToLoad']:
                continue
            units = sum(lot['make'].values())
            if units > max_units or lot['make'].get(panels[0], 0) > max_starters:
                continue
            result['nextOrder'] = dict(tier=i+1, item=key, count=n, before=stock.get(key, 0),
                                       expected=stock.get(key, 0)+n, outputUnits=units,
                                       panelJobs={p: lot['make'][p] for p in panels if p in lot['make']})
            return result
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tier', type=int, choices=range(1, 14))
    parser.add_argument('amount', type=int)
    parser.add_argument('--stock', type=Path, required=True)
    parser.add_argument('--max-starters', type=int, default=32, help='Limit newly made Tier I panels')
    parser.add_argument('--max-units', type=int, default=1060, help='Limit all recipe outputs including intermediates')
    parser.add_argument('--osmium-stock', type=int, help='Osmium ingots already loaded in the compressor')
    parser.add_argument('--spare-first', action='store_true', help='Use the older second recipes, as recorded orders did')
    args = parser.parse_args()
    print(json.dumps(stage(args.tier, args.amount, json.loads(args.stock.read_text()),
                           args.max_starters, args.max_units, args.osmium_stock, args.spare_first), indent=2))
