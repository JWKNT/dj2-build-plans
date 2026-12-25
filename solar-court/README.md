# Solar Court

**Deck open · Producing brine** · [Deck](deck.json) · [Java structure](deck.nbt) · [Evaporator and openings](equipment.json)

![Solar Court floor and middle course of the evaporation plant](plan.svg)

Stand at the [Empowerer](../empowerer/). Count six tiles east and one south at floor level. The new northwest post sits on that corner. All plan coordinates count east, up and south from its base. The court projects over open air.

The blue stripe leads from the west doorway to the north face of the evaporation plant. The silver corners mark the service bench. Keep the western two graphite tiles open to the sky. The planned boiler sits on the east end of the bench. Keep the underside accessible and route compatible Ender IO conduits together. Leave row eight open behind the valves.

### Installation status

The 164 floor tiles and 52 railing pieces match the deck file. Both doorway lanes are open. The framed glass at the old entrance broke during removal. Keep both lanes clear.

The three courses are complete. The north-facing controller reports a formed plant. The two valves face the rear aisle. Leave the open center clear to the sky. The first water batch is running without auxiliary heat.

Keep separate input and output tanks at columns 13 and 14 on row 7. Run water through first. Shut off the feed and drain the plant before returning brine for liquid lithium. Keep the output isolated from the supply.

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

Leave the aisle on row 8 clear. Wait for the inlet tank to fill before diagnosing a stalled start. Only reverse the pass after checking the drum, inlet tank and both controller gauges are empty. Keep the brine in the outlet tank until the other tank is ready to collect liquid lithium.

### Planned steam bay

The [boiler schematic](boiler.json) starts at **7 east, 1 up, 3 south** from the same deck origin. It leaves both entrance lanes and the aisle behind both machines open. The edge frame outlines a clear front window. The heater and stacked tanks face the rear service aisle.

Read each course from north to south, looking down. Build from left to right in the diagram, one course at a time.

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
