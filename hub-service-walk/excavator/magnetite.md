# Magnetite bay

**Dedicated drive in service.** The original machine remains at [Cinnabar](cinnabar.md), 37 blocks east. Keep the other bay stopped during each batch. Use the [layer diagram](drive-pair.svg) and [block plan](drive-pair.json) to rebuild.

The nine crafted Thermal Foundation steel blocks worked in the bucket wheel. After assembly, we counted 39 excavator parts and 29 wheel parts. All 12 temporary supports came out. The spruce drawer retained its upgrade, locks and assigned ores after packing and replacement. The upward bus reconnected. Light measured 10 to 14 across 67 clear spaces.

The first full timed batch reset after **43.60 seconds**. The empty drawer ended with 14 iron ore and 0 gold ore. These are drawer counts after any withdrawals. All 85 surveyed floor cells were unchanged and the manual stop was restored.

Use the Magnetite chunk one west and two south of Oilgravel. From its northwest floor block count 14 east, 4 up and 5 south to the wheel center. From the old iron wheel the same point is 9 west and 14 south. The core sample gives 85% iron ore and 15% gold ore. Leave both existing drawers where they are.

![Magnetite operator plan and labeled connections](magnetite.svg)

## Commissioning history

The motor passed its original test here. Keep the manual stop engaged between batches. Wait for a settled charge signal of 12 or above and check that the drawer has space. Verify all 39 drive parts and 29 wheel parts before returning to service. The dry run reset after 43.35 seconds. The lower torch went dark with a signal of 15. The final span uses the motor connector and insulated wire recovered from the iron bay.

The north-facing spruce drawer retains both ore types. Iron is above gold in the left column. All four slots are locked, with a capacity of 1,024 per slot and no void upgrade. The upward bus reads Extract Only. The full cable path is in place. Inspect the bare riser from the aisle. Leave the top east face clear beside the cutoff torch.

During commissioning the main terminal saw both samples. Iron ore rose from 15 to 16 and gold ore from 3 to 4. Bitumen, hemp and birch remained available.

## Live tests

The first powered cycle stopped after **43.56 seconds** including the button action. All 68 parts were idle, the 85 original deck blocks matched the preflight scan and there were no loose items. The bank signal read 12 before and after. The drawer went from one iron and one gold to seven iron and three gold. The smelter can withdraw iron during a run, so those changes measure only what remained in the drawer.

During diesel restart, the receiver signal dropped from 15 to 0 and returned to 15. The cutoff torch lit and then went dark. The manual stop held the motor input at 15 throughout. Leave the lever engaged during recharge.

## Works split

Use the [cable plan](works-split.json) for exact offsets from the carrier above the gallery. The two ME outlets use **separate controller inputs**. Match each outlet to its own input with a memory card. The controller inputs face up. Their positions use the same origin as the carrier in the diagram.

| Outlet | Input offset (east, up, south) | Loads |
| --- | --- | --- |
| West | −4, +3, −13 | Mines and farms, all eight channels in use |
| South | −5, +3, −13 | Local drawer, mill and processing equipment |

Keep the cable gap open. After a restart or a network change, check the storage buses under Magnetite and Cinnabar. A powered bus can still lack a channel. Compare the drawer counts with the main terminal and confirm that each extra iron ore leaves for the foundry. Leave the wheel locked while testing the feed.

The split brought both missing buses online. Copper and nickel reappeared with the Magnetite stock. Cinnabar and destabilized redstone ore returned at the same time. The farm bank remained accessible.

Keep the one-block gap between outputs clear. Keep all eleven glass cables exposed underneath and reach the seven gallery cables from the north. To replicate the split, pair the west tunnel and install the first ten cables. Then recover the old cable at the gap and use it as the eleventh section at the south end of the new run. Verify the bus is live. The mill branch connects through the existing panel.

## Operator landing

Walk south from the north rim at east 5. Climb the three-wide black granite stair to the illuminated center tile. Stand five east, two down and four north of the wheel center. Look west to reach the lever on the right and the button on the left.

The landing extends the deck by three blocks on the east. The lower supports are at east 6, height −4, south −5 through −3. Above the supports and deck, place a 3 × 3 platform at height −3 spanning east 4 through 6. The north row has three stairs ascending south. The other two rows contain five black granite blocks and a chiseled glowstone lamp at the center of the platform.

## Deck

The deck is four below the wheel center. North is up. Each row starts three west of center. The five extra positions along the east edge give the operator room to reach the stop lever.

```text
South   Deck
   −5   ...D.....
   −4   L.......L
   −3   .........
   −2   .........
   −1   .........
    0   L......L
    1   ........
    2   ........
    3   ........
    4   L.L..L.L
```

Each dot is stone. L marks a flush lamp. D is the stone to replace with the drawer cable. The initial 85 tiles comprise 30 blueschist, 29 black granite, 18 soapstone and 8 lamps. The deck builder measured block light 10 to 13. Recheck the walks after assembly.

## Installation order

1. Tee off the iron branch at (14, −5, −14). Run south eight blocks to south −6. Follow the underside of the existing stone rim west fourteen blocks to east 0. Turn south one block, then rise four blocks to meet the drawer. Check the rim for obstructions before closing the route. Set an upward Storage Bus to Extract Only. Fit a north-facing drawer at (0, 0, −5) and reserve separate slots for iron and gold.
2. Build the 840-tick [north console](README.md#one-batch-per-press) and [charge cutoff](charge-relay.md). Use the east face of the stop block for the manual lever. Keep it powered. Stand over the lamp five east and four north of center.
3. Check all three wire paths in the world. The short signal span from the iron bay crosses its control blocks. Instead, plan a 31.08-block run from the existing signal connector at (−1, 0, −38) to (1, −1, −7). The proposed MV relay sits on a four-block post at (2, 1, −15). The power spans are 11.18 and 12.81 blocks. Leave the final span disconnected.
4. Inventory the 68 parts and lock the adjacent drive. Reuse the [coal orientation](north.json) with the output facing north. Remove all twelve temporary supports before forming the machine. The output drawer covers the hammer face. If the drawer is installed, use Packing Tape and check the seal before lifting it. Hammer the exposed north face of the block four north of center. Check for 39 excavator and 29 wheel parts, then replace the drawer. Confirm the upgrade, locks, samples and active storage bus.
5. Test both stops, the timer and the drawer connection before connecting motor power. Confirm the bank has recharged, run one attended batch and check both ore slots, the ME counts and the floor before extending production.

## Mill channel repair

The [mill branch](mill-route.json) uses the same origin as the Works split. A ninth device on the west outlet left the Cinnabar bus powered with no channel. Moving the mill drawer to the south outlet restores capacity there and leaves room for the Crusher.

1. Start under the west end of the south outlet’s cable. Keep the original gap open. Lay the 39 Fluix glass cables in order. Check continuity at each turn.
2. Find the old riser directly below the mill corner. Recover the single glass cable at `separate`, one block below that corner. Leave this gap open too.
3. Use the recovered cable at `close` to connect to the mill. Check the upward storage bus for an active channel. Check the terminal for Destabilized Redstone Ore, iron ore, bitumen and coal ore.
4. Keep the underside and both south faces open for service. The raised turn clears the central walkway.

The [farm hall terminal](../farming/#hall-crafting-terminal) uses the sixth channel on the south branch. Leave the two remaining channels available for future local equipment.
