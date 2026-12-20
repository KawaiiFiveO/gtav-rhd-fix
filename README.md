# GTAV RHD Layout Fix

This fix allows you to pick up NPCs as passengers when driving an add-on right-hand drive (RHD) car.

Add-on RHD cars come with a custom layout, such as `LAYOUT_LOW_RHD`. NPCs can't be picked up in a car with a custom layout name. This is fixed by giving the car an RHD layout under a vanilla name, `LAYOUT_STD_STRATUM`, defined in the base `vehiclelayouts.meta` in `update.rpf`.

## Requirements

- GTA V Legacy 3725 or later, or Enhanced 1.0.1158 or later
- Legacy: OpenIV with OpenIV.asi
- Enhanced: OpenRPF, and an RPF editor for Enhanced such as OpenIV Fix or CodeWalker v30_dev48
- Python 3, for the scripts in `tools/`
- A car with this rig: `seat_dside_f` and `steeringwheel` on the right, `door_dside_f` on the left

To check the rig, print the car's bone positions; `x` above 0 is the car's right:

```
python tools/bones.py "mods/update/x64/dlcpacks/na1/dlc.rpf" x64/vehicles.rpf/na1.yft seat_dside_f steeringwheel door_dside_f
```

A car with a different rig needs its own entry points; see [Layout](#layout).

## Installation

### Base layout

Done once for all cars. In an RPF editor, replace `mods/update/update.rpf/common/data/ai/vehiclelayouts.meta` with `vehiclelayouts.meta`.

The layout only works in the base file; a copy of a vanilla name in a dlcpack is ignored.

**Warning:** Replacing `mods/update/update.rpf` with a newer copy removes the layout. Install the file again.

### Other game versions

For other versions not covered in Requirements, patch the game's own file:

1. Export `common/data/ai/vehiclelayouts.meta` from `mods/update/update.rpf`.
2. Patch the exported file:

   ```
   python tools/patch.py "path/to/vehiclelayouts.meta"
   ```

3. Replace `common/data/ai/vehiclelayouts.meta` in `mods/update/update.rpf` with the patched file.

A file can be patched once; for another patch, export it again.

### Each car

In the car's `dlc.rpf`, edit `data/vehicles.meta`:

```
...
      <layout>LAYOUT_STD_STRATUM</layout>
...
```

The car's own `data/ai/vehiclelayouts.meta` can stay as it is.

## Layout

`LAYOUT_STD_STRATUM` is vanilla `LAYOUT_LOW` with the doors and drive-bys swapped. Seats and entry animations are vanilla items, referred to by name; entry points and seat animations are new.

| Entry point | Door | Seat | Entry animations |
|---|---|---|---|
| `A80_ENTRY_POINT_DRIVER` | `door_pside_f`, right | `SEAT_LOW_FRONT_LEFT`, bone `seat_dside_f` | `ENTRY_POINT_ANIM_LOW_FRONT_RIGHT` |
| `A80_ENTRY_POINT_PASSENGER` | `door_dside_f`, left | `SEAT_LOW_FRONT_RIGHT`, bone `seat_pside_f` | `ENTRY_POINT_ANIM_LOW_FRONT_LEFT` |

| Seat animations | Copy of | Drive-bys |
|---|---|---|
| `A80_SEAT_ANIM_DRIVER` | `SEAT_ANIM_LOW_FRONT_LEFT`, with `WeaponAttachedToLeftHand` | `DRIVEBY_LOW_FRONT_RIGHT` |
| `A80_SEAT_ANIM_PASSENGER` | `SEAT_ANIM_LOW_FRONT_RIGHT`, without `WeaponAttachedToLeftHand` | `DRIVEBY_LOW_FRONT_LEFT` |

All four are in `tools/a80-layout.meta`, under the layout's working name `LAYOUT_A80`; `tools/patch.py` renames it.

To use a different vanilla name, set it in the cars' `vehicles.meta` and pass it to `tools/patch.py`; vanilla vehicles with that layout get the RHD layout too:

```
python tools/patch.py "path/to/vehiclelayouts.meta" --name <vanilla layout>
```

## Known vehicles

| Model | Car | Rear seats |
|---|---|---|
| `a80` | Toyota Supra (A80) | None |
| `na1` | Honda NSX-R (NA1) | None |
| `er34` | Nissan Skyline ER34 | Bones only; not in the layout |
| `FD` | Mazda RX-7 (FD3S) | None |
| `mfc` | Mazda RX-7 (FC3S) | Bones only; not in the layout |
| `r32` | Nissan Skyline GT-R (BNR32) | None |
| `skyline` | Nissan Skyline GT-R (BNR34) | None |

## Known issues

The Stratum uses the same layout: two seats, driver through the right-hand door.
