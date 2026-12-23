# Cattle court service deck

[Column and cable coordinates](compost.json) · [Upper court](ranch.md)

**Built** · The three-wide catwalk starts at the west wall of the lower farm deck. Walk west along row 12, turn south at column 16 and follow the lamps onto the nine-by-nine deck. The deck floor lies seven blocks below crop height. Coordinates use the north Farming Station as the origin.

**Running** · Approach from the north. Leave three blocks of clear height in front of the drawer. The narrow center column preserves a walk around all four sides.

| Height | East 16, south 29 | Service |
| ---: | --- | --- |
| 0 | Existing Animal Baby Separator | Keep in baby mode |
| −1 | Animal Sewer with Range Addon +1 | Replace the granite directly beneath the separator |
| −2 | Ender Fluid Conduit and Energy Conduit in the same block | Extract above, insert below, receive power from the north |
| −3 | Sewage Composter | Check the tank before connecting storage |
| −4 | Hopper | Point down into the drawer |
| −5 | Single spruce drawer | Face north and lock to fertilizer |
| −6 | Tyrian plinth | Span columns 15 through 17 |
| −7 | Service deck | Keep the lamps exposed |

All three adult floor blocks and the lamps beside the sewer stay in place. The collector reaches one block north and one block to either side. The live preview covers columns 15 through 17 and rows 28 through 30 at crop height. The sewer reached 8,000 mB with the same eight adults. Open its screen to refresh the tank reading.

Follow the 20 cable positions in the coordinate file from the existing workshop tap. Keep the run at height −3 as it passes under the wheat duct. The last cable rises to −2 one block north of the bundle. Keep the two pickups separate. They join the same return at the ceiling, with an extraction servo controlling each source.

## Fertilizer return

Use the **north Farming Station** as the origin for both ends. The spruce drawer at east 16, height −5, south 29 buffers the composter. The farm storage bus reads a second drawer at east 40, height −5, north 5. This oak drawer faces east, in line with the other three drawers. Keep both drawers locked to fertilizer even when empty. Neither drawer voids overflow.

1. Put one clear Itemduct behind the spruce drawer at east 16, height −5, south 30. Fit a basic Servo to its north face. Leave it on high signal during setup.
2. Set the whitelist using one Industrial Foregoing Fertilizer. Verify that the servo rejects pink slime balls, wheat, wheat seeds and coal. Leave the block above this duct empty to isolate the hopper.
3. Follow the coordinate file west one block, rise three blocks behind the west window and run three more blocks west against the ceiling. The last duct touches the [pink slime return](slime-collector.md) at east 11, height −2, south 30. Leave that pipe connected north and south.
4. Seed the receiving drawer with one fertilizer. Check its lock and the connection directly above it, then confirm ME can see the seed item. Switch the source servo to ignore redstone. It moves up to eight per pull.
5. Reopen the panel to verify the whitelist. Check the tee and both receivers. Give the first shipment time to cross the farm before diagnosing a blockage.

### Return test

The source dropped from 72 to zero while the composter kept running. Each of the eight new ducts had exactly two active faces. The existing tee remained connected in all three directions. After roughly three minutes and fifteen seconds, the oak drawer rose from one to nine. It reached **79 fertilizer** over the next 28 seconds. The spruce drawer next to it held 21 pink slime balls throughout the transfer.

If fertilizer backs up, check the two drawer locks, the receiving drawer space and the redstone setting on the servo. Keep both drawers available to storage during the check. The north face at the source is an output and the bottom face of the pipe above the oak drawer is an input.

## Finish and access

Build matching sides at columns 15 and 17 on row 29. From the Tyrian base up, use one Factory Block, one Frozen Stone and two glass blocks under each existing lamp. Both machine faces stay visible. Open the composter from the north. For conduit maintenance, remove the side glass with a suitable tool and work from a temporary step. Restore the glass and clear the step afterward.

**Commissioning** · The drawer received six fertilizer before locking and rose to fifteen with both locks set. We withdrew two for the foundry and another arrived during the withdrawal. The hopper faces down. Both machines filled their 8,000 mB tanks, and all eight adults remained in the pen.

## Acceptance checks

1. Count eight adult cows, verify the feeder still has wheat, and check that the factory covers only the calf landing.
2. Verify the sewer accumulates fluid, the composter takes it, and the drawer receives two separate deliveries. Check the north cable and both machine buffers under load.
3. Lock the drawer to fertilizer. Let it back up naturally when full. Leave the redstone and liquid meat overflow settings upstairs unchanged.
4. Verify the approach and the full perimeter from floor level. Remove temporary supports and check lighting under the machines.
