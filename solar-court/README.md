# Solar Court

**Deck open · Producing brine** · [Deck](deck.json) · [Java structure](deck.nbt) · [Evaporator and openings](equipment.json)

![Solar Court floor and middle course of the evaporation plant](plan.svg)

Stand at the [Empowerer](../empowerer/). Count six tiles east and one south at floor level. The new northwest post sits on that corner. All plan coordinates count east, up and south from its base. The court projects over open air.

The blue stripe leads from the west doorway to the north face of the evaporation plant. The silver corners mark the service bench. Reserve its five graphite tiles for equipment with sky access. Keep the underside accessible and route compatible Ender IO conduits together. Leave row eight open behind the valves.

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
