# A’Beckett and Cuttriss route checks

The survey covered both travel lanes of the mapped roads, the 633 m pose replay and the five native-control trajectories from cycle eight of the corrected Pixel 7 drive. The boosted bend was outside the earlier Cuttriss survey. On Medium, 226,269 paved samples produced zero terrain penetrations and zero pairs of interior asphalt faces within 1 mm at the top surface. Paint and other decorative overlays were outside this measurement. All 46 parked blockers encountered in the wider survey corresponded to a visible vehicle. The actual boosted pixel trajectory crossed zero mapped blockers. [Survey data](survey.json.gz) · [Parked vehicle comparisons](parked-checks.json)

## Four approach roads

A desktop Chrome run drove the native ute on identical timed controls through each junction at approximately 55 km/h on Medium. Each pair used the same host HTML and town map. The original renderer was the Pixel-tested v54. A local renderer combines that source with the [four-junction change](https://github.com/Ashley-Pettit/ai-forge/commit/5a434a7a2d5d3d8b0d9a53a0826be550381594cf). The step is the absolute road-height change over 12 mm of travel. The western A’Beckett approach uses a clear lane beside a parked vehicle.

| Junction | Latitude, longitude | Step before → after | Peak car-body pitch rate before → after |
|---|---|---:|---:|
| Cuttriss / Inverloch–Venus Bay Road | -38.625896, 145.741123 | 79.86 → 0.13 mm | 21.2 → 2.3 °/s |
| Cuttriss / The Esplanade | -38.634292, 145.740600 | 40.01 → 0.10 mm | 11.9 → 1.8 °/s |
| A’Beckett / Sandy Mount Avenue | -38.633541, 145.725129 | 94.02 → 1.25 mm | 22.7 → 13.1 °/s |
| A’Beckett / Ramsey Boulevard | -38.633996, 145.729254 | 80.87 → 0.08 mm | 20.4 → 4.3 °/s |

The four joins add 309 pavement triangles per surveyed tier and 805 gzip bytes to the combined renderer. There is no additional per-frame game logic. The largest body-height deviation from the straight 8 m chord increased on the eastern A’Beckett crossing from 14.5 to 22.2 mm, while its peak pitch rate fell. The adjoining Ramsey link has separate measurements below.

![Measured before and after road profiles](junction-profiles.png)

[Native-control crossings, input and build hashes](matched-crossings.json) · [Before geometry](native-before.json.gz) · [After geometry](native-after.json.gz)

## Reilly Street parked ute

At −38.632434°, 145.728308° the original rectangular blocker clipped the player by 4.83 mm. The rendered ute left 103–110 mm of clearance across Low through Ultra. Fitting this bay’s original parked pose gives the player 67.82 mm of clearance and preserves the real side contact 0.67 m earlier on the trace. The full-town host accepted both clear travel directions and both player headings. Taking, relocating, hiding and restoring the ute are covered by the collision fixture.

![Reilly Street near miss and exact collider outlines](reilly-parked-snag.png)

[Footprints and preset measurements](reilly-parked-snag.json) · [Full-town before and after collision checks](town-scene-check.json)

## Pixel 7 coordinate checks

The physical handset drove through each join in both builds using the native ute controller and identical throttle inputs. All pairs used the same host, map and weather. The first four pairs changed just the four-junction renderer. The final pair added only the [Ramsey slip-road correction](https://github.com/Ashley-Pettit/ai-forge/pull/70). Each recording covers one 1.75-second crossing on Medium at a 60 fps target.

| Crossing | Speed before → after | Pavement step before → after | Peak pitch rate before → after |
|---|---:|---:|---:|
| North Cuttriss | 54.94 → 54.95 km/h | 79.86 → 0.13 mm | 20.7 → 2.3 °/s |
| South Cuttriss | 54.95 → 54.95 km/h | 40.01 → 0.10 mm | 12.0 → 1.7 °/s |
| West A’Beckett | 54.94 → 54.95 km/h | 94.02 → 1.25 mm | 23.0 → 12.9 °/s |
| East A’Beckett | 54.95 → 54.95 km/h | 80.87 → 0.08 mm | 20.4 → 4.3 °/s |
| Ramsey to The Esplanade | 54.95 → 54.95 km/h | 40.24 → 0.24 mm | 10.0 → 2.5 °/s |

One additional cold baseline run at western A’Beckett recorded a 408 ms interval on approach and crossed too late to capture the full 8 m body-motion window. Its result is excluded from the matched table. Both accepted western runs gave scenery six seconds to settle at the starting pose before recording. These short comparisons measure the pavement and body response. The [long drive](../README.md) measures sustained frame pacing.

The Ramsey link adds 38 local triangles and 66 gzip bytes beyond the first four approach fixes. Both graphics tiers retained the first four approach profiles. A wider guard check identified a 79–88 mm height change on Hopetoun Street at Williams Street. A subsequent matched physical Pixel 7 drive at 56.11 km/h verified that the separate repair reduced the measured centre step from 79.28 to 0.46 mm. [Hopetoun device measurements](hopetoun-pixel.json) · [Hopetoun source PR](https://github.com/Ashley-Pettit/ai-forge/pull/71). [Matched Pixel crossings and artifact hashes](physical-crossings.json) · [Ramsey geometry, costs and desktop runs](ramsey-link.json).

On the same handset, both player headings and both travel directions cleared the repaired corner of the original Reilly parked ute. Driving into its actual side still gave a collision. The two loaded pages used the same renderer and map. Only their hosts differed. The three-town emulated two-finger checks also passed immediately after load and after 30 seconds on the combined four-junction and parked-ute candidate. [Physical grid measurements and loaded build hashes](pixel-parked.json).

## Authored town-centre pavement

Downward rays hit the authored bitumen inside the town-centre block and the town road on its outside. The largest height step over 8 mm of travel fell from 54.47 to 3.49 mm on eastern A’Beckett (432 pairs) and from 49.44 to 0.79 mm at the Reilly exit of the original benchmark (404 pairs). One interior lane on each street measured 46.62 → 0.10 mm and 49.20 → 0.62 mm respectively. The native road vertex data stayed identical. The authored pavement gained 266 triangles in its existing draw and 667 compressed bytes in the beta host. The canonical v52 renderer gave the same maximum steps at the 836 paired positions when loaded from the new host.

![Measured change in road height across the width of both streets](town-centre-road-steps.png)

On the Pixel, the original and modified hosts crossed both streets in both directions on the same four throttle inputs. All eight crossings passed at 51.03–51.04 km/h. Both hosts loaded identical renderer and map bytes. A separate local build combined the two new host PRs and both new renderer-source PRs with the tested v54 changes. The handset completed the four town-centre crossings on that combined build with 761 scene renders in 12.8 seconds and zero page, measurement or HTTP errors. The public beta and production have separate release approval.

[Town-centre pavement PR](https://github.com/Ashley-Pettit/3dModels/pull/724) · [Direct ray measurements](town-centre-survey.json) · [Four input schedules](town-centre-inputs.json) · [Matched Pixel results](town-centre-pixel.json) · [Combined local build and Pixel record](local-combined-pixel.json).
