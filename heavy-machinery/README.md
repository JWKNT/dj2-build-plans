# Heavy Machinery

**Built** · House lead · Revision 6

Anchor at the center floor tile under the future main controller. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

The [Foundry road inlay](../aster-foundry/#road-to-the-presses) extends across the threshold. Fit it after both shells. Keep the graphite marker at east 44.

![Heavy machinery plan](machine-map.svg)
Use the east road from [Aster Foundry](../aster-foundry/). This second section extends both banks four blocks deeper than the original expansion study. The road stays level. Its seven central lanes have at least seven blocks of headroom.
[Reserved equipment volumes](equipment.json) · Coordinates start at the main hall center. The structure contains the shell. Fit the machines separately using the Engineer’s Manual.
**North bank** · Put the five by five by five Arc Furnace at east 50–54, north 6–10, facing south. Hold two levels above it for feeds and the rear row for power and slag handling. Keep north 12–13 open for maintenance. The recessed center output faces the road.
**South bank** · Run the four presses east. Pair plates and gears on south 6 and 7, wire and rods on south 10 and 11. Load the upper west chest for gears and the west hopper on each other line. Collect all four products in ME. Share a return under each even-numbered press. Fit graphite Tyrian at floor level from east 50 to 54 under the other two. Route power above the heads. Leave south 9 clear across the room and keep the west approach to the terminal open on south 8.
The silver beam at east 51 runs from south 6 through 13. Hang the [press relay](press-power.json) under it at south 9. Two blocks of the original steel bank rail now carry the cable up to the source connector. Keep them open for the cable.
The Arc Furnace faces the press bank. Approach the cauldron from the road and use the stair on the right for top access.

## On site

**Open road** · The [machine gallery](../east-machine-gallery/) continues east. Omit the seven rail blocks at east 62, up 1, south −3 to +3 from the original shell. Leave the two lamps at −4 and +4 in place. The new end stop is at east 84.

The shell is complete. Both road arches connect the press room to the furnace bay. The silver beam carries the central relay above the presses. All five press spans are connected. All four presses have run production batches.

After the scaffolding came down, all 119 road positions were open with block light 11–14. Keep the seven lanes through the arches open.

The north face of the first pickup chest carries the [feed directory](equipment.json). **Line 03 takes plates for wire.** Use ingots on lines 01, 02 and 04.

### Press road windows

Two three-block windows join the [Foundry roof](../aster-foundry/#foundry-skylight) to the Arc Furnace bay. The three lamps in the crossbeam at east 43 mark the center and the two edges of the walking lanes. Keep the sign at east 42, south 3 in place.

![Twin press road windows and lamp beam from above](press-road.svg)

Start at east 46 against the existing beam and work west. Place the outer Steel Glass first in each strip, then fill toward the middle with Light Glass. The [placement list](press-road.json) covers 63 blocks. The [Java structure](press-road.nbt) starts at east 40, up 8, north 4. The road measured 10–14 block light. The top of the roof measured 11–14.

### Arc Furnace skylight

![Glass and lamp pattern above the press road](road-glass.svg)

The [glass roof](road-glass.json) closes the gap between the furnace and the presses. The two lit ribs at east 49 and 53 frame a window of 21 Light Glass blocks. Run Steel Glass along both outer edges and across the ends of the window, 24 blocks in total. Use the [Foundry skylight](../aster-foundry/#foundry-skylight) as the reference for the two finishes.

Align the [glass layer](road-glass.nbt) at east 48, up 8, north 4. Keep the [insulated line](arc-power.json) free below the center of the window at east 51. Leave the existing ribs and lamps in place. All seven lanes remain open with block light 11–14 at foot level.

### South press skylight

![Ceiling layout above the four metal presses](rack-glass.svg)

[Block list](rack-glass.json) · [Java structure](rack-glass.nbt) · [Power connections](press-power.json)

Use east 48, height +8, south 5 as the northwest corner. Fit the eight Steel Glass blocks along south 5 between the existing arches. Keep the full beam at south 6. The remaining windows run south 7–12. Their widths are three, two and three blocks from west to east.

The beam at east 51 supports the relay at south 9. Leave that beam and every cable in place. The new silver rib at east 54 has a lamp at south 8 and another at south 11. The two outer windows light the loading and return aisles. Block light measured 11–14 along the walks and 11–14 over the new roof.

### Press storage

The west-facing ME terminal between the two pairs of presses serves all four lines. **Load the upper container on the west and collect all four products in ME.** Follow the label under each hopper. On the gear line use the upper chest instead.

The lower west chest on 04 feeds the ME Import Bus. Putting steel there bypasses the rod press. Load the hopper one block above the chest at E50, level +2, S11. One steel ingot through that hopper added one steel rod to ME.

| Line | South | Load | Product | Destination |
| --- | --- | --- | --- | --- |
| 01 | 6 | Ingots in hopper | Plates | ME via chest 02 |
| 02 | 7 | Four ingots per gear in upper chest | Gears | ME via chest 02 |
| 03 | 10 | Plates in hopper | Wire | ME via chest 04 |
| 04 | 11 | Ingots in hopper | Rods | ME via chest 04 |

[Exact cable path and bus faces](press-storage.json) · [Ender IO connections, feeds and signs](equipment.json)

The tunnel output at east 34, height −1, south 8 faces east. Its glass cable follows south 8, jogs north around a beam and returns to south 8 at east 49. At east 50 the post rises through the floor. The north-facing import bus at +1 serves the gear chest and the terminal above it faces west. The second import bus sits at south 12 and faces north toward the rods. These three devices use three of eight channels on the branch.

Keep the Ninefold line independent at east 50, south 10. Fit a cable anchor on the underside of its cable at −1 **before** crossing below it at −2. Leave the surfaces accessible and bare. Match the tunnel output to the existing input with a saved card. Rewriting the input can disconnect the other branches.

**Eight pistons and three Simple Machine Chassis** · [Batch quantities and crafting grids](reserve-order.json)

Split 16 iron ingots equally between 01 and 04. Put 24 tin ingots in the upper chest of 02. Once each iron stack clears, send 12 steel ingots to 04 and 12 to 01. At the west terminal, check for eight iron plates, eight iron rods, six tin gears, twelve steel plates and twelve steel rods above the starting counts. The five deliveries took 107 seconds from the first stock check to the last return.

Saw two birch logs at E37 for twelve planks. Make 24 slabs and use all the iron parts for pistons. The steel parts make three casings. Turn those into machine blocks, use the tin gears for Thermal Machine Frames, then finish the chassis. The batch file lists the other ingredients under `additionalInputs`. Each grid shows one craft and the output count covers the whole row of crafts.

**Commissioning** · Eight iron ingots added eight plates to ME. Four more ingots added one gear. After joining the south pair, one copper plate returned two wires and one iron ingot added one rod. Use one ingot per iron rod in this pack. A separate withdrawal and return of a silver Tyrian block confirmed two-way access to main storage.

On **02** the old hopper fed one ingot per transfer. The gear mold needs all four together. Fit an Ender IO item conduit between the two west chests. Extract from above on Always Active and insert east into the press. Disable north toward 01 and down toward the pickup. A test batch of four iron ingots returned one iron gear to the lower chest.

**Press returns 01 and 02** share the six conduits under 02. At east 54, both east chests extract down into green on Always Active. The west end below chest 02 inserts up on green. The old brown connection below 01 has been removed. Keep the gear feed above 02 separate from the return. If plates remain in the discharge chest, check the extraction color at the east end of 01.

**Press returns 03 and 04** share the six conduits under 04. At east 54 and height +1, link the wire extractor south into the rod extractor. Both pull from above on green with Always Active selected. Run down under 04, then west to east 50 and insert up into chest 04. Import through its south side.

Test wire and rods through the terminal before retiring the five old wire conduits at floor height. Preserve the entire ME line at −1 under 03. The independent line below it crosses at east 50.

### Press supports

[Fifteen graphite blocks](press-supports.json) · [Java structure](press-supports.nbt)

![Two plans for the floor and its underside](press-supports.svg)

Place the northwest bottom corner at east 50, height −1, south 6. The structure adds fifteen solid graphite Tyrian blocks. Confirm that both outputs use the green return before removing the brown conduit under the plate chest. Keep all five floor blocks under each of lines 01 and 03 solid.

The gear beam runs below the return from east 50 to 54 at south 7. The rod beam starts at east 51 at south 11. Keep the space at east 50 open above the rod cable. The colored cells locate services on each level. Unmarked cells show context and should stay as found.

Approach from the service walk via the step at east 35. The tunnel sits over the neighboring step at east 34. The three walking lanes between east 48 and 56 stay open, with block light of at least 9.

### Power and furnace

The [insulated supply](arc-power.json) runs straight across the road at east 51, from south 9 to north 6. The shorter span angles west to the rear relay at east 49, north 13. Its drop feeds the middle input. Keep the machine gallery branch on the rear relay. The two rear service lanes are open and measured 12–14 at foot level.

All 77 parts in the [Arc Furnace layout](arc-layout.json) formed successfully. The furnace charged from zero to 64,000 IF. All three original graphite electrodes are installed. Check sustained power during the first production batch.

Before installation, the 119 open road spaces registered light levels 11–14. Both decks had 104 open spaces each. The north deck measured 8–14 and the south deck 11–14. Check the rear lanes again after fitting the equipment.

## East stair

The silver post carries the [road sign](equipment.json) `< ARC | STAIRS >`. Face north from the road for the furnace on the left and the stair on the right.

![Plan and unfolded climb to the three feed positions](arc-access.svg)

Start at east 57, north 4 and climb toward the back of the bay. Turn west on the landing and follow the gallery south. The [flight, silver supports and glass rails](arc-access.json) are in place. Align the [structure](arc-access.nbt) at east 55, up 1, north 9. The sixteen Light glass blocks wrap the outside of the turn and separate the two flights. Leave the west side of the gallery open for the furnace.

The crew walked the entire route in both directions after fitting the silver column. Light at foot level measured 10–12. The closest glass sits 0.83 blocks from the sampled diagonal wire. Keep the area behind the furnace open for the power drop and slag outlet.

The three feed positions are visible from step 6, at distances of 3.06 to 3.66 blocks. A silver column on the striped floor tile supports the front of the gallery. The furnace controls remain accessible from the road.

## Construction order

1. **road** (162) Continue the silver road east with a graphite edge. Keep the middle seven lanes clear.
2. **guard** (79) Install perimeter protection as you go. Carry the existing two striped plates to the far end.
3. **arc** (140) Build the wider north bank with a solid graphite foundation. Keep two rear lanes free for service.
4. **presses** (140) Align each pair with the yellow floor markers. Keep both ends of each conveyor accessible.
5. **piers** (64) Start at the black feet and build the matching lamp posts. Set the yellow collar below the silver shoulder.
6. **beams** (106) Bridge across the road and link both equipment banks above the intake and power routes.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| E | `chisel:tyrian` | 13 | variation=13 | 323 |
| L | `chisel:glowstone1` | 15 | variation=15 | 78 |
| S | `chisel:tyrian` | 15 | variation=15 | 270 |
| Y | `chisel:factory` | 6 | variation=6 | 20 |

## Changes to existing blocks

Check the expected key at every location. Pause on a mismatch.

| Offset (east, up, south) | Expected | Instruction |
|---|---|---|
| 44, 1, -3 | E | Unlock this lane only as the deck advances. Move the rail to the working edge until the new end is closed. |
| 44, 1, -2 | Y | Unlock this lane only as the deck advances. Move the rail to the working edge until the new end is closed. |
| 44, 1, -1 | E | Unlock this lane only as the deck advances. Move the rail to the working edge until the new end is closed. |
| 44, 1, 0 | E | Unlock this lane only as the deck advances. Move the rail to the working edge until the new end is closed. |
| 44, 1, 1 | E | Unlock this lane only as the deck advances. Move the rail to the working edge until the new end is closed. |
| 44, 1, 2 | Y | Unlock this lane only as the deck advances. Move the rail to the working edge until the new end is closed. |
| 44, 1, 3 | E | Unlock this lane only as the deck advances. Move the rail to the working edge until the new end is closed. |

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

### Y +7

![Layer 7](layer-7.svg)

### Y +8

![Layer 8](layer-8.svg)

### Y +9

![Layer 9](layer-9.svg)

## Twin beams above the road

[38 blocks](gantry.json) · [Java structure](gantry.nbt)

Count east 49 and 53 from the controller. Each beam runs from north 5 to south 5 at level +8, between the existing headers. Leave the three columns between the beams clear for the insulated MV line. Check the actual wire sag before installing either bracket.

Both beams use this elevation, looking west with north on the right. Each character represents one block. The brackets hang over the outer aisles, leaving seven blocks of headroom across the seven central lanes.

```
+8  SSBBSLSBBSS
+7  EB       BE
+6  EL       LE
```

For the pair, cut 12 silver (S), 12 blue (B) and 8 graphite (E) Tyrian blocks. Fit six neon glowstone lamps (L). Build inward from both headers, close the center with a lamp, then hang the brackets from the underside. The structure omits the staging, wires and headers.

Both beams are in place. The crew checked all three furnace spans and all five press spans. The road from east 46 through 56 has seven clear lanes. The closest sampled gap to the wire was 1.06 blocks.

The [furnace sign](arc-sign.json) sits on the south face of the graphite pillar at east 47, level +2, north 6. The [sign template](arc-sign.nbt) includes the lettering. Keep the gap to its right open for rear access.
