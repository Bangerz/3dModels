# What stopped the boosted Cuttriss frame

The corrected v54 host, renderer, town map and native 176.4-second input schedule were pinned to the earlier Pixel 7 release test. The ute runs through two bends, a fence scrape, a moving car and a square impact on each of 14 laps. The release run recorded a 146.7 ms scene interval on the eighth boosted bend. A short CPU profile on the same phone captured a 134.7 ms interval in that phase, with **116.6 ms sampled in V8’s garbage collector**. The long browser task lasted 131 ms. No timed vehicle collision, terrain update or texture upload exceeded its reporting threshold during that interval.

The JavaScript heap went from 632.7 MB shortly before that bend to 122.9 MB after it. The CPU profiler itself caused a separate 604.9 ms disturbance as it started on lap seven. That frame is kept in the raw summary and excluded from comparisons of uninstrumented game performance. The original v54 run had one frame over 50 ms. [Frame attribution, sample alignment and timed methods](profile.json) · [Matched drive summaries, temperature endpoints and build hashes](drives.json).

## Moving the pause to another street

On three earlier natural drives the long frame began 102.57–102.73 seconds after the page requested its version. Starting the inputs nine seconds later put the pause on the seventh lap’s A’Beckett fence scrape, 102.73 seconds after that same marker. Chrome identified a major, memory-reducing collection on the page’s main thread. It reclaimed 534 MB of JavaScript objects, including 191.3 MiB in packed double-array storage and 188.3 MiB in other array element storage. The object-type totals cannot identify which code allocated them.

Requesting the detailed GC inventory added 1,595 ms inside that collection and caused one of the 70 input checks to miss its held-input sample. This run establishes where and when the collection occurred. Its frame length is unsuitable for estimating what a player experiences. [Aligned page ages, trace events, object sizes and incomplete input check](shifted-start-gc.json).

## Road construction

In a separate allocation-sampling run, the Pixel reported roughly 2.4 GiB of cumulative JavaScript allocation through startup. Opening the startup allocation report coincided with an early heap drop from 574 to 108 MiB. That profiling run subsequently had a worst frame of 41.1 ms. It is diagnostic and does not establish a game performance improvement. [Allocation measurements](heap.json).

Skipping unnecessary cuts of wholly separated or intact road polygons reduced cumulative allocation during road construction on the laptop. Medium fell from 1,453 to 1,035 MiB and High from 1,446 to 1,036 MiB. Both builds emitted identical road positions, normals, colours, markings, pavement bounds and route paths. In the first unprofiled Pixel drive after that change, the boosted frame still reached **131.0 ms**. [Road-build measurements and geometry fingerprints](road-build.json) · [Road clipping change](https://github.com/Ashley-Pettit/ai-forge/pull/72).

## The boost gauge during sustained driving

The boost gauge draws two hairlines and 48 translucent tick marks around the ute. Giving these flat surfaces a single drawing pass dropped main-view shader-parameter checks from 83.8 to 20.4 per frame in the desktop Cuttriss bend. The 16,789 repeated gauge material-version changes disappeared. Shadow checks held at 22 per frame. Four 1280 × 720 captures from the front, back and two grazing angles produced identical pixels. [Counters, build hashes and four pixel comparisons](ring-desktop.json) · [Gauge change](https://github.com/Ashley-Pettit/3dModels/pull/728) · [Renderer change](https://github.com/Ashley-Pettit/ai-forge/pull/74).

## Western A’Beckett on a fresh visit

Two matched desktop visits identified five shader programs that first linked while steering towards the junction. Preparing them in advance on supported hardware reduced the worst frame from 98.5 to 17.8 ms and from 99.8 to 17.7 ms. Startup timing changed in opposite directions across those pairs.

The Pixel 7 had shadows enabled on Medium but lacked parallel shader compilation. It followed its usual rendering path. Its worst unprofiled frames were 30.8 and 32.3 ms before, and 32.3 and 33.1 ms after. Both profiled passes linked five programs while driving. The same throttle input was released after 1.15 s, with 1.10 s more coast time than the 1.75 s desktop fixture to retain the entire crossing on a slow visit. These visits did not reproduce the earlier 407.8 ms handset interval. [Handset measurements and graphics capabilities](western-abeckett-pixel.json) · [Guest color shader change](https://github.com/Ashley-Pettit/ai-forge/pull/73).

On two desktop visits with the same throttle inputs, the cold and settled approaches showed continuous asphalt where the road was visible. A nearby vehicle briefly obscured most of the pavement at the earlier hitch location, about 15.4 m before the join. The longest gaps between captured approach images were 66.8 and 83.4 ms. Those gaps and the occlusion leave the reported intermittent flash open. Both cameras saw the entire join at 55 km/h. [Synchronized video](western-abeckett-motion.mp4) · [Obstructed approach](western-abeckett-hitch-still.png) · [Exposed crossing](western-abeckett-crossing-still.png) · [Input and position timeline](western-abeckett-motion-timeline.json.gz).
