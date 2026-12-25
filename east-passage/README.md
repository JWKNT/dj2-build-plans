# East Passage

**Built** · House lead · Revision 2

Anchor at the northern of the two lower east-facing stone brick steps at the grand stair landing. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Shower Steps](shower-steps/) give the XP bank a direct route to the raised room through the north side aisle. The [Shower Window](shower-window/) guards the drop at the east end of the steps.

The straight route connects the lower landing to the XP deck. Both lanes passed in both directions. Walk north before the second rise for the side aisle.
The sill, silver walk and blue border are existing surfaces. Use four stone brick stairs. The high sides face the XP deck.

## XP turn

[Deck and lights](xp-turn.json) · [Java structure](xp-turn.nbt)

Follow the dark floor north past the three steps to the XP drains. The route turns east at the glass rail. Walk under either Aqua Lamp to pass another player, or take the silver bridge north between them.

Keep the three steps and all tank faces in place. Raise both Aqua Lamps two blocks to the underside of the canopy. Open the space beneath them and the two adjoining bays on the west, stopping at the existing glass guard. Retain the silver lintel, the bridge posts one block farther north and the cable above the crossing.

The two lanes run seven blocks with three clear blocks overhead. Light levels at the 14 walking positions ranged from 11 to 14. The new route leaves all 18 tanks and 12 drains in place.

## West landing

[Landing blocks](west-landing.json) · [Java structure](west-landing.nbt)

At the bottom of the grand stair, look west between the two Workshop Lamps. The Aqua Lamp sits flush with the wall, leaving a clear three-by-four turning space next to the passage. Keep the graphite mark in the floor and the cable overhead.

Use the same anchor as the East Passage. Lift the two plain glass caps with a Glass Cutter. Recover the torch behind the southern cap before fitting its lamp. Take out the remaining glass beside the Aqua Lamp and move that lamp one block west into the stone wall. Keep the steel glass behind it intact.

The comparison covered 3,240 positions. Six blocks changed. Light measured 10–14 across 15 floor spaces and 24 stair and landing positions.

## Grand stair and kiln

[All 54 stair positions](stairs.json) · [Java structure](stairs.nbt)

Stand on the northern step of the lower east-facing pair. The main flight climbs south. The workshop and kiln flights share a footprint six blocks apart vertically. Keep the two kiln lights below the third row. Leave the factory floor under the three tank-side treads intact.

| Flight | Stairs | Uphill |
|---|---:|---|
| Main | 14 | South |
| West | 10 | South for four, then west for six |
| Lower landing | 4 | Two north and two east |
| Workshop | 6 | South |
| Kiln | 12 | South |
| Upper passage | 2 | East |
| Shower | 3 | South |
| Tank side | 3 | East |

The combined structure includes the stairs shown in this passage, the [shower](shower-steps/) and the [kiln](../kiln-bench/#kiln-stairs). Count those positions once. Each stair sits in the bottom half. The letters N, E, S and W give the uphill direction. Preserve the torches under the west flight.

## Construction order

1. **threshold** (2) Retain both masonry sill blocks under the old glass.
2. **rise** (2) Face both stone brick steps east. Each spans an open drop.
3. **span** (10) Preserve both rows of silver Tyrian and the north turn at the far end.
4. **deck** (4) Keep the blue border. Fit both steps against it and walk both lanes each way.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 2 |
| E | `chisel:tyrian` | 13 | variation=13 | 0 |
| F | `minecraft:torch` | 2 | facing=west | 0 |
| G | `minecraft:glass` | 0 |  | 0 |
| K | `minecraft:stone_brick_stairs` | 0 | facing=east, half=bottom, shape=straight | 4 |
| Q | `chisel:tyrian` | 0 | variation=0 | 0 |
| T | `chisel:cobblestone` | 7 | variation=7 | 2 |
| V | `chisel:tyrian` | 7 | variation=7 | 10 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| -1, 1, 0 | Q | Recover the head block first. |
| -1, 0, 0 | G | Clear one pane at a time and verify the stone sill below. |
| 0, 0, 0 | F | Clear the wall torch immediately before fitting this tread. |
| 6, 1, 0 | E | Exchange the graphite rim for a tread from the west. |
| -1, 1, 1 | Q | Recover the head block first. |
| -1, 0, 1 | G | Clear one pane at a time and verify the stone sill below. |
| 0, 0, 1 | F | Clear the wall torch immediately before fitting this tread. |
| 6, 1, 1 | E | Exchange the graphite rim for a tread from the west. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)
