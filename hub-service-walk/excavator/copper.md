# Copper quay

**Wheel formed. Motor isolated.** The deck, landing, control panel and motor connector are installed. Leave the manual stop engaged until the shared return is tested.

[Deck structure](copper-deck.nbt) · [Floor, controls and wiring](copper.json) · [Drive layers](drive-pair.svg) · [Ore survey](cores.json)

![Copper deck with granite inlay and a separate detail of the landing](copper.svg)

## Find the site

From the Magnetite wheel go 21 blocks east, keeping the same height and north–south position. Cinnabar is another 16 blocks east. Count all offsets in this plan from the Copper wheel center. The floor is four below that center. The structure starts at **[−3, −4, −5]** and includes the raised operator platform. Keep the existing three-wide walk along the north edge.

The 88 floor blocks use 46 Chisel Andesite, 22 Underground Biomes Black Granite, 11 Chisel Granite and nine Neon lamps. The landing adds five Black Granite blocks, three matching stairs and a tenth lamp. Walk south up the middle stair to stand on the light at **[5, −2, −4]**. The orange inlay identifies copper from either end of the walk.

## Drive and control panel

The assembled drive has 39 excavator blocks and 29 wheel blocks. All 12 temporary supports are clear. With the motor disconnected, the control changed from 0 to 15 and the latch reset from 144 to 96. The reset was observed 43.55 seconds after the button test began. The manual stop is engaged.

## Assembly reference

Use the 68 permanent cells and 12 temporary supports in the [north-facing drive](drive-pair.json). Apply its local offsets once at Copper. Fit the ends of each row first and work toward its center so the finished blocks leave a clear angle to the remaining faces. Keep the north face of the hammer target clear until the wheel forms.

## Remaining work

Install a locked north-facing drawer with spare capacity and no void upgrade.

The eight channels at the west outlet are occupied. Use the two spare compartments in the [Magnetite drawer](magnetite.md) for copper and nickel. Retain iron above gold on the left. Prime both new slots, recheck both locks and confirm that ME still sees the original pair. Run 22 clear itemducts from the top of the Copper drawer west to the top of the Magnetite drawer. Fit the extraction servo only at Copper. Allow copper, gold and nickel ore with metadata matching. Test each one before enabling extraction for the full batch.

Take the insulated motor feed from the existing relay four west and eighteen north, one above center. The charge control uses the separate signal span in the plan. Verify the manual stop and charge cutoff with the motor disconnected. Once commissioned, run one 840-tick order at a time across the entire fleet, with a starting charge signal of at least 12. Restore the manual stop at the end of every order.
