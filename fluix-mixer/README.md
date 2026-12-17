# Fluix Mixer

**Built** · House lead · Revision 1

Anchor at the water source above the recessed lamp beside the inscribers. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Feed equal counts of **Charged Certus Quartz**, **Nether Quartz** and **Redstone** through the hopper. For a single batch, place one in each of three slots. Stand on the south aisle while the crystals form. Step into the water to collect the purple output.

The test batch produced two Fluix Crystals. Both were collected and the hopper emptied. The two air blocks between chute and water allow a player to enter the trough.

The diagram includes the existing lit basin. A retrofit adds only five cyan blocks, one chute and one hopper.

## Press side

![Graphite and glowstone relief and paired lamp cuts](crystal.svg)

The [bit pattern](crystal.json) supplements the full blocks in the Java structure. Center the crystal on the north face of the cyan mast, two blocks above the source level. The panel projects one sixteenth of a block into the upper part of the aisle. Keep both walking levels below it empty.

Two lamps face the mixer from the opposite counter. Each has a 36-bit star cut into its south face. Both retained block light 15. Together the cuts supplied the 72 gold bits in the panel.

## Construction order

1. **basin** (9) Keep the flush lamp and eight existing rim blocks. The two silver ends mark the long axis.
2. **water** (3) Keep the source above the lamp. Let it flow to both ends. The F cells show the resulting flow.
3. **mast** (5) Start on the north magenta block. Raise a cyan stem three blocks and add an arm on each side of the middle block.
4. **feed** (2) Mount the Quark chute on the south face of the upper cyan block. Attach a downward hopper on top.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 13 | variation=13 | 4 |
| C | `minecraft:concrete` | 9 | color=cyan | 5 |
| F | `minecraft:water` | 1 | level=1 | 2 |
| H | `minecraft:hopper` | 0 | enabled=true, facing=down | 1 |
| L | `chisel:glowstone1` | 15 | variation=15 | 1 |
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
