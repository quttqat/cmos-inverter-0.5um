# 0.5 µm Twin-Well CMOS Inverter

Process design, simulation and electrical verification of a planar CMOS inverter (Structure 1) in Silvaco Athena and Atlas.
NANENG 301, Fabrication Techniques, Fall 2026, Zewail City of Science and Technology.

**[Open the interactive 3D model](https://quttqat.github.io/cmos-inverter-0.5um/)**

## Results

| Parameter | Target | Simulated |
|---|---|---|
| Gate oxide | 13.9 nm | 13.4 nm |
| Field oxide | 500 nm | 500 nm |
| Effective channel length, NMOS / PMOS | 0.40 µm | 0.429 / 0.444 µm |
| Source/drain depth, n⁺ / p⁺ | 0.20 / 0.25 µm | 0.179 / 0.236 µm |
| Well depth, n / p | 2.2 µm | 2.27 / 2.06 µm |
| Threshold voltage (Atlas), NMOS / PMOS | +0.70 / −0.79 V | +0.713 / −0.713 V |
| Inverter switching point | – | 1.33 V |
| Maximum gain | – | −25.5 |

The PMOS channel length (+11.1%) and the n⁺ depth (−10.5%) are slightly outside the ±10% tolerance. The report explains why.

## Files

| Folder | Content |
|---|---|
| `silvaco/` | Complete Athena and Atlas deck, `cmos_inverter.in` |
| `report/` | Phase 3 report (PDF, LaTeX source and figures) |
| `phase2/` | Analytical calculations, simulation plan and the Python optimizer for oxide thickness and channel doping |
| `results/` | Athena structure files, extracted values, Atlas log files and the graphs drawn from them |
| `docs/` | Interactive 3D model, `index.html` |

## How to use

- **Simulation:** open `silvaco/cmos_inverter.in` in DeckBuild and run it. It writes 30 structure files and three Atlas log files.
- **3D model:** open the [3D page](https://quttqat.github.io/cmos-inverter-0.5um/), or download `docs/index.html` to use it offline. It shows 20 process steps, every layer, and how the inverter switches.
- **Optimizer:** run `python phase2/cmos_05um_optimizer.py` (needs NumPy).
- **Report:** compile `report/phase3_report.tex` with pdfLaTeX, or read `report/phase3_report.pdf`.

## Team

Nada Kotkat, Roqaia Mohammed, Hassan Emad, Amira Ibrahim

Supervised by Dr. Yasmine Elogail and Eng. Amr Shalaby

Figures reproduced from other sources in the report belong to their authors and are cited there.
