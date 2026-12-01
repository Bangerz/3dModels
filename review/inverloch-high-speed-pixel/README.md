# Inverloch high-speed driving on the Pixel 7

Physical Android 17, Chrome 157.0.8103.78, Mali-G710, portrait, Medium graphics, 534 × 985 rendering buffer, 90 Hz Android display cadence, USB power and battery saver off. Timing measures the interval between native Three.js scene renders. Temperature is Android’s virtual-skin estimate. Battery temperature and thermal status are included in the samples.

## Sustained combined beta

Each run applies the same accelerator, steering, boost and brake events through the driving controller. The five Cuttriss and A’Beckett cases repeat 14 times, for 176.4 seconds. Only each case’s starting pose and speed are set. The renderer and host changes are tested together in this pair.

| Metric | Baseline | Combined beta |
|---|---:|---:|
| Entire drive p95 / p99 / worst | 22.6 / 24.1 / 308.8 ms | 22.7 / 24.2 / 136.2 ms |
| First 40 seconds p95 / p99 / worst | 22.7 / 23.9 / 82.1 ms | 22.8 / 23.9 / 40.3 ms |
| Last 40 seconds p95 / p99 / worst | 22.7 / 24.9 / 29.9 ms | 22.8 / 26.9 / 31.3 ms |
| Native scene renders/s | 59.69 | 59.82 |
| Virtual skin at start → finish (peak) | 39.26 → 40.32 °C (40.32 °C) | 38.88 → 40.63 °C (40.63 °C) |
| Battery temperature at start → finish | 32.8 → 34.3 °C | 34.6 → 35.1 °C |
| Maximum Android thermal status | 1 | 1 |
| Frame intervals over 50 ms | 6 | 1 |

The combined beta maintained 59.82 scene renders/s. In the last 40 seconds its p99 was 2.0 ms higher than baseline. The only beta interval over 50 ms occurred on the eighth boosted Cuttriss bend, at 94.06 s. This was one sustained pair. The beta began with a battery 1.8 °C warmer and a virtual skin 0.38 °C cooler, and finished with a virtual skin 0.31 °C warmer. That starting difference limits the thermal comparison.

![Frame pacing and surface temperature throughout the matched drives](warm-drive.svg)

## Short comparisons

Each row is one run. A is the baseline and B is the candidate in that comparison. The core short handling and terrain comparisons used baseline–candidate–candidate–baseline order. The warm handling follow-up adds another candidate and baseline after the initial three runs lacked an end-of-drive temperature. A dash represents a missing endpoint. The 30 fps stress case deliberately blocks the main thread for 90 ms.

| Comparison and run | Scene renders/s | p95 | p99 | Worst | Virtual skin start → finish |
|---|---:|---:|---:|---:|---:|
| handling60-A1 | 59.68 | 22.9 ms | 24.5 ms | 59.1 ms | 30.7 → — °C |
| handling60-B1 | 59.92 | 23.0 ms | 24.3 ms | 42.2 ms | 32.4 → — °C |
| handling60-B2 | 59.92 | 22.9 ms | 24.0 ms | 35.1 ms | 33.5 → — °C |
| handling60-A2 | 59.92 | 23.0 ms | 25.1 ms | 37.1 ms | 34.2 → 34.4 °C |
| handling60-B3 | 59.84 | 22.9 ms | 23.8 ms | 45.6 ms | 38.2 → 38.3 °C |
| handling60-A3 | 59.76 | 22.8 ms | 24.0 ms | 43.7 ms | 38.5 → 38.6 °C |
| handling30stall-A1 | 29.76 | 35.6 ms | 48.3 ms | 123.7 ms | 34.7 → 34.5 °C |
| handling30stall-B1 | 29.84 | 35.4 ms | 45.8 ms | 127.2 ms | 34.6 → 34.6 °C |
| terrain60-A1 | 59.92 | 23.2 ms | 25.0 ms | 43.0 ms | 34.8 → 35.0 °C |
| terrain60-B1 | 59.84 | 22.8 ms | 24.6 ms | 42.3 ms | 35.5 → 35.7 °C |
| terrain60-B2 | 59.92 | 22.7 ms | 24.3 ms | 41.8 ms | 35.8 → 36.2 °C |
| terrain60-A2 | 59.92 | 22.8 ms | 24.7 ms | 39.7 ms | 36.3 → 36.7 °C |
| grade60-A1 | 60.00 | 23.0 ms | 26.4 ms | 26.6 ms | 36.8 → 36.9 °C |
| grade60-B1 | 60.00 | 22.5 ms | 23.1 ms | 23.3 ms | 37.0 → 37.2 °C |
| integrated60-A1 | 59.84 | 22.8 ms | 25.8 ms | 46.4 ms | 37.3 → 37.4 °C |
| integrated60-B1 | 59.92 | 22.9 ms | 23.7 ms | 40.7 ms | 37.7 → 37.8 °C |
| integrated60-B2 | 60.00 | 23.0 ms | 24.8 ms | 39.6 ms | 37.2 → 37.4 °C |
| integrated60-A2 | 59.84 | 23.1 ms | 25.2 ms | 32.3 ms | 37.8 → 38.0 °C |

## Driving outcomes

- At 250 ms after a verified sideswipe against a car moving at 36 km/h, the baseline ute retained 2.0–2.2 km/h and the collision candidate retained 114.9 km/h. At a square hit the baseline rebounded and the candidate stopped.
- In both normal Cuttriss bend runs, the Broadbeach ground image had zero intermediate blend weights before and 15 after. The boosted bend had zero before and 30 after. Both versions reached full coverage.
- Both Reilly–Bayview drives crossed at 85.5 km/h. The centreline joint rise fell from 80.57 to 0.59 mm. Car-body deviation over 8 m fell from 40.85 to 10.10 mm. Peak displayed pitch rate fell from 21.35 to 4.88 degrees/s.
- On a separate active GPS route, the same hint-capable renderer received 0 lookahead calls from the earlier host and 24 from the updated host. Both instances returned the same 83-point lane route.

![Vehicle speed and terrain image weight on the Pixel](handling-and-imagery.png)

## Reproduction and data

[High-speed input fixture and runner](https://github.com/Bangerz/3dModels/tree/3f3b6dd3f8095c0f994e76e3a7714bc7aeb134c0/tools/playtest/performance) · [Collision host](https://github.com/Ashley-Pettit/3dModels/pull/591) · [GPS host](https://github.com/Ashley-Pettit/3dModels/pull/590) · [Ground detail](https://github.com/Ashley-Pettit/ai-forge/pull/67) · [Reilly road](https://github.com/Ashley-Pettit/ai-forge/pull/68) · [Combined export](https://github.com/Ashley-Pettit/3dModels/pull/593)

The Reilly crossing uses a separate 1.75-second input. The GPS comparison uses the first two bend cases and a fixed Cuttriss destination. The sustained repeat retains each case’s original controls and duration. Hashes for inputs, original host HTML, renderer and map are in the JSON summaries. A fresh browser context and a fixed clear-weather clock were used per pass. The first three short handling runs have start readings only. Frame intervals include the transitions between cases. The raw frame file includes one initial draw per run without a preceding interval.

[Per-pass metrics and full asset hashes](short-runs.json) · [Sustained and GPS summaries](supplemental-runs.json) · [Native frame intervals](native-frames.csv.gz) · [Thermal samples](temperatures.csv.gz) · [Slow frames by driving case and vehicle position](slow-frames.csv)

## Corrected collision host on 1 December 2026

The physical Pixel 7 ran the same 176.4-second recording on the [combined release candidate](https://github.com/Bangerz/3dModels/commit/550a865459d24fe3f39d563599a70c4cda701000). All 70 real-control cases passed. The renderer and town map matched the earlier candidate byte for byte. The new host includes the [wall-overlap correction](https://github.com/Bangerz/3dModels/commit/1de30fc62f8ebcc9199e7260975fba14584b4f9e). In the separate matched wall test, the old candidate stayed stuck in both directions. The corrected host cleared the 3 cm overlap in 29.7 ms forward and 45.5 ms in reverse.

| Physical Pixel 7 | Earlier candidate | Corrected candidate |
|---|---:|---:|
| Native scene renders/s | 59.82 | 59.89 |
| p95 / p99 interval | 22.7 / 24.2 ms | 22.8 / 24.2 ms |
| Final 40 s p99 | 26.9 ms | 24.5 ms |
| Worst interval | 136.2 ms | 146.7 ms |
| Intervals over 50 ms | 1 | 1 |
| Virtual skin at start and end | 38.88 → 40.63 °C | 32.68 → 34.85 °C |
| Battery at start and end | 34.6 → 35.1 °C | 27.4 → 28.4 °C |

Both worst frames occurred on the eighth boosted Cuttriss bend. The new one came 0.395 s into the bend, about 85 metres before the previous one at 2.458 s. The phone started 6.2 °C cooler, screen brightness changed from 119 to 128, and peak Android thermal status was 0 on the new run versus 1 on the earlier run. Background activity was unmeasured. A subsequent Pixel profile found 116.6 ms of garbage collection in a 134.7 ms frame. Delaying the start of the drive moved the major collection to the A’Beckett fence scrape. [Hitch investigation](hitch-investigation/README.md).

[Build hashes, frame and temperature measurements, and forward/reverse wall checks](corrected-host.json)

[Five real-control scenarios at both frame targets, with and without a late frame](controls-matrix/results.md)

[Mapped pavement steps and the parked-ute near miss on A’Beckett and Cuttriss routes](coordinate-checks/README.md)
