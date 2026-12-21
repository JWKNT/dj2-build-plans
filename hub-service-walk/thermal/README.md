# Thermal processing room

**Deck, entrance, frame and canopy built** · North row powered · Revision 7

From the ME hatch, follow [Twin Lights](../twin-lights/) south toward the XP room. The entrance sits between the two northern Aqua lamps on the left. Count east, up and south from the center floor tile in [Aster Hall](../../me-hub/).

![Plan view of the two machine rows, lit deck, side rails and west entrance](room.svg)

[Block positions, station assignments, service routes and pack recipes](layout.json)

## Installed deck

The 11 × 13 deck sits one block below the service walk. Three black granite stairs rise west toward the two Aqua lamps. The lower floor keeps the center aisle clear of the overhead power wires.

[Java 1.12.2 structure](structure.nbt) · Align its northwest bottom corner at E7, level −7, S6. It contains the 143 floor tiles, 41 guard blocks, three stairs and one graphite support beneath the old rail at E7 S16. The structure omits machines and wiring.

The deck and guard use 83 graphite, 49 silver and 36 blue Tyrian blocks, 17 Neon lights and three black granite stairs. Apply this revision after Twin Lights. Remove the three old graphite blocks at E7, level −5, S11–13 only after the new guard and steps are in place. Keep the relay support and both lamps.

The middle landing at E7 S12 has two blocks of headroom beneath the MV relay. Walk through without jumping. The other 104 walking positions have at least three blocks of headroom. Before the frame was added, block light ranged from 10 to 14. Keep the three entrance lanes open when adding machinery.

## Daybreak

![East face and side elevations with block counts](frame.svg)

[Frame coordinates](frame.json) · [Java 1.12.2 frame](frame.nbt)

Apply the frame after the deck. The structure starts at E9, level −5, S6 relative to the hub floor. Its 69 blocks sit above the guard. Both side beams start under the hub and join the outer span. Ten Neon lights pick out the two side openings, the posts and the line above the sunrise view.

The center opening looks east across seven columns, S9–15. Keep three clear blocks above the rail through that opening. On the north side, the MV wire passes under the top beam. Leave its diagonal route clear and preserve the fuel connection at E12 S6.

Before the canopy went in, the 105 walking positions measured 10–14 block light. The 22 exposed upper faces measured 10–14.

## Canopy

![Daybreak ceiling plan viewed from above, with lamp positions and block counts](canopy.svg)

[Canopy coordinates](canopy.json) · [Java 1.12.2 canopy](canopy.nbt)

Start at E9, level −1, S7. The inset fills the space between the Daybreak beams. Its 99 blocks leave five clear levels over the deck. The silver field reflects the floor pattern, with four lamps on the E11 and E15 axes and a fifth directly over the center aisle. Stand under the center lamp and look east to check the open view.

Block light ranged from 10 to 14 across all 105 walking positions and 68 exposed upper faces. Keep the wire beneath the north beam clear.

## Processing

**Leave the intake empty. The line has power but has yet to run a batch.** All eight positions are on S8, level −6. The fronts face south toward the seven-block aisle.

| East | Station | Status | Planned route |
| --- | --- | --- | --- |
| 9 | Intake chest | Installed | Coal and bitumen only |
| 10 | Pulverizer | Installed | Coal to dust, sulfur to byproduct storage |
| 11 | Magma Crucible | Installed | Pulverized coal to liquid coal |
| 12 | Fractionating Still I | Installed | Liquid coal to refined oil, tar to the smelter |
| 13 | Fractionating Still II | Installed | Refined oil to refined fuel, sulfur to storage |
| 14 | Fluid Transposer | Installed | Dark ingot and 100 mB fuel to energized dark ingot |
| 15 | Induction Smelter | Installed | One tar plus one bitumen to dark ingot |
| 16 | Birch 1×2 drawer | Installed | Separate slots for the two ingots |

### Aisle signs

Hang the five Tyrian blocks from the canopy at level −2 on S8. Use blue at E11, E13 and E15, with silver between them. Mount the three oak signs on the south faces at S9. An existing wire runs through the level below, so keep the space under the signs open.

| West · E11 | Center · E13 | East · E15 |
| --- | --- | --- |
| Coal + Bitumen | Intake off | Dark Ingot |
| No oil blocks | Keep empty | Energized Dark |

Change the center sign when the line goes into service. The exact sign text and backing blocks are in the [layout file](layout.json).

### Power and service access

The existing MV relay over the middle entrance step feeds a new ceiling relay at E10, level −2, S9. A second insulated span drops to the connector at E10, level −4, S8. Six Basic Universal Cables run east from there at level −5 above the machines. Each machine showed 20,000 RF at rest except the Crucible, which showed 40,000 RF. Both wire curves are in the [layout file](layout.json) in hub coordinates.

Eight clear itemducts run behind the row at S7, level −6. The Crucible's north port is off. Keep the east end at E17 clear for service and leave the air block above the chest open for the lid.

The amber dot marks the chest servo. It requires a high redstone signal and currently has none. Its allowlist contains only bitumen. After reopening the panel, the filter accepted bitumen and rejected coal, sulfur, tar, pulverized coal and iron.

### Before the first batch

The west drawer sits one block behind and above the chest. Its upper compartment holds one sulfur. The empty lower compartment stays locked. The east drawer is locked and empty. Once both ingots are in use, assign a separate slot to each and confirm that the drawer retains its assignments.

Keep the intake off until then. For the first test, use a small batch and observe the tar and sulfur routes before adding more stock. The Pulverizer still needs automatic input enabled for coal. The servo needs a signal for bitumen. Check the smelter's two outputs separately, since feeding the Transposer and storing the plain ingot compete for the same product.

### Machine settings

The six panels have automatic output enabled and automatic input disabled. The top, bottom and front ports are off. The compass directions below are absolute. Stand in the aisle and face north. West is on the left.

| Station | West | North, behind machine | East |
| --- | --- | --- | --- |
| Pulverizer | Input | Secondary output | Primary output |
| Magma Crucible | Input | Off | All outputs |
| Both stills | Input | Secondary output | Primary output |
| Fluid Transposer | Input | Primary output | Input |
| Induction Smelter | Primary output | Input | Primary output |

Keep the Induction Smelter’s flux lock **off**. With it on, tar and bitumen compete for the same slot. With it off, both slots accept either ingredient. Limit each ingredient to one stack in the smelter.

The [layout file](layout.json) records the panel index for each face. Index 2 on the Crucible means all outputs. On the other machines it means primary output.

### Routing

Keep the two raw materials separate after the intake. Feed coal to the Pulverizer and send bitumen straight to the Induction Smelter. Only pulverized coal may enter the Crucible. It will also melt bitumen into crude oil, which would interrupt this line. Process oil sand or oil shale separately for three bitumen per block.

Pass liquid coal, refined oil and refined fuel east through neighboring machines. Route tar to the smelter. Keep sulfur away from the ingredient slots. Route dark ingots either to storage or west to the Fluid Transposer. The transposer accepts the ingot directly. Send the energized ingots to their own drawer slot.

Six coal yield 600 mB liquid coal. The first still runs three times for 300 mB refined oil, with a 75% chance of one tar each time. The second still runs twice for 200 mB fuel. This supplies two fills. Tar yield varies, so two fills do not guarantee two finished ingots.

Keep the south row free for six machines between two buffers. The lower service lanes in the plan are reserved space. The deck, frame and canopy structure files contain architecture only.
