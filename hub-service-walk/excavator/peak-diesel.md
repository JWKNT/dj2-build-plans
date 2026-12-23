# Standby diesel generator

[Generator layers and production rates](peak-diesel.json) · [Works lift display](lift-display.md) · [Farm feed](../farming/aubergine-cutoff.md)

**Design study.** Leave the first generator in charge of normal loads. During the charging check, it added about 65,700 FE per second to the cube with the rest of the base running. A second machine would help when that gain disappears under simultaneous heavy loads. It would also draw down the fuel reserve twice as fast while both machines run.

## Shared fuel

These numbers use the installed IE 0.12-98 settings and the pack recipes. Full output assumes 20 ticks per second and continuous input.

| Machine | Input | Output limit |
| --- | --- | --- |
| Fermenter | Eight aubergines per 80 ticks | 8 mB ethanol per tick |
| Squeezer | Eight seeds per 80 ticks | 14 mB plant oil per tick |
| Refinery | 8 mB ethanol and 8 mB plant oil per tick | 16 mB biodiesel per tick |
| Generator | 1,000 mB per 125 ticks | 4,096 FE per tick |
| Two generators | 16 mB per tick combined | 8,192 FE per tick |

The fermenter and refinery would have to run at their maximum rates to sustain two generators. A second squeezer alone would add no capacity. For a full minute of dual output, allow 120 fruit and about 69 seeds. Compare those figures with net farm deliveries over a full harvest cycle before expanding the processing line.

The 180,000 mB tank alone holds 92.16 million FE of gross generation. With no new fuel entering, it lasts 18 min 45 s on one machine or 9 min 22.5 s on two. A 42-second run with both generators active draws 13,440 mB before refills.

## Standby controls

- Give the second generator its own disable lever and a lower charge threshold. Leave the existing charge tap, wheel lockouts and primary generator controls intact.
- Feed the storage cube directly. The installed MV connector accepts up to 8,192 FE per tick, equal to both generators at full output. Check for other input sources and verify the cube can accept the combined rate.
- Test the control on a lamp first. Confirm an ordinary recharge leaves the standby machine disabled. Test a falling charge, a recovery and an interruption of the control signal. Require a way to hold the unit off manually.
- Compare fuel levels at both ends of a run. Read the external buffer and the internal tanks separately. Retain the west maintenance approach and the existing guard around the vertical MV wire.

## Generator layers

Stand at the output end and look toward the radiators. Each line runs left to right. A dot leaves the position empty. The control sits on the right in this orientation.

```text
bottom   middle   top
 PGP      GGG     ...
 SPS      HHH     .H.
 SPS      HHR     HHH
 SPS      HHH     .H.
 TTT      TTT     TTT
```

| Mark | Part | Count |
| --- | --- | ---: |
| G | Generator block | 4 |
| H | Heavy engineering block | 13 |
| P | IE fluid pipe | 5 |
| R | Redstone engineering block | 1 |
| S | Steel scaffolding | 6 |
| T | Radiator | 9 |

Reserve 38 machine blocks plus the feed, control, wiring and access space. Keep the output connections accessible from above.
