# Fluix Mixer

**Built** · House lead · Revision 2

Anchor at the water source above the recessed lamp beside the inscribers. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

From the [workshop](../me-hub/southwest-workshop/), line the water source up with west 6, south 11. The two lanes on the press side run along south 8 and 9. Stand at south 13 to open the hopper.

Use the loose Nether Quartz count from the [metals aisle](../hub-drawer-gallery/#metals-aisle) to size a batch. Blocks and crystals share one drawer.

Feed equal counts of **Charged Certus Quartz**, **Nether Quartz** and **Redstone** through the hopper. For a single batch, place one in each of three slots. Stand on the south aisle while the crystals form. Step into the water to collect the purple output.

One test batch yielded two Fluix Crystals. Two cyan powder blocks also hardened at the east end. Both now form the lower stem of the feed support.

## Press side

![Graphite and glowstone relief and paired lamp cuts](crystal.svg)

The [bit pattern](crystal.json) supplements the full blocks in the Java structure. Center the crystal on the north face of the cyan crossbar, two blocks above the source level. The panel projects one sixteenth of a block into the upper part of the aisle. Keep both walking levels below it empty.

Two lamps face the mixer from the opposite counter. Each has a 36-bit star cut into its south face. Both retained block light 15. Together the cuts supplied the 72 gold bits in the panel.


## Construction order

1. **basin** (10) Recess a Neon lamp beneath the source. The original lamp stays one north under the back rim. Set the magenta centers between graphite corners and cap both ends in silver.
2. **water** (3) Place one source over the new lamp. Check that the flow reaches both ends.
3. **mast** (7) Raise a three-block cyan stem above the north rim. Extend the top north one block. Hang the three-wide crystal backing beneath that extension. Leave both lanes clear below it.
4. **feed** (2) Mount the chute on the south face of the stem and fit the hopper on top facing down.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 13 | variation=13 | 4 |
| C | `minecraft:concrete` | 9 | color=cyan | 7 |
| F | `minecraft:water` | 1 | level=1 | 2 |
| H | `minecraft:hopper` | 0 | enabled=true, facing=down | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 2 |
| M | `minecraft:concrete` | 2 | color=magenta | 2 |
| Q | `quark:chute` | 0 | enabled=true | 1 |
| S | `chisel:tyrian` | 15 | variation=15 | 2 |
| W | `minecraft:water` | 0 | level=0 | 1 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)
