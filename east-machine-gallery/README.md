# East Machine Gallery

**In progress** · House lead · Revision 4

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Road, machine counters, and future stair](gallery.svg)
Walk east from [Heavy Machinery](../heavy-machinery/). Face north at the blue dividers. From left to right the four stations handle enrichment, crushing, smelting and osmium compression. Each has its own input on the left and output on the right. Keep osmium in the compressor supply slot.
[Equipment and cable positions](equipment.json) · Install a separate pair of itemducts behind each station. Put a servo at the input crate and set the machine to eject east. Keep both service lanes clear. Test each return before moving the next machine.
The [lower level study](depths.json) reserves a spiral under the south landing. It descends 123 blocks to two facing drawer walls and a sealed room with a nine by nine floor. Leave the temporary rail at south 4 until the landing below it is enclosed. Keep the room lit and inactive.
The new road measured 11–14 block light across all 147 walking positions. The 49 clear tiles on the south landing measured 12–14. The east return leads to the ducts behind the counters.
The intake crates and return crates are installed. Each of the four isolated pairs of itemducts has a south-facing servo at the intake. All four redstone tabs were checked again after selecting Ignore. Test power and item movement before releasing a machine for general use.
**Shell complete.** The 614 permanent blocks include a pair of lattice lamps along the outer return rail. The 18 tiles on the return and all 45 behind the stations measured 11–14 block light. The five roof ribs leave the top open for service. The four signs number the stations from west to east.

## Construction order

1. **road** (198) Extend the silver road east by 22 blocks. Fit each center light before moving beyond it.
2. **rail** (28) Move the two stripes to the new stop. Keep temporary graphite guards at both future entrances until each bank is ready.
3. **deck** (101) Lay the outer access lanes around the cable channel. Feed the machines from below.
4. **edge** (26) Enclose the rear walk. Keep the two service lanes open.
5. **piers** (38) Separate the four counters with blue steel and gold uprights.
6. **hood** (60) Leave space for the machines at the bottom. Label each counter from the road.
7. **canopy** (30) Connect the five ribs above the rear lanes. Hang one light above each station.
8. **landing** (72) Cover the entire south platform before cutting into the stairwell. Keep the center removable.
9. **balustrade** (23) Close three sides of the landing with graphite and lamps. Open the five guard positions along the road once the floor is secure.
10. **return** (38) Keep both turns open. The outer rail includes lamps at north 6 and north 10.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| B | `chisel:tyrian` | 11 | variation=11 | 30 |
| E | `chisel:tyrian` | 13 | variation=13 | 250 |
| L | `chisel:glowstone1` | 15 | variation=15 | 74 |
| S | `chisel:tyrian` | 15 | variation=15 | 258 |
| Y | `chisel:factory` | 6 | variation=6 | 2 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 62, 1, -3 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, -2 | Y | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, -1 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 0 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 1 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 2 | Y | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 62, 1, 3 | E | Remove only as the next lane opens. Protect both ends until the deck is complete. |
| 81, 1, -4 | E | Open the passage after the outer rail is in place. |
| 82, 1, -4 | E | Open the passage after the outer rail is in place. |
| 83, 1, -4 | E | Open the passage after the outer rail is in place. |
| 80, 1, -8 | E | Open the passage after the outer rail is in place. |
| 80, 1, -9 | E | Open the passage after the outer rail is in place. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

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

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)
