# Treated wood under the ovens

From the lower gallery, cross the low stone sill by the torch. Look up beside the blue columns. Feed **birch planks** into the spruce drawer facing south. Take **treated wood** from ME or walk around to the drawer above the transposer on the north side.

The sawmill yields six planks per birch log plus sawdust. The transposer treats ten boards per bucket of creosote. Feed this line in batches so the other workshops can still draw from the tank. A stack costs 6,400 mB. The four pipes and the transposer hold another 14,000 mB when full.

[Exact blocks and settings](treated-wood.json) · [Oven gallery](./)

## Section looking south

Stand to the north. **East is on the left** in this view. The origin is the creosote tank between the two ovens. Dots leave the existing structure untouched.

```text
               east offset
              4  3  2  1  0
tank level    E  ·  ·  ·  T
one below     F  ·  ·  ·  P
two below     F  C  O  ·  P
three below   F  F  M  P  P
```

- **T → P → M**. Enable downward output on the existing tank. Replace the oak panel below it with a Basic Mechanical Pipe. Run two more straight down. Turn east through the top of the column with the fourth pipe. Keep the oven drains and overflow above the tank intact.
- **E → F → M**. Drop three Leadstone Fluxducts from the existing Universal Cable. Turn west once to power the transposer.
- **M**. Face north, set fill mode and enable automatic input and output. West takes fluid, south takes planks and the top exports boards. Leave the bottom and east item ports off.
- **O → C**. Fit a locked spruce 1×1 drawer above the machine facing north. Put the storage bus on the west side of the existing glass cable, against the drawer's east face. It uses one channel.
- **Behind M**. The second locked spruce drawer is one block south of the machine at the same height, facing south. It feeds directly into the machine. Leave both drawers without void upgrades.

## Commissioning

The output drawer started with one board. Four birch planks raised the count to five. The machine pulled from the input drawer and emptied both internal item slots. The ME bus reported one active channel.
