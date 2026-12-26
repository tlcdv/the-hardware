# Plant bioelectricity stand (PBS-STAND) v0.2.1

A 3D-printable glass case for recording the slow electrical signals of a living plant, for example
the touch response of a Venus flytrap or a Mimosa. The plant stands under a clear tube on a round
plinth, like a Wardian case or a museum cloche. The recording board slides into a drawer in the
plinth. A thin rod from the lid holds the recording wire just above the leaf. It is our own design,
made from scratch in [`design.py`](design.py).

It is made for a plant recording board such as the Backyard Brains Plant SpikerBox.

![The stand with the 200 mm tube for a Venus flytrap](renders/stand-flytrap-branded.png)

Build guide with the parts list: https://theconsciousness.ai/hardware/designs/plant-bioelectricity-stand/

<a href="https://www.youtube.com/shorts/nJeuHSMGdzQ"><img src="../../assets/film-plant-short.jpg" alt="Can a Plant With No Brain Count to 2? Film on YouTube" width="240"></a>

[Watch Can a Plant With No Brain Count to 2? on YouTube](https://www.youtube.com/shorts/nJeuHSMGdzQ) (1:35)

## Why each part is there

| Part | Job |
|---|---|
| Clear tube | Keeps air movement off the leaf. A leaf that moves gives a false signal. You see the plant all the time |
| Copper mesh inside the tube (optional) | Tied to the board ground, it lowers the mains hum (50 or 60 Hz) that reaches the wire |
| Wire rod and clip | The vendor's Mimosa experiment wraps a thin silver-tip wire around the leaf stalk and says to wait about 10 minutes after any movement. The rod takes the weight of the cable, so only a short slack loop goes to the leaf. The rod slides in the lid and locks with a thumb screw |
| Drawer | Holds the board under the plant. The leads go up through a 12 mm channel into the case |
| Air holes in the lid | Two rings of holes give the plant air and light |

## Two tube heights and an open mode

| Use | Tube | Pot cup |
|---|---|---|
| Venus flytrap | 150 mm wide, 200 mm high | 70 or 85 |
| Mimosa pudica | 150 mm wide, 300 mm high | 85 or 100 |
| Basil, tomato and other large plants | none (open mode: plinth, drawer and cup only) | 100 |

## Images

Renders, not photos. The red-coral parts are printed. The clear part is the bought tube. The dark
parts are the rod and the estimated board.

| | |
|---|---|
| ![Mimosa version](renders/stand-mimosa-branded.png) | ![Exploded view](renders/stand-exploded-branded.png) |
| Mimosa version, 300 mm tube | Exploded view |
| ![Drawer open](renders/drawer.png) | ![Open mode](renders/stand-open-mode.png) |
| Drawer open with the estimated board | Open mode for large plants |
| ![Store variant](renders/stand-flytrap-store.png) | |
| Store variant (no project mark) | |

Copies without the logo, for print service listings, are in [`renders/listing/`](renders/listing/).

## Printed parts

| Part | Material | Print | File |
|---|---|---|---|
| Plinth, 212 mm wide, 52 mm high | PETG or PLA | 1 | `plant-bioelectricity-stand-plinth-store.stl` or `-branded` |
| Drawer | PETG or PLA | 1 | `plant-bioelectricity-stand-drawer.stl` |
| Pot cup for a pot base up to 70, 85 or 100 mm | PETG | 1 | `plant-bioelectricity-stand-cup-<70, 85 or 100>.stl` |
| Lid for the 200 mm or 300 mm tube | PETG or PLA | 1 | `plant-bioelectricity-stand-lid-<flytrap or mimosa>-store.stl` or `-branded` |
| Rod clip | PETG | 1 | `plant-bioelectricity-stand-rod-clip.stl` |

Download the files from the [v0.2.1 release](https://github.com/tlcdv/the-hardware/releases/tag/plant-bioelectricity-stand-v0.2.1). You do not need
Python.

The files are exported in the assembled position. Use "place on face" in your slicer. Print the
plinth with about 15 % infill.

## Bought parts

| Part | Note |
|---|---|
| Plant recording board, for example the Backyard Brains Plant SpikerBox | Its box has the gel, the recording and grounding cables and a 9 V battery (vendor page, 2026-12-02) |
| Clear tube, acrylic or PETG, sold as "6 inch (150 mm)", 150 to 152.4 mm outside, 2.5 to 3 mm wall | Cut it to 200 mm or 300 mm with a fine saw, or have a plastics shop cut it. Three crush ribs in each groove centre the tube |
| Copper mesh, about 470 x 200 mm or 470 x 300 mm (optional) | Rolled inside the tube. One alligator lead to the board ground |
| Round rod, 4 mm, 300 mm long, stainless steel | Use it as it is for the Mimosa version, cut it to about 230 mm for the flytrap version. The clip reaches down to the pot cup rim in both |
| M3 heat-set insert (5 mm outside, 4 mm long) and one M3 x 10 mm knurled thumb screw | Rod lock in the lid. The bushing is 9.4 mm from its face to the rod, so a 10 mm screw clamps the rod just before its head seats |
| A Venus flytrap, a Mimosa or another plant in a pot | The pot base must fit the cup you print |

## Test state

| Check | State |
|---|---|
| Parts overlap in CAD (all assembled parts, both tube heights, the estimated board) | Passed, 0.000 mm3 |
| Every pot cup in the plinth seat | Passed, 0.000 mm3 |
| Cable channel inside the tube | Passed |
| M3 x 10 mm thumb screw reaches the rod | Passed, 0.6 mm past the rod surface |
| 300 mm rod (Mimosa) and 230 mm rod (flytrap), clip down to the pot cup rim | Passed |
| Tubes 150 mm with a 2.5 or 3 mm wall in the grooves | Passed, 0.000 mm3. 0.4 mm play at each crush rib |
| Tubes 152.4 mm with a 2.5 or 3 mm wall | Each crush rib gives 0.8 mm. Not checked with a real tube |
| Each part inside a 250 x 250 x 250 mm print volume | Passed. The plinth is 212 mm wide |
| Board size | **Estimate**, 80 x 120 x 34 mm. Not published. Measure a real unit before printing the drawer |
| Recording wire diameter | **Estimate.** The clip has a 1.6 mm side-entry slot |
| Hum reduction of the copper mesh | **Not measured** |
| Printed | **No** |
| Tested with a plant and a board | **No** |

Recording only. The stand has no part that sends current into the plant. Do not rely on this design
for a project until the "Printed" and "Tested" rows say yes.

## Changes

| Version | Date | Change |
|---|---|---|
| v0.2.1 | 2026-12-27 | First version with print files. The compass mark on the branded lids now gives a closed mesh. No change to the shape or the fit. |
| v0.2.0 | 2026-12-02 | Glass case. CAD and renders only. |

## License

CERN-OHL-S v2. See the repository [LICENSE](../../LICENSE) and [NOTICE](../../NOTICE). The `store`
variant has no project mark and is the only variant for print services.
