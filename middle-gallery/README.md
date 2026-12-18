# Middle Gallery

**Built** · House lead · Revision 10

Anchor at the ladder rung level with the middle gallery floor at foot height. North is up. Count east from the left and south from the top.

[Exact blocks](plan.json) · [Java structure](structure.nbt)

Thirteen projects share this ladder anchor. This page combines their finished structural blocks. Count the source projects once when ordering materials.

The [placement reservations](reservations.json) include the level winter garden entrance, the new stair headroom, both stair entrances, the equipment space under the bolt, the chair positions, the arc crossing, the center aisle, west windows and relay clearances. Apply the [seat and back instructions](../west-outlook/seating.json) after the shell.

Unmarked space may contain machinery, power lines or existing walls. Check it in the game. See each source plan for removals and replacements.

Use `python3 lookup.py middle-gallery 0 0 0` for relative positions. Replace the three zeros with the ladder coordinates locally. Use `--phase turbine-canopy` to select a single project.

Use `python3 lookup.py middle-gallery 0 0 0 --reserved` for the areas that should stay clear or already contain furniture.

## Stair directions

[Five sign locations and text](directions.json) · [Java sign structure](directions.nbt)

The HARVEST and HUB signs flank the switchback window at eye level, at (1, 9, −5) and (4, 9, −5). Face north at both entrances. The signs face south. Their supports sit one block north of each marked cell. The signs use the same ladder anchor as the main plan and are a separate layer.

| Stair | West sign | East sign |
|---|---|---|
| Middle hall | MIDDLE HALL<br>- - - + - - -<br>Down 7 steps<br>Machines west | UPPER HALL<br>- - - + - - -<br>Galley north<br>ME hub north |
| Harvest switchback | HARVEST<br>- - - + - - -<br>Wheat field SW<br>Machines NW | HUB<br>- - - + - - -<br>Galley NE<br>Spare chest NE |

The lower landing connects the middle hall, east stairs and west passage to the switchback. Keep the floor at its present height so the passage stays level. The south-facing oak sign at (12, 2, -16) reads **JUNCTION** / - - - + - - - / Middle hall N / Switchback W.

## Window rails

[Rail locations](sills.json) · [Java structure](sills.nbt)

Use the ladder anchor for this separate layer. All 26 panes sit one block above foot level. Keep the existing stonework, torches and the open strip above the glass.

| Side | East offset | South offsets | Detail |
|---|---:|---|---|
| Turbine windows | −20 | −15 to −14, −12 to −11, −9 to −8 | Fit three pairs of steel-framed panes between the piers. Leave the generator casing in place. |
| Field walk | +2 | +4 to +24 | Start with one marble end post at +4. Run twenty panes from +5 through +24 along the outer edge of the sill. |

## Source plans

1. **harvest-lobby** (48) See the [harvest lobby](../harvest-lobby/) for the work sequence and existing supports.
2. **mill-soffit** (65) See the [mill soffit](../mill-soffit/) for the work sequence and existing supports.
3. **turbine-vault** (46) See the [turbine vault](../turbine-vault/) for the work sequence and existing supports.
4. **machine-gates** (71) See the [machine gates](../machine-gates/) for the work sequence and existing supports.
5. **west-outlook** (84) See the [west outlook](../west-outlook/) for the work sequence and existing supports.
6. **turbine-west** (28) See the [west windows](../turbine-west/) for the work sequence and existing supports.
7. **turbine-canopy** (42) See the [turbine canopy](../turbine-canopy/) for the work sequence and existing supports.
8. **relay-bay** (57) See the [relay bay](../relay-bay/) for the work sequence and existing supports.
9. **cane-gallery** (116) See the [cane gallery](../cane-gallery/) for the work sequence and existing supports.
10. **east-machine-canopy** (49) See the [east machine canopy](../east-machine-canopy/) for the work sequence and existing supports.
11. **arc-crossing** (46) See the [arc crossing](../arc-crossing/) for the work sequence and existing supports.
12. **power-room** (24) See the [power room](../power-room/) for the work sequence and existing supports.
13. **lookout-stair** (127) See the [lookout stair](../lookout-stair/) for the work sequence and existing supports.

## Target palette

| Key | Block | Meta | State | Total |
|---|---|---:|---|---:|
| A | `chisel:cobblestone` | 7 | variation=7 | 84 |
| B | `chisel:glowstone1` | 15 | variation=15 | 23 |
| C | `chisel:tyrian` | 11 | variation=11 | 217 |
| D | `chisel:tyrian` | 13 | variation=13 | 79 |
| E | `chisel:tyrian` | 15 | variation=15 | 86 |
| F | `chisel:glass` | 9 | variation=9 | 86 |
| G | `chisel:factory` | 15 | variation=15 | 74 |
| H | `chisel:factory1` | 3 | variation=3 | 16 |
| I | `chisel:factory1` | 0 | variation=0 | 9 |
| J | `minecraft:glowstone` | 0 |  | 3 |
| K | `chisel:factory` | 14 | variation=14 | 59 |
| L | `minecraft:torch` | 5 | facing=up | 5 |
| M | `divinerpg:aqua_lamp` | 0 |  | 19 |
| N | `chisel:marble2` | 7 | variation=7 | 11 |
| O | `chisel:limestone2` | 7 | variation=7 | 3 |
| P | `undergroundbiomes:igneous_stone_stairs_east` | 6 | facing=east, half=bottom, shape=straight, type=komatiite | 3 |
| Q | `divinerpg:workshop_lamp` | 0 |  | 3 |
| R | `chisel:factory` | 10 | variation=10 | 9 |
| S | `undergroundbiomes:igneous_stone_stairs_south` | 1 | facing=south, half=bottom, shape=straight, type=black_granite | 6 |
| T | `undergroundbiomes:igneous_stone_stairs_east` | 1 | facing=east, half=bottom, shape=straight, type=black_granite | 6 |
| U | `undergroundbiomes:igneous_stone_stairs_north` | 1 | facing=north, half=bottom, shape=straight, type=black_granite | 2 |

## Layers

Each cell shows the target block. A dot means to leave the position alone unless it appears in the change list. The gold outline marks the anchor column.

### Y -3

![Layer -3](layer--3.svg)

### Y -2

![Layer -2](layer--2.svg)

### Y -1

![Layer -1](layer--1.svg)

### Y +0

![Layer 0](layer-0.svg)

### Y +1

![Layer 1](layer-1.svg)

### Y +2

![Layer 2](layer-2.svg)

### Y +3

![Layer 3](layer-3.svg)

### Y +4

![Layer 4](layer-4.svg)

### Y +5

![Layer 5](layer-5.svg)

### Y +6

![Layer 6](layer-6.svg)

### Y +7

![Layer 7](layer-7.svg)

### Y +8

![Layer 8](layer-8.svg)

### Y +9

![Layer 9](layer-9.svg)

### Y +10

![Layer 10](layer-10.svg)
