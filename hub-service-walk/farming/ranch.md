# Cattle court

[Machine layout](ranch.json) · [Farm origin](west-terraces.md) · [Plastic supply](resin-shop.md)

The court uses the north Farming Station as its origin. At crop height, follow the center of the court south along column 16. Keep both long aisles open for service. Route power above the machines and feed wheat from below or from the north.

```text
      east   14 15 16 17 18
south 27            F
      28            A
      29            S
      30            C
      31      P  –  M  –  L
```

| Mark | Placement | Check before adding animals |
| --- | --- | --- |
| F | Animal Feeder, north | The work area covers only A. |
| A | Breeding pair | Two clear blocks, closed gate and no access to C. |
| S | Animal Baby Separator, south | The work area covers A. Calves land one block south in C. |
| C | Calf landing | Two clear blocks with no opening to either aisle. |
| M | Mob Slaughter Factory, south | The work area covers C and ends before S. |
| P | Reinforced Drum | Only pink slime reaches the west drum. |
| L | Iron Drum | Only liquid meat reaches the east drum. |

The facing column uses the block state. In this version the work box extends opposite that direction. Keep range and adult filter slots empty. A range upgrade on the factory can extend its area into the breeding pair.

## Feed and power

All three machines are in place. The feeder and separator previews cover the adult cell. The factory preview covers only the calf column. Set the west outlet to pink slime only and the east outlet to liquid meat only. Verify each duct against the drum on its side before enabling the servos.

The feed line uses 24 concealed Itemducts. At the feeder, set the Reinforced Retriever to allow only wheat and cap the inventory at two. The first test delivered exactly two wheat. The limit keeps the remaining wheat available for bread.

## Loading the breeding pair

Close the gate before releasing the second cow. Two adults in a single block can push each other through an open gate faster than the gate closes. The successful transfer used a temporary chute.

1. Secure one adult in A. Keep both aisles clear.
2. Lift one cable section above A. Use a temporary wall to guide the second cow into A from two blocks above the first. Leave headroom at the release point.
3. Remove the guide and put the cable back. Check for two adults, a closed gate and a charged cable. All three checks passed.

## Production check

Both servos are set to ignore redstone. After the first two calves, the west drum held 160 mB of pink slime and the east drum held 100 mB of liquid meat. The breeding pair remained in A, the feeder refilled and neither drum contained the wrong fluid.

| Calves | Pink slime, west | Liquid meat, east |
| ---: | ---: | ---: |
| 1 at full health | 80 mB | 50 mB |
| 2 observed | 160 mB | 100 mB |
| 13 projected | 1,040 mB | 650 mB |

The first bucket takes thirteen full-health calves. Removing that bucket leaves a 40 mB head start on the next one. Leave the two liquids separate when collecting.
