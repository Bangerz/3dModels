# Inverloch high-speed drive through the real controls

Desktop Chrome replayed the same 12.6 seconds of keyboard input on the laptop’s RTX 5070. Only the first pose of each case is set. The normal and boosted bends, fence scrape, passing car and square impact all ran through the native controller. The corrected build passed 20 of 20 case checks across the four configurations. Each delayed run injected one 90 ms pause while the driver was steering under boost.

| Build | Target FPS | Injected delay | Cases passed | Worst boosted frame | Ute speed 250 ms after passing contact | Ute speed 250 ms after square impact |
|---|---:|---:|---:|---:|---:|---:|
| Corrected | 60 | 0 ms | 5/5 | 18.9 ms | 31.92 m/s | 0.00 m/s |
| Corrected | 30 | 0 ms | 5/5 | 34.9 ms | 31.92 m/s | 0.00 m/s |
| Corrected | 30 | 90 ms | 5/5 | 124.8 ms | 31.92 m/s | 0.00 m/s |
| Corrected | 60 | 90 ms | 5/5 | 105.7 ms | 31.92 m/s | 0.00 m/s |
| Baseline | 30 | 0 ms | 5/5 | 35.2 ms | 0.17 m/s | -3.78 m/s |
| Baseline | 60 | 90 ms | 5/5 | 105.5 ms | 0.08 m/s | -3.78 m/s |

The corrected ute reached 120 km/h on the normal bend and 166 km/h under boost. The ground-detail rectangles changed in both bends. Each of the four corrected runs recorded intermediate texture weights while steering under boost. On the unmodified 60 FPS run, the normal-bend replacement entered at zero weight around 2.445 seconds into the bend, at 120 km/h.

A single pass per configuration establishes the observed response. It provides limited evidence on comparative frame cost. The baseline 60 FPS delayed recording reported a locked temporary Chrome file after measurement. All six recordings completed with zero page or HTTP errors.

[Input and build hashes, per-case timings and terrain swap positions](summary.json). The summary identifies the raw reports in the local evidence directory.

The native collision test also compared a 32 m/s player car with a 10 m/s NPC at 30 and 60 Hz. The player retained 31.77 and 31.80 m/s respectively during a glancing pass. A square hit against an oncoming NPC stopped the player at first contact at both rates. The test checked the two vehicle footprints for penetration. [Collision measurements](npc-contact.json)

## All four configurations on the Pixel 7

The same physical Pixel 7 ran both builds at each frame target, with an ordinary frame and a deliberate 90 ms delay during the boosted turn. The corrected host, renderer, map and input bytes stayed identical across its four runs. Each of its 20 case checks passed. The full set took eight 12.6-second drives. Both versions received the same inputs in each pair.

| Frame target and injected delay | Frame time p95, before → after | Frame time p99, before → after | Worst boosted frame, before → after | Baseline skin, start → end | Corrected skin, start → end |
|---|---:|---:|---:|---:|---:|
| 30 FPS, 0 ms | 35.6 → 35.9 ms | 42.3 → 45.2 ms | 36.0 → 36.0 ms | 26.7 → 27.3 °C | 27.9 → 28.2 °C |
| 30 FPS, 90 ms | 35.9 → 36.2 ms | 45.9 → 45.5 ms | 123.5 → 125.8 ms | 29.6 → 29.8 °C | 30.1 → 30.2 °C |
| 60 FPS, 0 ms | 22.8 → 22.8 ms | 23.9 → 23.8 ms | 23.8 → 24.2 ms | 31.0 → 31.3 °C | 30.3 → 30.7 °C |
| 60 FPS, 90 ms | 22.9 → 22.8 ms | 25.0 → 24.7 ms | 101.7 → 101.8 ms | 29.4 → 29.8 °C | 28.5 → 29.0 °C |

The original ute retained 0.6 km/h 250 ms after touching the passing NPC. The corrected ute retained 114.9 km/h and came to a full stop at each square impact. The phone’s peak reported Android thermal status was 0. There was one run per build and configuration. Pacing and heat over a sustained drive are recorded in the [176.4-second comparison](../README.md#corrected-collision-host-on-1-december-2026).

[Physical measurements, drive-start and end temperatures, input and build hashes](pixel-matrix.json).
