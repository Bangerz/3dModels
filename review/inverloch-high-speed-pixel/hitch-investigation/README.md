# What stopped the boosted Cuttriss frame

The corrected v54 host, renderer, town map and native 176.4-second input schedule were pinned to the earlier Pixel 7 release test. The ute runs through two bends, a fence scrape, a moving car and a square impact on each of 14 laps. The release run recorded a 146.7 ms scene interval on the eighth boosted bend. A short CPU profile on the same phone captured a 134.7 ms interval in that phase, with **116.6 ms sampled in V8’s garbage collector**. The long browser task lasted 131 ms. No timed vehicle collision, terrain update or texture upload exceeded its reporting threshold during that interval.

The JavaScript heap went from 632.7 MB shortly before that bend to 122.9 MB after it. The CPU profiler itself caused a separate 604.9 ms disturbance as it started on lap seven. That frame is kept in the raw summary and excluded from comparisons of uninstrumented game performance. The original v54 run had one frame over 50 ms. [Frame attribution, sample alignment and timed methods](profile.json) · [Matched drive summaries, temperature endpoints and build hashes](drives.json).

## Moving the pause to another street

On three earlier natural drives the long frame began 102.57–102.73 seconds after the page requested its version. Starting the inputs nine seconds later put the pause on the seventh lap’s A’Beckett fence scrape, 102.73 seconds after that same marker. Chrome identified a major, memory-reducing collection on the page’s main thread. It reclaimed 534 MB of JavaScript objects, including 191.3 MiB in packed double-array storage and 188.3 MiB in other array element storage. The object-type totals cannot identify which code allocated them.

Requesting the detailed GC inventory added 1,595 ms inside that collection and caused one of the 70 input checks to miss its held-input sample. This run establishes where and when the collection occurred. Its frame length is unsuitable for estimating what a player experiences. [Aligned page ages, trace events, object sizes and incomplete input check](shifted-start-gc.json).

In a short ordinary-driving check on the original build, the ute waited at Cuttriss and then travelled 90.6 metres under one accelerator hold across the usual collection time. The largest browser animation-frame gap was 22.2 ms over 9,194 callbacks. This check used normal traffic, a single starting position and a lightweight callback counter. Its much lighter driving workload helps bound how broadly the sustained-drive result applies. [Native throttle excursion and browser-frame measurement](ordinary-throttle.json).

The original also ran the full 176.4-second schedule with detailed benchmark logging removed. This version used a preallocated array of scene timestamps, recorded only end-of-case input counts and displacement, and fetched the data after driving. All 70 cases received their inputs and moved more than 8 m. The 10,437 rendered frames included a 200.9 ms interval beginning 102.95 seconds after the version request. The long pause therefore reproduces during sustained driving without continuous benchmark telemetry. This later run began at an estimated surface temperature of 41.66 °C. [Lightweight recorder results](sparse-sustained.json).

## Road construction

In a separate allocation-sampling run, the Pixel reported roughly 2.4 GiB of cumulative JavaScript allocation through startup. Opening the startup allocation report coincided with an early heap drop from 574 to 108 MiB. That profiling run subsequently had a worst frame of 41.1 ms. It is diagnostic and does not establish a game performance improvement. [Allocation measurements](heap.json).

Skipping unnecessary cuts of wholly separated or intact road polygons reduced cumulative allocation during road construction on the laptop. Medium fell from 1,453 to 1,035 MiB and High from 1,446 to 1,036 MiB. Both builds emitted identical road positions, normals, colours, markings, pavement bounds and route paths. In the first unprofiled Pixel drive after that change, the boosted frame still reached **131.0 ms**. [Road-build measurements and geometry fingerprints](road-build.json) · [Road clipping change](https://github.com/Ashley-Pettit/ai-forge/pull/72).

## The boost gauge during sustained driving

The boost gauge draws two hairlines and 48 translucent tick marks around the ute. Giving these flat surfaces a single drawing pass dropped main-view shader-parameter checks from 83.8 to 20.4 per frame in the desktop Cuttriss bend. The 16,789 repeated gauge material-version changes disappeared. Shadow checks held at 22 per frame. Four 1280 × 720 captures from the front, back and two grazing angles produced identical pixels. [Counters, build hashes and four pixel comparisons](ring-desktop.json) · [Gauge change](https://github.com/Ashley-Pettit/3dModels/pull/728) · [Renderer change](https://github.com/Ashley-Pettit/ai-forge/pull/74).

| Gauge view | Original | Single pass |
|---|---|---|
| From above | [Image](ring-front-before.png) | [Image](ring-front-after.png) |
| Shallow angle from below | [Image](ring-back-grazing-before.png) | [Image](ring-back-grazing-after.png) |

The new gauge and original each completed all 70 inputs on the physical Pixel. Median draw calls fell from 207 to 170. On this pair the 99th-percentile interval fell from 24.2 to 23.9 ms, while the worst interval rose from 123.7 to 135.3 ms. The candidate ran first and started 2.52 °C cooler at the surface. Both runs reached Android thermal status 1. These measurements anchor the rendering savings and leave the large pause open.

On two separate allocation-profiled Pixel drives, estimated JavaScript allocation traffic after startup fell from **35.0 to 24.0 MiB/s** (31%). Of the 1,941 MiB reduction over 176.4 seconds, 1,903 MiB came from main-pass shader selection and its cache keys. Shadow-pass and unrelated allocations changed by less than 3% each. This is memory allocated across the whole drive. The phone reuses that memory as the garbage collector runs. [Matched allocation profiles by stage and call stack](ring-allocations.json).

## Temporary storage for roads and buildings

Mesh construction previously grew JavaScript arrays for positions, normals, colours and glow, then copied them to GPU-ready buffers. Bounded chunks retain full position precision for height-based colour gradients. The desktop town build emitted identical geometry on both quality settings, including indices, all vertex attributes and bounds. Three timed builds per tier gave these medians. A separate allocation-sampling build measured cumulative allocations, including objects later collected. [Construction times, sampled allocations and geometry fingerprints](mesh-construction.json).

| Native road and building construction | Original | Bounded mesh buffers |
|---|---:|---:|
| Medium median time | 888 ms | 762 ms |
| High median time | 804 ms | 707 ms |
| Medium estimated allocations | 2,029 MiB | 1,402 MiB |
| High estimated allocations | 2,011 MiB | 1,405 MiB |

On the Pixel the standalone mesh-buffer change reduced the worst scene interval from 123.7 to 66.7 ms. Both maxima occurred at 534 × 985. The candidate started 1.56 °C warmer at the surface. At 147 seconds it switched to 411 × 758 and its full-drive p99 was 27.7 ms, versus 24.2 ms original. [Mesh buffer PR](https://github.com/Ashley-Pettit/ai-forge/pull/75).

A separate run with the bounded buffers captured the collector from seconds 70–122 and passed all 70 input cases. Its longest major collection lasted 34.3 ms within a 58.0 ms scene frame. It went from 209.3 to 114.2 MB of objects. This trace omitted the expensive object-type census. Chrome classified the collection differently from the original delayed-start memory-reducing collection, so their durations cannot be compared directly. [Collector events and frame alignment](mesh-gc-trace.json).

## Combined Pixel comparison

The combined build contains the three independent changes to road clipping, mesh buffers and the boost gauge. Each standalone source patch rebuilt its measured private overlay before the combination was built. Both the original and combined runs completed all 70 native-control cases at 534 × 985 throughout. Both reached Android thermal status 1. The combined renderer and host together cost 467 additional gzip bytes on this private build. [Combined build fingerprints](combined-build.json) · [Download comparison](payloads.json) · [Exact input schedule](inputs.json).

| Physical Pixel 7, Medium at 60 fps | Original v54 | Three changes together |
|---|---:|---:|
| Worst frame on the eighth boosted Cuttriss bend | 123.7 ms | 24.2 ms |
| Peak speed on that bend | 165.9 km/h | 166.1 km/h |
| Worst frame anywhere in 176.4 s | 123.7 ms | 58.4 ms |
| Overall p95 / p99 | 22.7 / 24.2 ms | 23.1 / 25.1 ms |
| Scene frames per second | 59.86 | 59.80 |
| Median draw calls per frame | 207 | 170 |
| Surface temperature at start and finish | 39.59 → 40.57 °C | 40.87 → 41.44 °C |
| Battery temperature at start and finish | 33.9 → 35.0 °C | 36.7 → 36.9 °C |

The combined build’s 58.4 ms interval occurred on the fifth A’Beckett fence scrape. The largest interval starting 98–108 seconds after the version request was 30.0 ms. The combined build started 1.28 °C warmer at the surface, and the two full-drive p99 values differ by 0.9 ms. This is one matched unprofiled pair. [Per-case result and measured frame windows](drives.json) · [Frame and temperature samples](frames-and-temperature.json.gz).

![Frame intervals and surface temperature across the original and candidate drives](warm-comparison.svg)

## Western A’Beckett on a fresh visit

Two matched desktop visits identified five shader programs that first linked while steering towards the junction. Preparing them in advance on supported hardware reduced the worst frame from 98.5 to 17.8 ms and from 99.8 to 17.7 ms. Startup timing changed in opposite directions across those pairs.

The Pixel 7 had shadows enabled on Medium but lacked parallel shader compilation. It followed its usual rendering path. Its worst unprofiled frames were 30.8 and 32.3 ms before, and 32.3 and 33.1 ms after. Both profiled passes linked five programs while driving. The same throttle input was released after 1.15 s, with 1.10 s more coast time than the 1.75 s desktop fixture to retain the entire crossing on a slow visit. These visits did not reproduce the earlier 407.8 ms handset interval. [Handset measurements and graphics capabilities](western-abeckett-pixel.json) · [Guest color shader change](https://github.com/Ashley-Pettit/ai-forge/pull/73).

On two desktop visits with the same throttle inputs, the cold and settled approaches showed continuous asphalt where the road was visible. A nearby vehicle briefly obscured most of the pavement at the earlier hitch location, about 15.4 m before the join. The longest gaps between captured approach images were 66.8 and 83.4 ms. Those gaps and the occlusion leave the reported intermittent flash open. Both cameras saw the entire join at 55 km/h. [Synchronized video](western-abeckett-motion.mp4) · [Obstructed approach](western-abeckett-hitch-still.png) · [Exposed crossing](western-abeckett-crossing-still.png) · [Input and position timeline](western-abeckett-motion-timeline.json.gz).

### Chase view after GPS car entry

The chase camera crossed the measured bounds of a parked car at latitude −38.6336039, longitude 145.7252424 during the western approach. The original car-entry code carried the yaw and pitch from the player’s walking view to a distant vehicle. When the host starts a distant Inverloch entry in the standard chase view, the three sampled camera overlaps on the original throttle path fall to zero. An already-aligned camera matched within 0.21 mm over 41 positions. [Matched native-control video](chase-camera/western-abeckett-camera-comparison.mp4) · [Matched approach still](chase-camera/western-abeckett-camera-still.png) · [Motion and position data](chase-camera/western-abeckett-camera-timeline.json.gz).

A separate check used the same car selection and seating calls as the GPS address picker. The standing spot was seven metres from the original parked car. The target car and the neighbouring obstruction remained in their original bays. In both desktop Chrome and on the physical Pixel 7, the original camera was inside the neighbouring car on **12 of 12** sampled frames. The corrected beta host had **zero of 12** overlaps on both devices. The two hosts loaded identical renderer and map bytes. This identifies the dark car-body intrusion in these captures. The underlying intermittent pavement-flash report remains open. [GPS positions, build hashes and camera samples](chase-camera/gps-entry.json) · [Original GPS view](chase-camera/gps-original.png) · [Corrected GPS view](chase-camera/gps-candidate.png) · [Beta camera PR](https://github.com/Ashley-Pettit/3dModels/pull/734).
