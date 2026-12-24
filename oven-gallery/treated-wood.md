# Treated wood and automatic coke storage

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
- **K → O**. Stack two bare Ender IO Item Conduits above the output drawer. Extract from the north and south ovens on green, ignoring redstone. On the lower conduit insert down on green at priority zero, with extraction off.
- **O → C**. Fit a north-facing birch 1×2 drawer above the transposer. Assign boards to the top and coal coke to the bottom. Lock both slots. Each holds 1,024 items. Put the storage bus on the west side of the existing glass cable, against the drawer's east face. It uses one channel.
- **Behind M**. The locked spruce input drawer is one block south of the machine at the same height, facing south. It feeds directly into the machine. Leave both drawers without void upgrades.

## Commissioning

The output drawer started with one board. Four birch planks raised the count to five. The machine pulled from the input drawer and emptied both internal item slots. The ME bus reported one active channel.

The next 96 planks brought the drawer to **101 boards** including the original seed. The input drawer and internal item slots were empty. After the run the transposer held 10,000 mB of creosote and 20,000 RF. The north and south drawer locks were still set.

### Full tank check

The tank started the last three cycles at 78,754 mB. The south oven finished one coal and the north oven finished two. The tank reached 80,000 mB and both oven buffers emptied. Of the 1,500 mB produced, 1,246 mB went into storage and 254 mB went to overflow by mass balance. The client display can skip a 500 mB step near full. To save oil, use the sawmill and transposer before starting a large coke batch.

## Maintenance access

Keep all four power conduits bare. Leave covers and facades off the fluid connections too. Inspect the vertical feed from either aisle and the elbow from below. The ME cable next to the upper turn carries the output drawer’s storage bus. Keep access to its west connection. Check that the bus is online and that the transposer has power after servicing either line.

The power and fluid lines enter opposite sides of the transposer. Keep both elbows accessible from below.

## Shared output check

One coal in each oven delivered two coke to the drawer without manual transfer. Two planks followed the existing route to the upper slot. ME showed 61 coke and 187 boards across the network. A separate read of this drawer found 3 coke and 187 boards. Both slots keep excess stock upstream when full.
