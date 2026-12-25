# Harbour Of Doors

**Built** · House lead · Revision 4

Anchor at the middle stair block level with the sandstone court, facing the Nether gate. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

![Portal assignments and through routes](berths.svg)
Two walks leave the court on either side of the Grand Stairs. Take the north walk west to [Lantern Pier](../lantern-pier/) and follow the limestone stripe to the beach. The South walk and three service crossings retain their original routes.
[Gate directory](directory.md) · [Bay coordinates](bays.json) · [N3–N6 rows and supplies](north-rows.md) · [West harbour work orders](orders.md)
The active gates are Aether at N1 and Erebus at N2. Preserve the glowstone frame and the [Erebus keystone, leaves and stone frame](erebus.json).
Eden through Mortum now use N3 through N7. At the last crossing, step one block north to follow the three lanes to the flat Arcana ring. Preserve the waterfall just south of this platform.
The deck at west 23, north 4 is the pier origin. Continue 30 blocks west and turn north at the four lanterns. The shared deck appears in both plans. Count its 137 blocks only once. Follow the pier file beyond north 13.
The four corner lights mark the beach turn. The north pier now has three clear lanes through the bend. The beach path between Skythern and Mortum is also three blocks wide.
The [harbour stair](../harbour-stair/) shares this anchor. Its three lanes descend from the upper landing.
The [North Beach](north-beach/) steps down from the timber path beside the gate at the foot of the stair. The [South Strand](south-strand/) follows the flower garden toward Pearl House.

The [Nether Landing](nether-landing/) joins both sides of the court above the mine stair.

## Construction progress

![Verified positions by column](checked.svg)

Use the [construction record](progress.json) for individual blocks. A full column includes the deck, any railing and all arch blocks above it. Check the site before building in a column that has no report yet.

## First crossing

**N1 is the active Aether gate.** From the stair, turn north for the glowstone frame. S1 on the south walk is reserved for Iceika. Take the blue pier west to the first arch. The three-wide crossing just beyond the arches links the two piers. A lamp marks its center.

**N2 is active.** The second arch stands just west of the first crossing on the north side. Keep the keystone and its supporting blocks intact.

**N3 is ready for the Eden frame.** Follow the pale stripe west past the Erebus gate. Turn north at the next pair of lamps. Keep the five by five floor inside the blue rails clear. The [construction record](progress.json) includes the arch and landing.

**N4 and N5 are ready for the Wildwood and Apalachia frames.** Both openings remain empty. Continue west from Eden and count the lit arches in order. Turn toward the south pier for the second crossing.

**N6 is ready for the Skythern frame.** Turn north before the beach walk. The last pair of lamps marks the entrance. Keep the five central lanes of the landing clear. The four tall lamps beyond it mark the three-wide route to shore.

**The north guard now reaches the beach turn.** Keep both ends of the crossing open between west 37 and 41.

**S2 is ready for the Underworld frame.** The arch and landing are complete. Leave the opening empty until activation. The first crossing leads to the active Aether gate.

**S3 has a clear landing for the Abyssal Wasteland.** Follow the limestone walk west beyond the Underworld bay. Turn south at the third marble stripe. Check the Gateway Key footprint separately before use. The arch is decorative and the opening remains empty.

**S4 has a shared landing for the Deep Dark and Void.** Turn south at the next light beyond the Wasteland bay. Keep the marble stripe clear for two-way traffic. The Deep Dark portal is installed in the west kiosk, between the two lit posts. Its marker is above the pad. Keep the east side open for the Void. Stay on the marble stripe to pass through the bay without stepping on the pad.

[S4 stair coordinates and removal order](s4-landing.json) · [Java structure](s4-landing.nbt)

![New connection between the mining deck and S4](s4-landing.svg)

From the lower Works lift go east 13 blocks, then turn north between the two blue lamps. Walk down the three-wide steps to the marble stripe. The lower tread occupies W36 through W34 at S11, the south edge of the original S4 clearance. Keep both kiosks, the stripe and headroom above the steps free.

The overlay uses Harbour coordinates. Fit the 21 floors, close the new glass rail and light all three corners before opening the old edge. Remove just five panes and the northern two-block post. Keep the post at W36 S19. Install all six stairs from below facing south.

<a id="s4-pad-check"></a>

**S4 pad check, December 25.** From the lower Works lift we confirmed one installed portal in the west kiosk, with block light 13. Verify the block property `type=deep_dark` from the landing. The placed block reads `extrautils2:teleporter@3` and the recipe output reads `extrautils2:teleporter@1`. An empty ME search is expected while the pad is installed. Leave the first trip to the players.

**S5 is reserved for Ender Utilities.** The next lit arch west of the Deep Dark and Void landing leaves space for the linked frame and panel. Keep both sides clear for return travel.

## Second crossing

**The second crossing is open.** Follow the center lamp between Apalachia and the south pier. The three limestone lanes connect the two walks between the fourth and fifth south arches.

On the south walk, look for the lamps at west 31 and west 47 on either side of the crossing. Follow the inner rail to its last lamp at west 55, just before the waterfall crossing.

**S6 is reserved for Draconic Evolution.** From the second crossing, go west past the Ender Utilities arch. Turn south at the next marble stripe. The landing has room for the dislocator receptacle and frame. The entrance and return path are clear.

## West end

**N7 is reserved for Mortum.** Pass between the beach lanterns and turn north at the next marble stripe. The arch is in place. All 32 open tiles have at least two blocks of headroom and light level 12 or higher.

**N8 is reserved for Arcana.** Continue west past Mortum to the waterfall. Enter through the three-block opening and turn north. All 57 open tiles have light level 11 or higher. The low blue rail leaves a view of the falls from the back of the landing. Keep the five by five space clear for the horizontal ring. Both destinations remain inactive.

**S7 is reserved for Vethea.** Follow the last marble stripe south. The lamps sit in the rails and arch to leave space for a lightproof room and a return path.

## Third crossing

The last crossing at the waterfall is open. From Vethea, walk west and take the three lanes north. Turn left on the far side for Arcana. Turn right for Mortum and the beach.

## Beach turn

Four two-block posts mark the corners at west 51 and 55, north 2 and 6. The crossing stripe points north to shore. Continue straight west for Mortum and Arcana. All 30 walking tiles at the junction have two clear blocks above the deck and a minimum block light of 11.

## Construction order

1. **lantern** (125) Preserve the beach path. The four corner posts and their supports are listed under the north walk.
2. **north-walk** (322) Follow the spruce edge west with a three-wide aisle. Fit the first lamp in the middle. Guard the unfinished end.
3. **north-bays** (451) Fan out from the aisle in order from the stair. Fit the two rear lanes and clipped corners before opening any gate.
4. **north-arches** (147) Build the two blue piers on the edge rails. Join them above the installation area and light the center.
5. **south-walk** (353) Follow the spruce edge west with a three-wide aisle. Fit the first lamp in the middle. Guard the unfinished end.
6. **south-bays** (385) Fan out from the aisle in order from the stair. Fit the two rear lanes and clipped corners before opening any gate.
7. **south-arches** (147) Build the two blue piers on the edge rails. Join them above the installation area and light the center.
8. **crossings** (63) Join the two sides beneath the staircase. Retain the steps above. Check the overhead space at both ends of each crossing.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `atum:limestone` | 0 |  | 460 |
| B | `chisel:tyrian` | 11 | variation=11 | 545 |
| K | `undergroundbiomes:igneous_stone` | 1 | type=black_granite | 712 |
| L | `chisel:glowstone1` | 15 | variation=15 | 164 |
| M | `chisel:marble2` | 7 | variation=7 | 112 |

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
