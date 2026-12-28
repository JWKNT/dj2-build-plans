# Assembler tower reserve

**Future expansion** · Keep a 29 × 9 floor area with five blocks of headroom and a service layer below it. One tower needs a 9 × 9 bay. Final siting needs a survey. Keep the current drive branch for the first work cell and storage.

[Relative block list](tower-module.json) · [Java machine overlay](tower-module.nbt)

## Layout

The origin is the floor below the middle feed. The other two feeds are ten blocks east and west of it. This leaves three clear blocks between machine faces. Each tower has its own 32-channel supply. Bring it up through the floor, then feed four short smart cables on level one. Install the cables and all upgrades by hand.

The diagrams face north. Each column is one block wide. Repeat the first layer on level three without the cables, then repeat the second on level four.

```text
  Level 1     Level 2     Level 3     Level 4
  ...AI..     ...IA..     ...AI..     ...IA..
  ...IA..     ...AI..     ...IA..     ...AI..
  IA.s...     AI.....     IA.....     AI.....
  AIsDsIA     IA...AI     AI...IA     IA...AI
  ...s.AI     .....IA     .....AI     .....IA
  ..AI...     ..IA...     ..AI...     ..IA...
  ..IA...     ..AI...     ..IA...     ..AI...
```

**I** ME Interface · **A** Molecular Assembler · **D** dense feed · **s** smart cable · **.** air

Each wing alternates eight interfaces with eight assemblers. The four wings stay separated to prevent cross-connections. Use a dedicated channel route to the controller for each tower. Verify that each smart cable stays at eight channels or below and that all interfaces appear in the Interface Terminal. Test one recipe per wing before filling the remaining slots.

One tower needs 32 interfaces and 32 assemblers. Three towers need 96 of each. The shared [32-interface cube example](https://imgur.com/gallery/applied-energistics-2-interface-assembler-setup-cEmUt) shows another way to distribute the channel load. The [AE2 channel guide](https://guide.appliedenergistics.org/26.2/ae2-mechanics/channels/) describes branching. The design shown here uses four independent groups of eight for the installed 1.12 pack. It still needs an in-game test.

## Build sequence

1. Commission the first ME Interface recipe on the small assembler beside the drives. Supply the two cores, Methodology processors, electrical steel and Industrial Machine Chassis.
2. Prioritize ore processing, then add machine interfaces with separate input and output routes. Test one batch and verify that the network receives the requested quantity before enabling larger orders.
3. Stock the common alloys with bounded reserves so passive production leaves enough raw materials and power for requests.
4. Expand one wing at a time as patterns accumulate. Keep an independent feed for machine interfaces and crafting CPUs.
