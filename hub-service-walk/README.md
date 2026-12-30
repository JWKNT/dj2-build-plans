# Hub Service Walk

**Built** · House lead · Revision 2

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Apply [Twin Lights](twin-lights/) after this plan. The east guard moves two blocks out and the walk now has three lanes. Leave the west branch open at the middle light.

Three granite steps lead east from Twin Lights to the [Thermal processing room](thermal/). The lit deck and guard are complete. Take **Energized Dark Dust** from any ME terminal. [Daybreak](thermal/meter.md) feeds itself below 512 dust when ME holds at least 28 coal and 9 bitumen. Keep the west intake clear. For manual batches, power the stop lever under the intake first.

The [hall](../me-hub/) service entrance follows the lower gallery. The fourteen new floor tiles run level at −6. Turn west at the middle lamp to reach the workshop feed. The [power layout](../me-hub/power.json) includes overhead mounts and the cable route.
Leave the new doorway at (4, −5, 6) open. The temporary end rail has been removed and the guarded gallery is accessible. The original gallery opening is at (4, −5, 21).
The five-block graphite post takes a west-facing ladder at (4, −5 through −1, 3). The ladder, hatch and insulated wiring are equipment. The working hatch and ladder have passed a round trip. Close the hatch after use.

## West access to the casting benches

Follow the west side of the service ring to the [casting walk](../me-hub/northwest-casting/#tool-benches-and-me-terminal). The guard at (−6, −5, −5) now opens onto a lit maintenance aisle under the casting tables. Keep the rail across the far end and leave the central lane open.

## Construction order

1. **walk** (14) From the old gallery, lay the first lattice lamp and continue north. Check the light before every step.
2. **edge** (28) Extend both graphite edges. Keep the insulated branch above the walk clear.
3. **guard** (27) Fit the side rails. Leave a west opening at (3, −5, 15) for the branch.
4. **west** (10) From the middle lamp turn west. Two more lamps mark the way to the relay landing.
5. **west end** (2) Close the far end with graphite before fitting the supports overhead.
6. **west edges** (20) Extend both sides back toward the junction.
7. **west rails** (20) Fit both guards. Check the junction from all three approaches.
8. **ladder post** (5) Build upward from the gallery deck. The ladder fits directly west of this support.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 102 |
| L | `chisel:glowstone1` | 15 | variation=15 | 5 |
| S | `chisel:tyrian` | 15 | variation=15 | 19 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 4, -5, 21 | E | Open the original gallery at the first lamp if still closed. |
| 3, -5, 15 | E | For revision 1, open the side rail at the middle lamp. Keep the floor. |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -6

![Layer -6](layer--6.svg)

### Y -5

![Layer -5](layer--5.svg)

### Y -4

![Layer -4](layer--4.svg)

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

## The lake window

![Side and return elevations](guard.svg)

The [31-block guard](guard.json) encloses three sides of the drop at the junction. Keep the graphite rail under the windows. The blue crossbar runs above eye level. Two open cells face west and one faces each branch. The torch below the south corner stays in place.

The center of the lane is four east, five down and eighteen south of the hub anchor. Leave this position clear for arrivals. All 103 positions around the screen were checked in place, including the cable route above. The eight walking tiles measured 12 to 14 block light.


## West forge crossing

At south 19, the [west forge crossing](forge-crossing-west/) opens one graphite guard block onto a lighted maintenance walk. Keep the graphite floor below it. Both levels of cable are accessible from inside the glass rails.
