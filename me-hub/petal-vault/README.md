# Petal Vault

**In progress** · House lead · Revision 1

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Vault viewed from the hall](ceiling.svg)
Match the [hall](../) origin. Build only the infill. The drawing includes the existing ribs to show how the panels meet. The structure omits existing work. Leave the 105 open positions inside the magenta ring clear all the way up.
Use the [roof progress map](progress.svg) to locate open panels and check measured light. The [inspection](inspection.json) separates observed light during construction from the prediction for the finished roof. The model propagates block light from the lattice lamps one step at a time through air. It ignores sunlight and other light sources. Walk and measure each tier before opening it.

## Construction order

1. **eaves** (176) Start at the east rim and follow the outer corners. Keep two spaces above the temporary stairs open until the return trip.
2. **shoulders** (196) Join the axial lamps to the diagonal panels. Place the lights before the long silver infill.
3. **ridges** (152) Carry the paired cyan bands up to the inner ribs. Check light on the exposed side after each panel.
4. **crown** (28) Meet the graphite rim of the original ring. Keep the view of the sky from the controller.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| C | `minecraft:concrete` | 9 | color=cyan | 80 |
| E | `chisel:tyrian` | 13 | variation=13 | 300 |
| L | `chisel:glowstone1` | 15 | variation=15 | 20 |
| M | `minecraft:concrete` | 2 | color=magenta | 32 |
| S | `chisel:tyrian` | 15 | variation=15 | 120 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y +8

![Layer 8](layer-8.svg)

### Y +9

![Layer 9](layer-9.svg)

### Y +10

![Layer 10](layer-10.svg)

### Y +11

![Layer 11](layer-11.svg)
