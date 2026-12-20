RHD layout fix
==============

Allows you to pick up NPCs as passengers when driving a add-on/modded right-hand drive car.


Requirements
------------

- GTA V Legacy, build 3725 or later, or GTA V Enhanced, build 1.0.1158.13 or later
- Legacy: OpenIV with OpenIV.asi
- Enhanced: OpenRPF, and an RPF editor for Enhanced such as OpenIV Fix or CodeWalker v30_dev48


Installation
------------

Do this once for all cars. In your RPF editor, replace this file with the included vehiclelayouts.meta:

    mods/update/update.rpf/common/data/ai/vehiclelayouts.meta

If a game update replaces mods/update/update.rpf, install it again.


Each car
--------

In the RHD car's dlc.rpf, edit data/vehicles.meta and change the layout:

    <layout>LAYOUT_STD_STRATUM</layout>


Known vehicles
--------------

    a80        Toyota Supra (A80)
    na1        Honda NSX-R (NA1)
    er34       Nissan Skyline ER34
    FD         Mazda RX-7 (FD3S)
    mfc        Mazda RX-7 (FC3S)
    r32        Nissan Skyline GT-R (BNR32)
    skyline    Nissan Skyline GT-R (BNR34)

Other cars need seat_dside_f and steeringwheel on the right and door_dside_f on the left. To check, with Python 3:

    python tools/bones.py "<game folder>/mods/update/x64/dlcpacks/<car>/dlc.rpf" x64/vehicles.rpf/<car>.yft seat_dside_f steeringwheel door_dside_f

Bones with x above 0 are on the right.


Other game versions
-------------------

The included vehiclelayouts.meta is compatible with the game versions in Requirements. For other versions, patch the game's own file
with Python 3:

1. In your RPF editor, export mods/update/update.rpf/common/data/ai/vehiclelayouts.meta.
2. Patch the exported file:

       python tools/patch.py "path/to/vehiclelayouts.meta"

3. Install the patched file as in Installation.

The file can only be patched once. To patch again, export it again.


Known issues
------------

The Stratum uses the same layout: two seats, driver through the right-hand door.

Some cars, such as the ER34 and FC3S, have no rear seats with this layout.
