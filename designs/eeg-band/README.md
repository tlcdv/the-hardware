# Open EEG band (EEGB) v0.3.0

A 3D-printable band with 3 EEG channels and a small wireless board. It is one closed ring on the
circumference line of the 10-20 map, 10 % above the nasion and the inion. One sensor sits on the
forehead at Fp1 and two sit at the back of the head at O1 and O2. The board rides in a slim pod
above one ear and its battery in a pod above the other. It is our own design, made from scratch in
[`design.py`](design.py), and it uses the head model, the hub and the electrode carrier of the
[EEG headset frame](../eeg-headset-frame/).

Board: Upside Down Labs Neuro PlayGround Lite (NPG Lite), 3 channels, ESP32-C6, Bluetooth LE,
Adafruit Feather size, battery powered. The [Open EEG Viewer](../../software/eeg-viewer/) reads it
over Web Bluetooth. Variant B (wired): an Arduino Nano ESP32 in the board pod and 3 BioAmp EXG
Pill boards in the battery pod.

Recording only. This is not a medical device. It does not diagnose or treat anything, and it has
no part for stimulation. Use a battery. If you use variant B on USB, run the computer on its
battery, never on the wall supply.

![The band on the head model, from the side](renders/hero-side.png)

Build guide with the parts list: https://theconsciousness.ai/hardware/designs/eeg-band/

## Get the print files

Download the STL and STEP files from the [v0.3.0 release](https://github.com/tlcdv/the-hardware/releases/tag/eeg-band-v0.3.0). You do not need
Python. Open "Assets" on that page and take the files of one size plus the covers and the carrier.

Do not print v0.2.0. Its parts cannot be assembled with the leads inside (see "Changes").

## The shape

The whole ring is one smooth loft. Its cross-section is a superellipse (a rounded lens) whose
width and thickness change along the ring. It is wide and thin on the forehead, with a collar at
each joint, a pod above and behind each ear (at 100 degrees from the front) and a firm arc at the
back. One script makes sizes S, M and L for 540, 570 and 600 mm head circumference.

## Parts

| Part | Material | Print | Files |
|---|---|---|---|
| Front band, S, M or L | TPU 95A | 1 | `eeg-band-<size>-front.stl` |
| Board pod (left), S, M or L | PETG, clear | 1 | `eeg-band-<size>-pod-board.stl` |
| Battery pod (right), S, M or L | PETG, clear | 1 | `eeg-band-<size>-pod-battery.stl` |
| Rear arc with the O1 and O2 hubs, S, M or L | PETG | 1 | `eeg-band-<size>-rear.stl` |
| Board cover | PETG | 1 | `eeg-band-cover-board-store.stl` or `-branded` |
| Battery cover | PETG | 1 | `eeg-band-cover-battery.stl` |
| Electrode carrier | PETG, clear | 2 | `eeg-band-carrier.stl` (same as the frame carrier) |

The front band has snap sockets at Fp1, Fpz and Fp2 (a 4 mm stud, a 12 mm counterbore for the
lead connector and a 20 mm recess for the electrode disc inside). Fpz and Fp2 are spare sockets. Their
leads must pass the counterbore of the next socket, and that is not checked.
A tongue at each end of the front band and the rear arc slides into a socket in the pod. Two short
M3 self-tapping screws hold each joint, one from the top edge and one from the bottom edge. The
leads lie in a channel with a narrow mouth on the head side, so you press them in from the inside
of the band. In the rear arc the channel goes around the O1 and O2 hubs. The battery lead runs
from the right pod through the rear arc to the board in the left pod. The board pod has a hole for
the earclip lead. The rear arc carries the names O1 and O2 engraved on the hubs,
so it has no store or branded variant. Only the board cover has a branded variant, with the compass
mark beside the Boltzmann vents.

Bought parts: NPG Lite board, 1S LiPo pouch cell with a PicoBlade plug and a protection circuit
(503035 type, 5 x 30 x 35 mm; the pod takes up to 8 x 30 x 40 mm), a thin foam pad under the cell,
2 OpenBCI 5 mm dry comb electrodes, 1 to 3 snap electrodes (gel or dry) for the forehead,
1 earclip electrode for the reference, 8 M3 x 8 self-tapping screws (joints), 4 M2.5 x 4 self-tapping screws (board), 4 M2 x 8 self-tapping screws (covers),
2 M3 x 6 set screws (carriers).

The channel is 2.4 mm wide in the front band and 3.2 mm in the rear arc and the pods. The rear
channel takes 4 leads up to 1.2 mm thick. A battery plug does not go through it. Run the wire
first and fit the plug after, or solder an extension of about 35 cm and insulate both joints.

## Printing

- The files are in the position of the assembled band. Use "place on face" or turn each part in
  your slicer.
- Front band: TPU 95A, on its edge, with a brim. Rear arc and pods: PETG, with supports.
- Covers: flat face on the bed. Carriers: standing on the cap.
- Print the board pod and one end of the rear arc first and try the joint before you print the rest.
- None of this is tried on a printer yet.

## Head size

S is for a head of about 54 cm, M 57 cm and L 60 cm. Many children have a smaller head than size S.
There is no child size yet.

Warning from the maker of the board: the battery input of the NPG Lite has no polarity
protection. Check the plug polarity before you connect a battery.

## Images

Renders in Blender from the v0.2.0 meshes, not photos. In v0.3.0 the two rear hubs have a wider base
and the joints have short screws. The rest looks the same. The glass shape is the ellipsoid head
model. The dark blocks in the pods are simplified models of the board and the battery.

| | |
|---|---|
| ![Band from the front](renders/hero-front.png) | ![Band from the back](renders/hero-back.png) |
| From the front: the soft band with the Fp1, Fpz and Fp2 sockets | From the back: the hubs at O1 and O2 |
| ![Band from the side](renders/hero-side.png) | ![Board pod](renders/hero-pod.png) |
| From the side: the board pod above the ear | The board pod, branded cover |

Copies without the logo, for print service listings, are in [`renders/listing/`](renders/listing/).

## Test state

| Check | State |
|---|---|
| Parts overlap in CAD (front/pods, rear/pods, covers/pods, board and battery with pods and covers) | Passed, 0.000 mm3, sizes S, M, L |
| Leads from the front band and from the battery to the board, with every screw and carrier in place | Passed. At least 2.2 mm free in the 2.4 mm channel and 3.0 mm in the 3.2 mm channel, sizes S, M, L |
| Lock screws of the carriers can be reached with a driver | Passed, 0.000 mm3, sizes S, M, L |
| Cover screws beside the lead channel | Passed, 1.9 mm of wall or more, sizes S, M, L |
| Pod floors | Passed, 1.2 mm or more, sizes S, M, L |
| Each STL is one closed mesh | Passed |
| Board and battery inside the closed pods | Passed, 0.000 mm3 outside, sizes S, M, L |
| Variant B proxies (Nano ESP32, 3 EXG Pills) in the pods and covers | Passed, 0.000 mm3. Outline proxies only |
| Front band to scalp on the head model | 0.5 mm (the band presses it on) |
| Pods to scalp on the head model | Passed, 0.5 mm (minimum 0.3 mm, the pod ends meet the front band). The lowest point of the pods is 28 to 33 mm above ear canal level |
| Rear arc to scalp on the head model | Passed, 3.0 mm (minimum 2.5 mm) |
| Carriers in the hubs at the contact position | Passed, 0.000 mm3 overlap, carrier 4.1 mm above the scalp model before you push it down |
| Each part inside a 250 x 250 x 250 mm print volume | Passed. The largest part (L front) is 163 mm |
| Board outline and holes | **Estimate.** Adafruit Feather standard (50.8 x 22.86 mm, holes 2.54 mm from the corners). Upside Down Labs publishes no drawing of the NPG Lite |
| Room above the board | **Estimate.** 7 mm, base board only |
| Channel wiring (which input goes to Fp1, O1, O2, the reference and the bias) | **Not checked** with the maker's docs |
| Snap socket | For a 4 mm snap stud. **Not checked** with a real electrode |
| NPG Lite source in the viewer | Built from the maker's published packet layout, decoder tests pass. **Not run with a real board** |
| Printed | **No** |
| Tried on a head | **No** |
| Signal recorded with this band | **No** |

Do not order a print for a project that depends on it until the "Printed" and "Tried on a head"
rows say yes.

## Film

[![Print an EEG headband and see your blinks and alpha waves, film on YouTube](https://img.youtube.com/vi/5YII1HK1nv0/maxresdefault.jpg)](https://youtu.be/5YII1HK1nv0)

[Print an EEG headband and see your blinks and alpha waves](https://youtu.be/5YII1HK1nv0) (1:06, YouTube) shows the band on the 10-20 ring, the three sizes from one script, the board
and the battery in their side pods, and the [Open EEG Viewer](../../software/eeg-viewer/) with the band demo. The band shots
are renders of this CAD. The brain waves in the film are open PhysioNet data, not recorded with the band. A blink is an eye
signal (EOG), not a brain signal.

## Build

```
python build.py          # exports files/ and runs the checks of every design
python build.py --check  # checks only
```

## Changes

| Version | Date | Change |
|---|---|---|
| v0.3.0 | 2026-12-27 | First version with print files. Four faults of v0.2.0 are corrected. The M3 bolt of each joint went through the lead channel and closed it. The carriers at O1 and O2 closed the way of the battery lead. The floor of the battery pod was 0.2 mm at its thinnest point. The cover screws ended on top of the lead channel. They now sit 5 mm beside it. The build now checks all four. |
| v0.2.0 | 2026-11-21 | CAD and renders only. Do not print. |

## License

CERN-OHL-S-2.0, like every design in this repository. See the root [LICENSE](../../LICENSE)
and [NOTICE](../../NOTICE). The `store` files carry no name or logo. The `branded` files are for
personal prints only.
