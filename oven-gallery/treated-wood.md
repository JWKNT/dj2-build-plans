# Treated wood and automatic coke ovens

From the lower gallery, cross the low stone sill. Look up beside the blue columns. Feed **birch planks** into the spruce drawer facing south. Take **treated wood and coke** from ME or walk around to the drawer above the transposer on the north side.

The sawmill yields six planks per birch log plus sawdust. The transposer treats ten boards per bucket of creosote. Feed this line in batches so the other workshops can still draw from the tank. A stack costs 6,400 mB. The four pipes and the transposer hold another 14,000 mB when full.

[Exact blocks and settings](treated-wood.json) · [Oven gallery](./)

![Oven front viewed from the west and service connections viewed from the north](service.svg)

## Section looking south

Stand to the north. **East is on the left** in this view. The origin is the creosote tank between the two ovens. Dots leave the existing structure untouched.

```text
               east offset
              4  3  2  1  0
two above     ·  ·  ·  ·  X
one above     ·  ·  ·  I  J
tank level    E  ·  K  ·  T
one below     F  ·  K  ·  P
two below     F  C  O  ·  P
three below   F  F  M  P  P
```

- **I → J**. Two Ender Fluid Conduits sit between the ovens. Extract from both ovens at I. At J, give the tank below priority 1 and the overflow above (X) priority 0. Keep round robin off. See the [feed settings](../stone-line/aisle.json).
- **T → P → M**. Enable downward output on the existing tank. Place a Basic Mechanical Pipe directly below it. Run two more straight down. Turn east through the top of the column with the fourth pipe. Keep the oven drains and overflow above the tank intact.
- **E → F → M**. Run three Ender IO Energy Conduits down from the existing Universal Cable. Turn west once to power the transposer.
- **M**. Face north, set fill mode and enable automatic input and output. West takes fluid, south takes planks and the top exports boards. Leave the bottom and east item ports off.
- **K ↔ O**. Stack two bare Ender IO Item Conduits above the drawer. Set all three external item connections to insert and extract, always active. At the upper conduit, both ovens receive coal on orange and send coke on green. The lower conduit connects down to O. It sends coal on orange and receives coke on green at priority zero.
- **O → C**. Fit a north-facing birch 2×2 drawer above the transposer. Put the storage bus on the west side of the existing glass cable against the drawer’s east face. It uses one channel.
- **Behind M**. The locked spruce input drawer is one block south of the machine at the same height, facing south. It feeds directly into the machine. Leave both drawers without void upgrades.

## Fuel and output limits

Lock the populated and empty slots. Each holds 512 items. In drawer index order, assign coal coke, regular coal and treated wood. Leave the fourth slot empty and locked.

Fit Limited Item Filters on both sides of the lower connection. Set the following limits separately.

| Direction at drawer | Whitelisted item | Quantity | Match metadata | Match NBT |
| --- | --- | --- | --- | --- |
| Extract on orange | Coal, metadata 0 | Keep 64 | Yes | Yes |
| Insert on green | Coal Coke | Store up to 64 | Yes | Yes |

The coal reserve applies only to oven extraction. Players and ME recipes can still take coal below that level. The [dust feeder](../hub-service-walk/thermal/meter.md) checks total ME stock on its own. Check the physical drawer when diagnosing a stalled feed. The transposer sends boards directly to the drawer.

## Original transposer test

The output drawer started with one board. Four birch planks raised the count to five. The machine pulled from the input drawer and emptied both internal item slots. The ME bus reported one active channel.

The next 96 planks brought the drawer to **101 boards** including the original seed. The input drawer and internal item slots were empty. After the run the transposer held 10,000 mB of creosote and 20,000 RF. The north and south drawer locks were still set.

### Full tank check

The tank started the last three cycles at 78,754 mB. The south oven finished one coal and the north oven finished two. The tank reached 80,000 mB and both oven buffers emptied. Of the 1,500 mB produced, 1,246 mB went into storage and 254 mB went to overflow by mass balance. The client display can skip a 500 mB step near full. To save oil, use the sawmill and transposer before starting a large coke batch.

## Maintenance access

Keep all four power conduits bare. Leave covers and facades off the fluid connections too. Inspect the vertical feed from either aisle and the elbow from below. The ME cable next to the upper turn carries the output drawer’s storage bus. Keep access to its west connection. Check that the bus is online and that the transposer has power after servicing either line.

The power and fluid lines enter opposite sides of the transposer. Keep both elbows accessible from below.

## Coal reserve test

The drawer held 134 coal with 50 in each oven. After enabling extraction, both ovens held 64 and the drawer held 106. With the drawer temporarily reduced to 58 coal, both ovens continued burning for nearly two minutes. Coke rose from 59 to 61 while the drawer stayed at 58 coal. The 46 coal removed for testing went back into the same drawer.

## Earlier test with the basic extraction filter

Both ovens were active with the tank at 80,000 mB. The south oven finished and restarted as the drawer changed from 25 to 24 coal and from one to two coke. The 195 boards stayed in place. The fourth slot stayed empty. A second test captured both ovens completing and restarting. The drawer went from 24 coal and 16 coke to 22 coal and 18 coke. The board count and the empty slot were unchanged. Both oven fluid buffers drained even with the main tank full.
