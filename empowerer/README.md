# Daybreak east · Empowerer

**Open** · [Deck blocks](deck.json) · [Java structure](deck.nbt) · [Stations and conduit positions](equipment.json)

![Floor plan and power route with four connections](plan.svg)

Use the block directly beneath the Empowerer as zero. The original silver tile now holds the item conduit. It sits 23 east, 12 down and 12 south of the [central hub floor](../me-hub/) anchor. Count east, up and south in both files. North is up on the drawing.

Enter from the east side of the Reconstructor deck. The shallow steps face the gap just south of the ladder. Leave the ladder, hatch landing and lever clear. The elevated floor keeps the new power line below the walking surface. The underside stays open for maintenance.

## Site status

Both west steps are open. The original deck and power plans cover 178 positions. Apply the [solar update](routing.json) after building the deck. The 76 clear walking spaces measured light levels of 11–14.

All four stands charged to 80,000 FE before the first craft. For an Empowered Enori Crystal, put an Iron Gear on the north stand, a pressed Steel Gear on the east, a snow block on the south and AE2 Silicon on the west. Set the Enori Crystal in the center last. The test produced one empowered crystal. All stands emptied and read 79,980 FE each afterward.

The original bundle uses basic Energy Conduit and Fluid Conduit. The Ender Energy branch connects on the south face. Keep the XP input on the east and output on the north. The power line runs under the deck and needs no covers or facades.

## Installation

1. Confirm the existing power connection at W7, up one, S5. Check the mixed bundle without disconnecting the fluid line. Verify the power tier and source under load before extending it. Preserve the adjacent ME riser.
2. Install a temporary work platform and edge protection first. Keep the room closed to through traffic. Extend the power branch south one block, then east three blocks and down two. Take it north one block, east four and north again to the southern arm. Leave every conduit bare.
3. Build the cross one block below the walking floor. Run three blocks from the middle in each cardinal direction. Turn upward at all four endpoints. Each upper connection occupies a floor position directly under a stand. Keep those positions guarded until occupied. The deck structure leaves these four positions empty.
4. Complete the perimeter, lights and deck in straight rows. Check every walking tile. At the west entrance, replace two iron bars at W5 S0 and W5 S1 with lower stone slabs once the new landing is secure.
5. Install four Display Stands over the upward connections and the Empowerer on the middle silver tile. Each stand is three blocks from the center, with two blocks clear between them. Check all four charge readings, walk around both sides of each station and verify the light level before opening the entrance.

## Materials

| Material | Count |
|---|---:|
| Big Tile | 56 |
| Graphite Tyrian | 29 |
| Blue Tyrian | 15 |
| Silver Tyrian | 5 |
| Neon Glowstone | 15 |
| Steel-Framed Glass | 22 |
| Stone slab | 2 |
| Ender Energy Conduit | 29 |
| Display Stand | 4 |
| Empowerer | 1 |

The structure contains the deck, rails and steps. Use the separate equipment file for hand placement of machines and power. The existing feed is the green point on the right and is excluded from the material count.

## Reconstructor

[Relative placement and tested ME orders](reconstructor.json)

Use the light tile directly under the beam as the origin. Stand on the north side. The Precision Dropper sits to the west, facing east. The ME interface behind it faces north into the dropper. The glass cable runs south to the existing riser. Enable blocking and leave the beam path and lever clear.

One block south of the light, the Vacuum Chest sits below the existing energy conduit. Set range to two and fit an Advanced Item Filter. Allow Palis, Diamatine, Emeradic and Restonia crystals, Prismarine Shards, Soul Sand, Glod Crystals and Elevatium Ingots. The last two filter slots are for Enori and Void Crystals. Match metadata and disable ore dictionary matching. Add an Item Conduit to the energy bundle. Extract from below on green with redstone ignored. Insert west on green into the interface. The chest and the dropper need no separate energy cables.

For automatic service leave the north lever off. Power it to stop the beam for maintenance after clearing pending jobs. Avoid standing on the light during orders. The chest returns all eight filtered products to ME even if someone drops them by hand. Slot four takes one Redstone per Restonia Crystal. A single order increased the stored count from 1 to 7.

Slot five takes one Nether Quartz for one Prismarine Shard. The first 40-byte job returned four shards and increased stock from 14 to 18. The east stand at the Empowerer uses one shard per Empowered Palis. Keep Nether Quartz off the filter so the beam can convert it before the chest collects it.

Slot six takes one Sand for one Soul Sand. The first 20-byte order took stock from 6 to 8. Keep Sand out of the filter. A 168-byte Soularium order supplied 12 ingots from 12 Gold Ingots, 8 stored Soul Sand and 4 Sand. The E9 Alloy Smelter received the missing Soul Sand automatically. Two Palis Crystals also passed through the new filter.

Slot seven converts one Gold Ingot to one Glod Crystal. A 60-byte order delivered six crystals. Slot eight accepts one Empowered Crystal Bundle for one Elevatium Ingot. The first order delivered one ingot in 10 bytes. A second 46-byte order delivered two more from two ordinary Crystal Bundles and eight Solidified Experience. The Empowerer supplied both empowered bundles automatically. Keep both Gold Ingots and Empowered Crystal Bundles off the return filter.

Slot nine turns one Iron Ingot into one Enori Crystal and slot ten one Coal into one Void Crystal. Two of each arrived from 20-byte orders. The filter now lists all ten products and is full. Keep Iron Ingots and Coal off it. A Pattern Expansion Card gives the interface 18 slots.

## Solar crystal line

[Underfloor layout](routing.json) · [Recipes](../aster-drive-bank/solar-grids.json)

Use the position directly below the Empowerer as zero. The item line replaces the silver center tile. Under each stand, the power conduit and the item conduit share a block. Preserve the power link into the south arm.

The interface faces north into a wooden storage crate. Enable blocking before loading any patterns. The crate sends ingredients on green (2). The center returns completed crystals on blue (4) to the west face of the interface. The stands are insert only. Match metadata exactly, with ore dictionary matching disabled.

| Destination | Palis | Diamatine | Emeradic | Restonia | Glod | Bundle | Enori | Void |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Center | Palis Crystal | Diamatine Crystal | Emeradic Crystal | Restonia Crystal | Glod Crystal | Crystal Bundle | Enori Crystal | Void Crystal |
| North | Lead Gear | Platinum Gear | Vibrant Bimetal Gear | Signalum Gear | Lumium Gear | Solidified Experience | Iron Gear | Dark Bimetal Gear |
| East | Prismarine Shard | Vivid Alloy Ingot | Green Congealed Slime | Redstone Alloy Ingot | Energized Bimetal Gear | Solidified Experience | Steel Gear | Invar Gear |
| South | Moonglow Leaf | Cloud Berry | Spirit Herb | Infernal Bulb | Wildewheet | Solidified Experience | Snow Block | Flint |
| West | Enderium Base | Clay Block | Cactus | Bricks | Blaze Rod | Solidified Experience | Silicon | Charcoal |

Fit an Advanced Item Filter at each destination. Each now has eight entries and two spare slots. All recipes except the bundle have distinct ingredients in every position. The Glod trial delivered six Empowered Glod Crystals in a 1,251-byte order.

For the sixth pattern use one Crystal Bundle and four Solidified Experience. Each stand holds one, so all four stands can accept the same ingredient. Keep the center filter clear of experience. A 14-byte order delivered one Empowered Crystal Bundle. The Enori and Void patterns came last. One of each arrived on the first order, for 14 and 135 bytes. If the line stalls, check the crate, stand contents and charge before sending more items. Keep magnets clear of the Reconstructor next door.
