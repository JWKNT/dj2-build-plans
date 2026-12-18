# Roof Spring

**Built** · Workshop · Revision 1

Anchor at the Cincinnasite forge beneath the heater. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Mine through the east opening. The hopper sends cobble straight into the roof buffer of the [Stone Line](../../stone-line/). The south furnace still accepts material through the aisle drawer.
The structure contains the dry additions only. Keep the existing floor and marble opening. Follow the [fluid and transfer positions](cells.json) for the water, lava and generated block. The sign sits on the lintel.
During commissioning the southeast pool source returned in under three seconds. The builder mined seven times and reported each replacement in under 2.5 seconds. The window and walk stayed dry.

## Construction order

1. **wall** (13) Enclose the source, set the backstop and line the pool. Leave the drain clear above its graphite floor.
2. **feed** (1) Point the hopper east into the existing drawer. Check that a single cobble reaches the south furnace.
3. **bench** (3) Fit the bottom slab, lamp and crafting table along the east edge of the pool.
4. **cap** (1) Set the marble over the lava cell. Fill the four water sources and confirm the runoff goes into the drain before placing lava through the opening.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 13 |
| H | `minecraft:hopper` | 5 | enabled=true, facing=east | 1 |
| L | `divinerpg:aqua_lamp` | 0 |  | 1 |
| S | `minecraft:stone_slab` | 3 | variant=cobblestone, half=bottom | 1 |
| T | `minecraft:crafting_table` | 0 |  | 1 |
| W | `chisel:marble2` | 7 | variation=7 | 1 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)
