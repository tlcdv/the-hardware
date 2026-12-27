# the-hardware

Open, 3D-printable parts for thermodynamic computing, neuromorphic engineering, brain-signal
recording and small-satellite education. Every part is generated from code (CadQuery), so you can
read it, change a parameter and build it again.

License: [CERN-OHL-S v2](LICENSE). Attribution is required. If you share a changed design or
sell a product made from it, you must publish your changed source under the same license.

| [EEG headset frame](designs/eeg-headset-frame/) | [EEG band](designs/eeg-band/) | [Tang Nano 9K case](designs/tang-nano-9k-case/) | [Optical Kuramoto bench](designs/optical-kuramoto-bench/) | [Plant bioelectricity stand](designs/plant-bioelectricity-stand/) |
|---|---|---|---|---|
| ![EEG headset frame on a glass head model, render](designs/eeg-headset-frame/renders/hero-front.png) | ![EEG band on a glass head model, render](designs/eeg-band/renders/hero-side.png) | ![Tang Nano 9K case, exploded CAD render](designs/tang-nano-9k-case/renders/exploded-branded.png) | ![Optical Kuramoto bench, exploded CAD render](designs/optical-kuramoto-bench/renders/bench-exploded-branded.png) | ![Plant bioelectricity stand, flytrap render](designs/plant-bioelectricity-stand/renders/stand-flytrap-branded.png) |

## Why hardware

[The Consciousness Research](https://theconsciousness.ai/) works with a hypothesis. Consciousness may emerge in the coordinated electrical activity of a physical circuit, and a program that only calculates that activity is not enough. The software is the blueprint, and the long-term goal is to run that circuit in a physical material. No chip runs any part of it yet.

<a href="https://www.youtube.com/shorts/Yn5lVB1qTrE"><img src="assets/film-brain-short.jpg" alt="Does a mind need a brain? Film on YouTube" width="240"></a>

[Does a mind need a brain?](https://www.youtube.com/shorts/Yn5lVB1qTrE) (1:44) explains the idea with a score, a piano and the music. The plan is on [From software to a physical circuit](https://theconsciousness.ai/thermodynamic-computing/#from-software-to-a-physical-circuit).

## Films

Every hardware film is linked here and in the README of its design.

| Film | Design |
|---|---|
| <a href="https://www.youtube.com/shorts/nJeuHSMGdzQ"><img src="assets/film-plant-short.jpg" alt="Can a Plant With No Brain Count to 2? Film on YouTube" width="240"></a><br>[Can a Plant With No Brain Count to 2?](https://www.youtube.com/shorts/nJeuHSMGdzQ) (1:35) | [plant-bioelectricity-stand](designs/plant-bioelectricity-stand/) |
| [![Can a computer bind rhythms at the speed of light? Film on YouTube](https://img.youtube.com/vi/ESYS1505OEs/mqdefault.jpg)](https://youtu.be/ESYS1505OEs)<br>[Can a computer bind rhythms at the speed of light?](https://youtu.be/ESYS1505OEs) (1:54) | [optical-kuramoto-bench](designs/optical-kuramoto-bench/) |
| [![Print an EEG headband and see your blinks and alpha waves, film on YouTube](https://img.youtube.com/vi/5YII1HK1nv0/mqdefault.jpg)](https://youtu.be/5YII1HK1nv0)<br>[Print an EEG headband and see your blinks and alpha waves](https://youtu.be/5YII1HK1nv0) (1:06) | [eeg-band](designs/eeg-band/), [eeg-viewer](software/eeg-viewer/) |
| [![Print an EEG headset and watch your brain in the browser, film on YouTube](https://img.youtube.com/vi/r6wWGMYatmw/mqdefault.jpg)](https://youtu.be/r6wWGMYatmw)<br>[Print an EEG headset and watch your brain in the browser](https://youtu.be/r6wWGMYatmw) (1:06) | [eeg-headset-frame](designs/eeg-headset-frame/), [eeg-viewer](software/eeg-viewer/) |
| [![A box for a computer that runs on noise, film on YouTube](https://img.youtube.com/vi/6x5qe1VAy_4/mqdefault.jpg)](https://youtu.be/6x5qe1VAy_4)<br>[A box for a computer that runs on noise](https://youtu.be/6x5qe1VAy_4) (1:56) | [tang-nano-9k-case](designs/tang-nano-9k-case/) |

## Print files

You do not need Python. Each release below has the STL and STEP files under "Assets".

| Design | Download |
|---|---|
| EEG band | [eeg-band v0.3.0](https://github.com/tlcdv/the-hardware/releases/tag/eeg-band-v0.3.0) |
| EEG headset frame | [eeg-headset-frame v0.3.0](https://github.com/tlcdv/the-hardware/releases/tag/eeg-headset-frame-v0.3.0) |
| Tang Nano 9K case | [tang-nano-9k-case v0.1.2](https://github.com/tlcdv/the-hardware/releases/tag/tang-nano-9k-case-v0.1.2) |
| Optical Kuramoto bench | [optical-kuramoto-bench v0.1.1](https://github.com/tlcdv/the-hardware/releases/tag/optical-kuramoto-bench-v0.1.1) |
| Plant bioelectricity stand | [plant-bioelectricity-stand v0.2.1](https://github.com/tlcdv/the-hardware/releases/tag/plant-bioelectricity-stand-v0.2.1) |

No design is printed yet. Print one part first and check it before you print the rest.

## Designs

| Design | For | State |
|---|---|---|
| [tang-nano-9k-case](designs/tang-nano-9k-case/) | Sipeed Tang Nano 9K FPGA board, used by the [thermospike](https://github.com/tlcdv/thermospike) FPGA reference design | v0.1.2. Fit checked in CAD only. **Not printed yet.** |
| [eeg-headset-frame](designs/eeg-headset-frame/) | 16-channel EEG headset frame, sizes S, M, L, for the OpenBCI Cyton board with the Daisy module and OpenBCI 5 mm dry comb electrodes. Recording only. [Build guide](https://theconsciousness.ai/hardware/designs/eeg-headset-frame/), [live viewer](https://theconsciousness.ai/hardware/eeg-viewer/) | v0.3.0. Checked in CAD only. **Not printed yet.** |
| [eeg-band](designs/eeg-band/) | 3-channel EEG band, sizes S, M, L, on the 10-20 ring (Fp1, O1, O2), for the Upside Down Labs NPG Lite wireless board in a side pod. Recording only. [Build guide](https://theconsciousness.ai/hardware/designs/eeg-band/), [band demo in the viewer](https://theconsciousness.ai/hardware/eeg-viewer/?demo=band) | v0.3.0. Checked in CAD only. **Not printed yet.** |
| [optical-kuramoto-bench](designs/optical-kuramoto-bench/) | Desktop optical-electronic loop (`OKB-BENCH`) with a 650 nm laser module, 25.4 mm 50-50 beamsplitter cube, two mirrors in a Michelson layout, Thorlabs DET10A2 detector, fast comparator and Sipeed Tang Nano 9K FPGA, read on a 200 MHz oscilloscope. [Build guide](https://theconsciousness.ai/hardware/designs/optical-kuramoto-bench/), [physics blueprint](https://theconsciousness.ai/photonic-substrate/#benchtop-prototype-bom) | v0.1.1. Checked in CAD only. **Not printed and not tested with optical parts yet.** |
| [plant-bioelectricity-stand](designs/plant-bioelectricity-stand/) | Glass case for recording the slow electrical signals of a living plant (Venus flytrap, Mimosa; open mode for basil and tomato) with a plant recording board such as the Backyard Brains Plant SpikerBox. Round plinth with a board drawer, bought 150 mm clear acrylic tube, optional copper mesh shield, sliding wire rod. Recording only. [Build guide](https://theconsciousness.ai/hardware/designs/plant-bioelectricity-stand/) | v0.2.1. Checked in CAD only. Board size is an estimate. **Not printed yet.** |

## Software

| Software | What it does | State |
|---|---|---|
| [eeg-viewer](software/eeg-viewer/) | Live EEG in the browser for the EEG headset frame, the EEG band (NPG Lite), a Muse or an OpenBCI Cyton, with spectrum, band power, alpha head map, contact check, eyes closed test and CSV recording. MIT. [Open it](https://theconsciousness.ai/hardware/eeg-viewer/) | v0.1.0. Muse and OpenBCI decoders match the muse-js and OpenBCI reference test data. The NPG Lite decoder follows the maker's published packet layout. **Not run with a real device yet.** |

![Open EEG Viewer, demo recording with the eyes closed](software/eeg-viewer/screenshot.png)

## Two variants of each part

If you sell prints of these designs, use the `store` variant. No name or mark of this project
may appear on a part that is sold. See [NOTICE](NOTICE).

| Variant | Marks on the part | Use |
|---|---|---|
| `store` | Part number and license name only | Print services |
| `branded` | Project mark and the source URL | Personal prints only. Never sold, never listed on a print service |

The shape is the same. Renders use the project's colours: near black background, red-pink
`#e64254` with light pink `#ffb3bd` edge lines, clear glass parts with near white edge lines, and the main logo at the bottom right
(`python render.py <design>`). Copies without the logo go to `renders/listing/` for print service
listings. All parts share one shape language (`common/style.py`): the same edge
radius and chamfer, and a row of vent slots whose lengths follow a Boltzmann distribution,
exp(-E / T).

## Build

```
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt   # Windows
# .venv/bin/python -m pip install -r requirements.txt     # Linux, macOS
python build.py           # STL and STEP into designs/<name>/files/, plus fit checks
python build.py --check   # fit checks only
python render.py tang-nano-9k-case
python render.py eeg-headset-frame
```

The fit checks fail when a part is not one valid solid, when two parts of a case overlap, or when a
case overlaps the simplified board model.

Ready STL and STEP files are attached to each [release](https://github.com/tlcdv/the-hardware/releases).

## Honest test state

Each design README has a test table. A design is "printed" only after a real print, and "fit
tested" only after a real board was mounted in it. Until then, measurements that are not in the
manufacturer's drawing are marked as estimates.

## Source location

The source of every design is this repository:
https://github.com/tlcdv/the-hardware. See [NOTICE](NOTICE).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Outside contributions need a signed
[contributor license agreement](CLA.md).
