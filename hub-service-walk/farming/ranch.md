# Cattle court

[Machine layout](ranch.json) · [Six block layers](ranch-detail.json) · [Farm origin](west-terraces.md) · [Plastic supply](resin-shop.md) · [Automatic slime collector](slime-collector.md) · [Service deck and fertilizer plan](compost.md)

**Live setup** · Four pairs stay in the breeding pen. The separator sends calves to the one-block landing beside the Mob Slaughter Factory. Pink slime feeds the automatic collector. Liquid meat fills the east drum first. A fluid trash can above the conduit takes excess once the drum is full.

| Breeding pairs | Observation | Full-health calf equivalents | Rate per hour |
| ---: | ---: | ---: | ---: |
| 2 | 41 min 58 s | 17 | 24.3 |
| 4 | 48 min 46 s | 39 | 48.0 |
| 4, collector online | 58 min 56 s | 48 | 48.9 |
| 4, five bucket refills | 1 h 32 min 23 s | 72 | 46.8 |
| 4, including overflow installation | 3 h 4 min 2 s | 145 | 47.3 |
| 4, extended run | 8 h 24 min 38 s | 400 | 47.6 |

**Long run** · The same eight adults remained throughout. The drum climbed from 8,407 to 23,407 mB while five bucket refills took another 5,000 mB. That puts output at 20,000 mB of liquid meat. Four pairs with a five-minute cooldown can produce 48 calves an hour. The direct route reached 99% of that rate. If demand rises, provide more wheat and breeding space before adding an adult transfer pen.

Rates use measured fluid output after each restart batch cleared. Add back any liquid drawn from a drum during measurement. For example, each 1,000 mB refill of a Meat Feeder accounts for 20 full-health calves.

The court uses the north Farming Station as its origin. At crop height, follow the center of the court south along column 16. Keep both long aisles open for service. Route power above the machines and feed wheat from below or from the north.

```text
      east   14 15 16 17 18
south 27            F
      28      g  A  A  A  G
      29         Q  S  G
      30            C
      31      P  –  M  D  L
```

| Mark | Placement | Check before adding animals |
| --- | --- | --- |
| F | Animal Feeder, north | Fit one Range Addon +1. Check all three A spaces. |
| A | Four breeding pairs | Three spaces, each two blocks high. Leave the middle open. |
| Q | Two quartz stairs | Face both north with the top stair upside down. Access the separator here. |
| S | Animal Baby Separator, south | Fit one Range Addon +1. Calves land one block south in C. |
| g, G | Closed birch gate and Chisel glass | Face the gate north. Stack the glass two high. |
| C | Calf landing | One clear block with a glass ceiling. Keep both side walls solid. |
| M | Mob Slaughter Factory, south | The work area covers C and ends before S. |
| P | Reinforced Drum | Only pink slime reaches the west drum. |
| D | Ender Fluid Conduit | The overflow can sits directly above D. |
| L | Iron Drum | Only liquid meat reaches the east drum. |

The facing column uses the block state. In this version the work box extends opposite that direction. Leave the separator in baby mode. Keep the factory at its original range. Extending its reach could kill the breeders.

The three-wide pen uses the overlap between the two range previews. The feeder reaches south 28–30 and the separator reaches south 26–28. Both cover east 15–17 at heights 0 and 1. The only shared row is south 28. The factory reaches east 16, south 30 at heights 0–2.

For a retrofit, leave the old stall shut. Fit and preview both upgrades, then close the new west gate and install all six glass blocks. From above, clear the old east divider at east 17 and remove the old gate at east 15. Both are on south 28. Keep the two service paths either side of the separator clear.

## Why the calf landing stays small

A healthy calf and a healthy adult each have 10 HP. The slaughter factory makes 8 mB of pink slime and 5 mB of liquid meat per point of damage to a cow. The same cow yields 80 mB and 50 mB at either age when fully healthy. One of the four calves raised in the extended stall grew up with 9 HP. Waiting for adulthood adds a holding pen and another transfer without raising the yield.

Keep four pairs for normal production. When expanding, stop the separator briefly to let the chosen calves grow up in the breeding pen. First check space and keep the west gate closed. Once eight adults were present we restarted the separator. The two drums gained 880 mB and 550 mB as the waiting calves cleared. All eight adults stayed inside.

## Feed and power

All three machines are in place. The feeder and separator previews cover the adult cell. The factory preview covers only the calf column. Set the west outlet to pink slime only and the east outlet to liquid meat only. Check each outlet separately. Fit one Pressurized Fluid Conduit between the factory and the west drum. Extract from the factory on the east face with redstone ignored. Insert only on the west face. The twelve basic Fluid Conduits above the drum form a separate line to the tower. Follow the settings below for the east conduit.

Use the [Ender IO routes and ports](ranch-lines.json). The five paths share 92 unique item conduit positions. The 24-duct wheat line has been retired. Count each shared position once. Leave all connections bare.

| Channel | Source | Destination | Path length |
| --- | --- | --- | ---: |
| Yellow | Wheat drawer | Local buffer | 29 |
| Lime | Local buffer | Animal Feeder | 6 |
| White | Fertilizer drawer | Storage junction | 74 |
| White | Pink slime hopper | Storage junction | 76 |
| White | Egg drawer | Controller access point | 67 |

The buffer connection at east 17, height −3, south 25 does two jobs. Insert yellow into the drawer and extract lime from it with redstone ignored. At the feeder, insert lime through the bottom. Set the cap to eight for four pairs. The feeder reached eight after a refill. Each breeding uses two wheat. A cap of two left the other pair waiting during the long refill.

## West service window

The west gate at east 13, south 30 opens onto the service passage. The breeding gate is around the corner at east 14, south 28. Keep one gate shut at all times. For separator adjustments, leave the breeding gate shut throughout. Keep the passage free of steps and temporary blocks. Check that the entire animal has cleared the gate before closing it.

The passage is west of the Animal Baby Separator. Shut the gate behind you and face east from column 14, row 29. The two quartz stairs at column 15 form a solid back toward the cows and leave a recessed opening toward the south. Use the visible west face of the separator to change its mode.

For a retrofit, start with the full glass columns. Pause the feeder and let the last calf clear. Add a temporary block above the west column at height 2, then replace the upper glass with the inverted stair. Check its orientation before replacing the lower glass. Remove the temporary block and verify both backs face the pen before resuming feed. Leave the glass above the calf landing in place.

## Restoring the herd

**Count the adults first.** Eight is the operating herd. With eight present, leave the feeder and separator running and the separator in baby mode.

Leave the overhead cable intact and all four birch gates shut. A cow crossed the top of the machines during a chute transfer and dropped into the factory. Keep the glass above the calf landing in place.

If rebuilding from a smaller herd, pause only the Animal Baby Separator and keep feeding wheat. For example, starting with six adults, retain two calves until both mature. Count eight adults, restore Always Active, then check that younger calves pass through and all eight adults stay put. Follow the east drum to check output while the slime collector is running.

### Initial two-pair trial

Both retained calves grew into breeding adults. The separator returned to Always Active. Four younger calves passed through and the same four adults remained. The drum readings below measure the accumulated batch. Measure new births separately to estimate continuous production.

| Drum | Before | After | Gain per calf |
| --- | ---: | ---: | ---: |
| Pink slime | 52 mB | 372 mB | 80 mB |
| Liquid meat | 745 mB | 945 mB | 50 mB |

### Three-wide pen check

All four original adults used the expanded pen. With all four still present, the west drum rose from 572 to 652 mB and the east drum rose from 1,695 to 1,745 mB. That matches one healthy calf. Use the same check after any change to the separator or the glass.

Over the next 41 minutes and 58 seconds, the same four adults produced 17 calves. The pink drum climbed from 652 to 1,012 mB with one bucket removed along the way. The meat drum climbed from 1,745 to 2,595 mB. That works out to **1.94 buckets of pink slime per hour** on about 49 wheat per hour.

Count fluid and balls separately. The slime loot table allows zero drops even with Looting I. When testing a new arrangement, record both drums after the ducts settle, add back any buckets removed, and check that every breeding adult is still present.

### Four-pair check

After expanding the wheat buffer to eight, we left the feeder running and paused only the separator. Four more calves grew into breeders. The closed pen now has **eight adults**. With all three machines back on Always Active, the younger calves cleared in under a minute.

| Drum | Before restart | After restart | Gain |
| --- | ---: | ---: | ---: |
| Pink slime | 374 mB | 1,254 mB | 880 mB |
| Liquid meat | 3,457 mB | 4,007 mB | 550 mB |

Both readings represent 11 full-health calves. This batch includes calves held during the expansion. Use a fresh interval after the pen clears to measure ongoing production. Leave the selector running at eight adults.

Over the next 48 minutes and 46 seconds the west drum rose from 334 to 3,454 mB and the east drum from 4,057 to 6,007 mB. Both increases match **39 healthy calves**, or about 48 per hour. All eight breeders remained. At that rate, allow for roughly 3.8 buckets of pink slime and 2.4 buckets of liquid meat per hour while the area is loaded.

## South entrance

The three neon lights mark the collection point. Approach along south 35 and turn north under the center light. The two dark feet at south 34 interrupt the previous crossing.

| Height | South face from east 13 through 19 |
| --- | --- |
| +3 | `.aILIa.` |
| +2 | `ILI.ILI` |
| +1 | `m.....m` |
| 0 | `a.....a` |

Use Chisel Basalt for **a**, Chisel Marble for **m**, Frozen Stone for **I** and neon Glowstone for **L**. The dark base and white uprights frame a clear five-block entrance. The two side beams follow the top of the glass north to south 27, where marble replaces the corner panes. The lowest block light measured above the beams was 9 and above the arch was 11.

## Egg house

[Block list and settings](egg-house.json) · [Java structure](egg-house.nbt)

Collect eggs from ME or the south-facing spruce drawer at the [farm counter](README.md#farm-storage-counter). The west-facing birch drawer collects eggs from the hoppers. The house occupies the gap between the chorus bed and the ranch. It uses four hoppers and no power or ME channels.

| South | Collector | Windows +1 | Ridge +2 |
| ---: | :---: | :---: | :---: |
| 22 | `....` | `MGGM` | `.MM.` |
| 23 | `BWWD` | `G..G` | `.LL.` |
| 24 | `.NND` | `G..G` | `.MM.` |
| 25 | `....` | `MGGM` | `....` |

Read each row west to east from 12 to 15. Dots preserve the existing site. Keep the south edge above the glass clear for the wire. Use the same marble (M), basalt (D), Steel Glass (G) and Neon (L) as the arcade.

1. Recover one lattice pane at east 12, south 23 with Silk Touch. Fit a birch Basic Drawer (B) facing west.
2. Point W hoppers west and N hoppers north. Feed one egg through the southeast hopper. Check the drawer and lock it to eggs.
3. Fit the windows and ridge, leaving the west lamp out. Lower a chicken through the hatch with a Soul Vial, then close it with the lamp. The structure file contains block states only. Set the drawer and add the bird by hand.

The drawer rose from one test egg to six with one hen inside. Four eggs went into [green dye](../thermal/README.md#organic-dyes-for-a-soul-machine-chassis) before the automatic return was connected.

**Egg return** · Lock the spruce drawer at (38, −5, −4) to eggs first. Under the birch drawer, replace the one stone block at (12, −1, 23) with an item conduit. Drop to −2 and run straight south to the existing bend at south 27. These five new pieces share the white line. On the upper face beneath the drawer, choose extract only, white, redstone ignored. The controller access point receives on its top face. No new ME channel is needed.

The receiving drawer rose from one egg to four after the line started. Keep the nearby [chorus cutoff](cutoffs.md) separate. Its local storage bus only serves the farm controls.

## Ranch arcade

[Block list](ranch-arcade.json) · [Java structure](ranch-arcade.nbt)

Walk south on either side of the cattle court. The paired strips of glass meet over the liquid meat refill point. Stand at east 16, south 34 to reach the drum without opening a gate.

The plan looks north with east increasing to the right. Each row runs from east 10 to 22. Dots leave the existing build untouched.

```text
South   Roof +4         Supports +3
   27   DLD.......DLD   M.MM.....MM.M
   28   MGG.......GGM   .............
   29   MGG.......GGM   .............
   30   MGM.......MGM   M...........M
   31   DLD.......DLD   M.M.......M.M
   32   MGG.......GGM   .............
   33   MGG.......GGM   .............
   34   MGMM.....MMGM   M.MM.....MM.M
   35   DLDDMMLMMDDLD   M.M.......M.M
```

| Key | Chisel block | Total |
| --- | --- | ---: |
| M | Marble Big Tile | 44 |
| D | Basalt Big Tile | 18 |
| G | Steel Glass | 24 |
| L | Neon Glowstone | 7 |

Build the four posts on the existing stone rails at east 10 and 22, south 30 and 35. Stack basalt at +1, glass at +2 and marble at +3. The totals include the posts. Keep the five cells over the south lintel open at east 14–18, south 34, height +4. Leave the center open to reach the pink conduit and power connections.

After installation, all 48 walking positions had two clear blocks of headroom. Light measured 11–14 on the walk and on the 62 exposed roof positions. Both gates were shut, all eight adult cows remained in the pen and the three machines stayed active.

## Automatic collection

The west drum now feeds the [slime collector](slime-collector.md) across the aisle. The three T blocks over the drum in the layer file are the start of its 12-block line. Count those once. Keep all four gates closed for normal collection. Leave all three ranch machines running.

## Original manual cell and service aisle

The original cell is a spare. For manual conversion, first stop extraction at the west drum and wait for a full bucket in the drum. The tower lever stops dispensing while the line can still draw fluid.

The [layer file](ranch-detail.json) covers east 12–20 and south 26–34. Read rows north to south and characters west to east. Start at height −2. A dot is empty at that height. The w tiles show Ender IO item conduits. The branch at south 27 rises one block under the feeder at east 16. The line at south 30 serves the collector below the pen. Keep the two routes on separate channels and leave their connections accessible. Follow the cable up from each machine to the common line two blocks above crop height.

Face north from east 16, south 34. Both drums can be read with an empty hand here. Check the drum messages for quantities. The colored bands identify the liquids.

Keep the Frozen Stone lid one block above the slime source at east 14, south 32. The first slime jumped a closed gate while the cell was open above. The next slime stayed under the new lid. Two later slimes crossed the gate during combat. Fit a top-half stone slab at east 15, height 1, south 32 over the west gate. It leaves a half-block opening for the bucket and tool. Keep both gates closed during conversion.

The first trial with this slab produced **two pink slime balls**. We also paused the factory during the trial. We have yet to test the slab alone.

1. Enter through the south gate and close it behind you. The west gate leads into the single slime cell directly south of the pink drum.
2. From the airlock, set only the Mob Slaughter Factory to Redstone On with no signal. Keep the west gate shut when placing fluid. Check the west drum for a full bucket first. Keep other players out of the airlock.
3. After the source and slime disappear, collect the drops. Restore the factory to Always Active and check the calf landing clears. Exit to the south and close the gate behind you. Leave the breeding and west service gates closed throughout.

## Production check

The original test used two servos set to ignore redstone. After the first two calves, the west drum held 160 mB of pink slime and the east drum held 100 mB of liquid meat. The breeding pair remained in A, the feeder refilled and neither drum contained the wrong fluid.

| Calves | Pink slime, west | Liquid meat, east |
| ---: | ---: | ---: |
| 1 at full health | 80 mB | 50 mB |
| 2 observed | 160 mB | 100 mB |
| 13 projected | 1,040 mB | 650 mB |

Thirteen full-health calves yield a bucket with 40 mB left. The first measured bucket came from twelve healthy calves and a 9 HP adult, leaving 32 mB. After the slime escaped, the drums gained 20 mB of pink slime and 100 mB of meat. Check both drum readings when diagnosing lost drops.

### Output after connecting the collector

The same eight breeders remained through the next 58 minutes and 56 seconds. The east drum rose from 6,007 to 8,407 mB, equivalent to 48 full-health calves. The drum holds 256,000 mB. Once it fills, use a measured withdrawal to make room for another timed sample. When the automatic collector is running, the west drum can read empty even during normal production. Use the east drum to measure the herd's output.

### Checking the feed reserve

Read the wheat drawer at east 33, one block down, south 14. The ME terminal showed only 535 wheat while that drawer held 3,744. At 48 calves per hour the herd uses 96 wheat per hour. Divide the physical stock by 96 to estimate how long it will last if the Farming Station stops. The measured reserve covered 39 hours.

All eight original adults were still present after 1 h 32 min 23 s. The drum dropped from 8,407 to 7,007 mB during five bucket refills. Adding those 5,000 mB back gives 3,600 mB produced, or 72 healthy calves at 50 mB each. For a quick check, watch for roughly 200 mB every five minutes. Use a longer sample if one breeding cycle straddles the readings.

### Liquid meat overflow

The factory exposes liquid meat on its east face. Keep the calf landing sealed and the factory range unchanged. The north Farming Station remains the origin.

| Conduit face | Neighbor | Setting |
| --- | --- | --- |
| West | Factory | Extract only, always active, round robin off |
| East | Iron Drum | Insert only, priority +1 |
| Up | Fluid trash can | Insert only, priority −1 |

Use one Ender Fluid Conduit at east 17, height 0, south 31. Use the same channel on all three faces. **Never extract from the drum.** Keep the light under the conduit. In the layer file, D marks the conduit and V marks the can at height 1.

To test the route, use an empty portable tank above the conduit. Leave the can in your inventory. Face north from east 16, south 34 for the upper connector. The west and east controls are easiest to reach from east 17, south 32 inside the service gate. Close the gate after crossing.

With the drum preferred, 1,750 mB reached the drum and the tank stayed empty. We then raised the test tank to +2 until one calf supplied 50 mB. Switching the tank to extract only sent all 50 mB back to the drum. We restored insert only and −1, checked a fresh batch, then replaced the empty test tank with the can. The drum received the next 150 mB while the test tank stayed empty. After the can went in, the next 50 mB reached the drum as well, bringing it to **10,657 mB**. Reopen the connection settings after swapping tanks. A new connection can reset the priority.

The test verified the priority order without filling the entire drum. If the drum level stalls below capacity, remove the can and repeat the test with a portable tank.

### Using liquid meat

Face north at east 16, south 34. Right-click the east drum with an Industrial Foregoing Meat Feeder. Each interaction draws 1,000 mB when there is enough fluid and space. Keep the feeder in your inventory. Check its contents after a few seconds because it can feed you immediately.

The pack recipe uses two Dark Steel Ingots, two Glass Bottles, one Plastic and two Steel Rods from the metal press. D is Dark Steel, P is Plastic, B is a bottle and R is a rod.

```text
.DP
BRD
RB.
```

In a five-bucket test, saturation rose from 2 to 10 and 3,400 mB remained in the feeder. The remaining drum stock was 3,857 mB. Add the full 5,000 mB back when calculating herd output across the test.
