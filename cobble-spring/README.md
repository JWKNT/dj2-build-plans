# Cobble Spring

**Built** · House lead · Revision 2

Anchor at the collection hopper just behind the oak drawer. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

**Retired.** The [Roof Spring](../forge-terrace/roof-spring/) now feeds the Stone Line. This drawing records the original generator. Leave the old trough dry.

The east aisle serves both the mining opening and the four-compartment drawer. The frame on the left marks cobblestone.
The structure contains the dry shell and empty storage. Set the drawer facing east by hand if the loader resets the facing. [Working cells and label](keep.json) are listed separately.

See the [spring hood](../spring-hood/) for the overhead trim and lighting above this machine.

## Construction order

1. **collection** (2) Place the oak drawer facing east. Attach the hopper to its back so the spout points east. Confirm transfer before closing the side.
2. **base** (13) Build the andesite base and dolomite ends over the solid floor. Keep the drain position open inside.
3. **rim** (10) Close the sides. Set a bottom slab over the drawer, leaving the upper half of the opening free.
4. **trim** (4) Frame the back with black metal and gold end caps.
5. **cap** (4) Cover the trough with four steel glass blocks after commissioning.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:andesite` | 7 | variation=7 | 12 |
| C | `chisel:glass` | 9 | variation=9 | 6 |
| D | `undergroundbiomes:sedimentary_stone` | 5 | type=dolomite | 8 |
| E | `chisel:tyrian` | 13 | variation=13 | 2 |
| H | `minecraft:hopper` | 5 | enabled=true, facing=east | 1 |
| J | `chisel:factory` | 6 | variation=6 | 2 |
| R | `storagedrawers:basicdrawers` | 2 | block=full4, facing=east, variant=oak | 1 |
| S | `minecraft:stone_slab` | 3 | variant=cobblestone, half=bottom | 1 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)
