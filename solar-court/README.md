# Solar Court

**Deck open · Two lithium batches collected · Steam tested** · [Deck](deck.json) · [Java structure](deck.nbt) · [Equipment and openings](equipment.json)

![Solar Court service aisles, isotope pair, boiler and evaporation plant](service.svg)

[Floor materials and rails](plan.svg) · [Boiler layers](boiler.svg)

Stand at the [Empowerer](../empowerer/). Count six tiles east and one south at floor level. The new northwest post sits on that corner. All plan coordinates count east, up and south from its base. The court projects over open air.

The blue stripe leads from the west doorway to the north face of the evaporation plant. The silver corners mark the service bench. Keep the western two graphite tiles open to the sky. The boiler sits on the east end of the bench. Keep the underside accessible and route compatible Ender IO conduits together. Leave row eight open behind the valves.

### Installation status

The 164 floor tiles and 52 railing pieces match the deck file. Both doorway lanes are open. The framed glass at the old entrance broke during removal. Keep both lanes clear.

The three courses are complete. The north-facing controller reports a formed plant. The two valves face the rear aisle. Leave the open center clear to the sky. The first batch yielded 2,843 mB of liquid lithium. The inlet tank, heater and drums are removable service equipment. The outlet tank doubles as a steam collector when the evaporator is drained and idle. Empty it and reset all six faces before switching duties.

Keep separate input and output tanks at columns 13 and 14 on row 7. Run water through first. Shut off the feed and drain the plant before returning brine for liquid lithium. Keep the output isolated from the supply.

### Isotope bench

The infuser reached 80,000 J on direct solar power. The first batch yielded 2,000 mB of D-T Fuel from 1,011 mB of lithium and 1,000 mB of deuterium. The right tank retained 11 mB of tritium. With the infuser facing north, the west port connects to the right tank on screen. Load deuterium into the left tank. The activator delivers tritium to the right tank directly. Put an empty gas tank in the center output slot. The first run paused through rain and started at dawn. If the lithium level holds steady, check the sky and weather before changing any ports. Leave the sky clear above both columns and keep the aisle at column 6 open for loading deuterium.

| Position (east, up, south) | Part | Orientation |
|---|---|---|
| 4, 1, 4 | Solar Neutron Activator | Face east into the infuser. Its upper block installs automatically. |
| 5, 1, 4 | Chemical Infuser | Face north toward the blue stripe. Receive tritium from the west and deuterium from the east. |
| 5, 2, 4 | Solar Panel V | Place directly on the infuser. |

Install the activator first while standing east of it. Approach from the north for the infuser and crouch to mount the panel. Leave the front clear for collecting D-T Fuel. The three parts need no external wiring.

### Bill of materials

| Surface | Count |
|---|---:|
| Big Tile | 53 |
| Graphite Tyrian | 59 |
| Blue Tyrian | 36 |
| Silver Tyrian | 17 |
| Neon Glowstone | 19 |
| Steel-Framed Glass | 32 |

The equipment file adds 37 Thermal Evaporation Blocks, one controller and two valves. Thirteen casing crafts yield 52. Fourteen go into fittings and one is spare. The water pass adds two Pressurized Fluid Tanks and a Reinforced Large Drum.

### Water pass

The drum sits on the deck under the inlet tank. The two tanks attach directly to the south faces of the valves. Keep the side faces passive and voiding off. The north face of each tank points toward the plant.

| Position (east, up, south) | Contents | Settings |
|---|---|---|
| 13, 1, 7 | 284,300 mB of water at startup | Passive drum |
| 13, 2, 7 | Water | Pull below and push north |
| 14, 2, 7 | Brine | Pull north |

Leave the aisle on row 8 clear. The inlet tank fills before the drum level starts dropping steadily. Check both levels. Keep the water batch below 320,000 mB so all the brine fits in the outlet tank.

The second run used 317,600 mB of water. It yielded 31,760 mB of brine, leaving just 240 mB free in the outlet tank. One charcoal supplied enough heat to finish both passes after filling the plant. The controller and recovered drum each showed 3,176 mB of liquid lithium. Use this batch size only with an empty outlet and no other supply connected.

### Heat and lithium pass

The [equipment plan](equipment.json) shows two configurations of the same four spaces. Seen from the rear aisle, facing north, column 13 is on the left.

| Height | Column 13 | Column 14 |
|---|---|---|
| Deck +2 | Fuelwood Heater facing south | Pressurized Fluid Tank |
| Deck +1 | Empty supply drum | Empty lithium drum |

1. Once the water drum and inlet tank are empty, disconnect the inlet. Cycling the north connection can draw a little brine back. Transfer any residue east to the brine tank and check the inlet again before lifting it.
2. Fit the heater directly against the exposed valve. One charcoal burned for 800 ticks and raised production from 0.171 to 15.72 mB per tick in the first trial. Keep the right drum disconnected while collecting brine.
3. Check both controller gauges at zero before changing the right tank from north pull to north push. The first pass returned 28,429 mB of brine. Wait for all of it to enter the plant.
4. Once the controller input is empty and the output shows liquid lithium, change the tank back to north pull. Confirm the amount matches the controller output before isolating the north face.
5. Push down into the empty right drum. Verify its contents by hand. Lift the filled drum before resetting the lower connection, since cycling modes can pull liquid back. Restore north pull for the next water batch.

Keep both drums accessible. Leave all fittings bare. The valves connect directly without ducts, covers or facades.

### Steam bay

![Four levels of the boiler with the service tanks and heater on the south face](boiler.svg)

The [boiler schematic](boiler.json) starts at **7 east, 1 up, 3 south** from the same deck origin. It leaves both entrance lanes and the aisle behind both machines open. The edge frame outlines a clear front window. The heater and stacked tanks face the rear service aisle.

The 36 blocks match the plan. The boiler formed with one Superheating Element. The first cold start converted 8,600 mB of water into 8,600 mB of steam using one charcoal. Read each course from north to south, looking down. To keep access from the north aisle, install the base first, then the rear wall, middle and front. Close the front window after checking the core.

```text
 Deck +1   Deck +2   Deck +3   Deck +4
   CCC       CGC       CGC       CCC
   CGC       GHG       GPG       CGC
   CCC       CWC       CSC       CCC
```

| Mark | Part | Count |
|---|---|---:|
| C | Boiler Casing | 24 |
| G | Structural Glass | 8 |
| W | Boiler Valve beside the heating element, water in | 1 |
| S | Boiler Valve beside the disperser, steam out | 1 |
| H | Superheating Element | 1 |
| P | Pressure Disperser | 1 |

Craft 32 casings in eight batches. Keep 24 for the frame and turn eight into two valves. The casing recipes use 32 lithium ingots, 32 Dark Steel ingots and eight Elevatium ingots. The two valves and two interior parts need four Cosmic Alloy in total.

At the back, the Fuelwood Heater sits on the deck against the southeast corner casing. The two Pressurized Fluid Tanks touch the valves directly. Use separate tanks with voiding disabled. Check that the structure forms before feeding water or fuel. Collect at least 4,000 mB of steam for four Steaming Restonia crafts. Keep the gas containers for D-T Fuel separate.

#### Starting a batch

1. Check that the heater and boiler are empty. Fit the empty steam tank above the water tank. Leave voiding off on both.
2. Set the north face of the top tank to Pull, then the north face of the lower tank to Push. Leave all other faces at None.
3. Confirm the boiler shows the full water charge. Load one charcoal into the heater. The steam gauge can stay empty while the upper tank collects the output.
4. Compare the collected steam against the original water charge. Reset both north faces to None before removing the upper tank for transport. Leave the rear aisle open and the valves accessible.

### Steaming Restonia on demand

[Placement and port plan](reaction.json) · The dedicated Pressurized Reaction Chamber has its own interface. The western chamber stays available for plastic.

Face the chamber south toward the open service aisle. Fit a full ME Interface directly beneath it. The pattern sends one Empowered Restonia Crystal up into the chamber. Use two Item Conduits on the north side to return the finished crystal to that same interface. Set extraction only on the chamber and insertion only on the interface. Keep both connections separate from the Chemical Infuser.

The tanks have changed since the original boiler test above. Verify the lower tank contains steam before opening its west outlet. Use three Ender Fluid Conduits to reach the east input of the chamber. Keep the upper tank separate.

Run two Ender Energy Conduits from the south face of the Tier V panel above the Chemical Infuser. Share the rear item bundle at height 1. Leave the panel clear overhead and the glowing tile east of the chamber intact.

Use three Basic Pressurized Tubes to send the gas from the west output back into the top input. Start with one crystal and 1,000 mB of steam. Verify that the 240 units of D-T Fuel drawn yield 180 units back at the input. Check for fuel still in the tubes before continuing. With full return, 840 units at the start and 11 buckets of steam support eleven crafts. The last craft leaves 180 units. Reserve extra fuel during testing.

The first 150-byte ME order made the plain crystal, empowered it and returned one Steaming Restonia to storage. The chamber refilled to 10,000 mB. The lower reservoir fell from 18 to 17 buckets with its west side set to None. The output gas gauge emptied and the input gauge stayed near full. The gauge resolution could not confirm the exact fuel balance.

Before returning the lower tank to water service, isolate the steam line and move its inlet to the upper steam tank. Verify the fluid at the new source before reopening extraction. The lower tank touches the boiler water valve.

The interface and lower return replace two cobblestone tiles. Ten glass cables run under row 6, from column −4 to 5 at height −1. Keep the south aisle clear along row 7.
