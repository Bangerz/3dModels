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

The physical Pixel 7 previously ran ordinary 60 FPS and delayed 30 FPS cases. This desktop matrix completes the remaining combinations for behavior verification. A single pass per configuration establishes the observed response. It provides limited evidence on comparative frame cost. The baseline 60 FPS delayed recording reported a locked temporary Chrome file after measurement. All six recordings completed with zero page or HTTP errors.

[Input and build hashes, per-case timings and terrain swap positions](summary.json). The summary identifies the raw reports in the local evidence directory.

The native collision test also compared a 32 m/s player car with a 10 m/s NPC at 30 and 60 Hz. The player retained 31.77 and 31.80 m/s respectively during a glancing pass. A square hit against an oncoming NPC stopped the player at first contact at both rates. The test checked the two vehicle footprints for penetration. [Collision measurements](npc-contact.json)
