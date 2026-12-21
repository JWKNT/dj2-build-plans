# Main field collection trial

[Relative block positions and settings](collector.json) · Installed and under test

The 16 × 15 bed uses Roots water soil. The soil can harvest ripe plants. A collector underneath can take the drops without using crop space. The two smaller beds use ordinary farmland and need their own planting tools.

## Live checks

The hopper reports a 17 × 17 × 17 pickup volume after reopening. It covers the entire bed, reaches one block east of the crops and extends one row beyond both short edges. The north side exports items. The other five sides are closed.

The shared drawer bank also receives Dewgonia. Its drawer reached 2,048 items and the new hopper started accumulating the excess. Keep both cart routes intact while testing the return line. Check that the backlog drains before extending collection to the next beds.

## Feed to storage

Use the northwest crop as the origin. Count eight east. The following section looks east, with north to the left. Preserve the rails during the trial.

```text
South     0  1  2  3  4  5  6  7
Crops     A  A  A  A  A  A  A  A
Soil      W  W  W  W  W  W  W  W
Tracks    =  =  =  =  =  =  =  =
Support   #  #  #  #  #  #  #  #
Return    D  <  <  H           +
```

**D** marks the existing drawer controller. Follow the two itemducts south. Hang the new Absorption Hopper (**H**) underneath the next sandstone block. Keep the itemducts and their existing connections. Direct item output north. Set the pickup center four blocks south (**+**) of the hopper.

## Hardware and checks

- Use one new Absorption Hopper. Make five Radius Upgrades from 20 each of Ender Pearls, Red Alloy Ingots and Mobgrindium Ingots. Craft the pearls into five blocks first.
- Check the controller's available space and drawer assignments. Confirm the itemduct accepts items from the south. Keep an eye on the hopper while setting range.
- With five upgrades the expected pickup width is 17 blocks. Check both far corners of the bed, the return duct and the increase in stored seeds and aubergines. Verify other crops can still reach storage.
- Keep collecting from the separate Roots beds south of the pickup volume. Retire a cart only after tracing its entire route and verifying each collection point. Recover all items and track components.
