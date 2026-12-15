# The Blackwood Files — expansion architecture (2.0 alpha)
Stable baseline: RC8 on main, exact merge a74c22ad406ccd6445631af138eeb5079ffdd943, deployment 49532837155 successful. Expansion lives on its own branch until accepted.
## Implemented candidate
- 2048 × 2048 world units; playable bound +/-1020. 16 × 16 sectors of 128 units. Up to 9 active, LRU cache up to 36. Deterministic forest generation; five north/south and five east/west road corridors; central 320-unit area remains original.
- Sector vertex buffer rebuilt only when crossing sector boundary; same geometry in Canvas. No network resources. District label, overview map and persistent district visit log. Nine named geographic anchors; not nine completed levels.
- Existing saves remain readable. Expansion saves outside classic bounds will not load in RC8. Keep/export separate saves when testing.
## Next phases
2.1 hand-authored roads, towns, 9 surface districts; 2.2 station and interiors; 2.3 investigation equipment; 2.4 sanity/reality; 2.5 cosmic entities; 2.6 new narrative; 2.7 impossible dimensions; 2.8 dynamic patrol; 2.9 art/audio; 3.0 acceptance.
Goals, not implemented: 30 nights, 27+ main cases, 60+ side missions, 100+ evidence, 40+ interiors, 25+ entities, 80+ events, 10–15 h target. The Other Side is a separate future dimension, not a surface anchor.
## Acceptance
Current automated tests plus actual drive across sectors, regeneration and cache limits. Full exploration, visual/manual device testing, completed districts and expanded content pending. Do not merge this foundational alpha to main.

## 2.1 Forgotten County candidate
12 authored exterior sites across eight peripheral districts; 24 distinct field observations, 12 optional reports, atlas guidance, site geometry and collision, forest clearings and anomaly sprites. Sites are streamed with sector data. Expansion uses separate localStorage key from RC8; import an exported compatible classic backup manually. CI 49535234775 failed at dependency installation (Microsoft feed 403); remove only unused Microsoft feed from CI setup and rerun. No claim of passing 2.0/2.1 yet. Interiors, new main campaign and bespoke entity art pending.

## 2.2 Behind Closed Doors candidate
Seven single-floor walk-in rooms: police station plus cabin, chapel, hospital, house, UMBRAL post and observatory. Shared collision and streamed geometry, open doorways, central aisles, original signs, interior clues and journal persistence. Station offers atlas and link board access. Rain is hidden and audio changes in interiors. No underground mine or multi-floor hospital yet. Test actual station entry plus six controlled evidence positions; acceptance pending.

## 2.3 Field Equipment candidate
Five selectable tools: render-integrated flashlight and binocular zoom; framed line-of-sight camera with immediate PNG download and persistent metadata; three-second stationary fictional signal recording; EMF direction/intensity; evidence inventory. No microphone/camera hardware access, no persisted image or recorded audio media. Keyboard I/U, pause menu access on touch. Corrected grove evidence placement after 2.1 collision assertion failed; preserve regression. Full equipment acceptance pending.

## 2.4 The Fractured Mind candidate
Exposure-based 0–100 sanity, three persistent perception events, two original sprites, gentle optional visual interference and audio changes; no forced controls or death. Station recovery and passive recovery; 15-point recovery between nights. Optional Route 404 loop repeats a marked road segment once, with cancellation and automatic exit on leaving. Regression covers threshold/pause/recovery and actual two-pass loop from controlled approach. Fixed incorrect escaped PNG byte literal in test after 2.3 run 49541609193 reached the actual download; all earlier district/interior checks passed. Full acceptance pending. More complex geometry/time changes and bespoke entities deferred.

## 2.5 Beyond Human Understanding candidate
Eight authored entities, 16 original pixel sprite frames, local behavior and persistent bestiary. Camera, recorder, EMF, binocular and stationary observation conditions; amphibian light response and seam entity approaches when unobserved, bounded motion and collision checks. No global creature AI, combat, damage or guaranteed sightings. 2.4 exact head ae40295a1d05d8ccd2688655dbd1b75b4f8ec4d passed all CI (49542836036), median 33.3ms across profiles in brief software GPU samples, slower than classic. New regression pending; 3/8 new entity record paths not exercised by dedicated UI test. Full visual and physical acceptance pending.

## 2.6 Blackwood Conspiracy candidate
Sixteen optional sequel nights, 30 nights total. Separate index, evidence gates and report choices preserve the classic mission schema. Existing locations, tools and creatures are reused; three ending rules, journal and saved progression. CI 49544003074 failed on transient EMF feedback, changed to persistent HUD and immediate radio update; bestiary tests still pending. Full 16-night UI regression uses controlled positions/evidence fixtures, not a human playthrough. Campaign duration unmeasured.

## 2.7 The Other Side candidate
Three linked pocket spaces, three surface gates, separate geometry/render/collision, three artifacts, original four sprite cells, return to saved surface position and pause escape. No surface mission/traffic simulation in pockets; save migration and import position checks. Local walking and portal/reload/return test. 2.6 CI was still running when this work began; do not claim passed. No fully non-Euclidean renderer or complex underground campaign yet.

## 2.8 Endless Night candidate
Independent mode/save, eighteen authored incident templates and seventy candidate roadside positions, deterministic shuffled deck without repeat within a cycle, one active incident with two inspection points, radio guidance, sprites, verified/reserve/discard decisions and bounded last-60 journal. Locations filtered for collision accessibility. Recombination is not 80 unique authored stories. Prior 2.6 CI 49545297771 passed; 2.7 was still running. No human replayability or sustained performance certification. New tests exercise real UI with position fixtures, persistence and classic isolation.

## 2.9 Cinematic Nightmare candidate
Fragment-level local lights in WebGL (Canvas approximation remains), halos at fixture height, road-local reflections, authored district lamps/windows, two additional tree sprites, frustum filtering of foliage and distant classic scene exclusion, alternate realm sky/fog and three original synthesized sound profiles, low profile weather density and title styling. 2.8 exact head 6072287522b56d27696fe977b4467b0546842110 CI 49546418272 passed; 16.7/16.7/33.2 ms median short CI samples (low/balanced/high); p95 33.4ms. New visual/performance regression pending; no claim of commercial art, physical FPS or fully detailed environments.

## 3.0 RC1 acceptance
2.9 exact head CI 49548018331 successful. Visual evidence reviewed; commercial art and mobile layout gaps remain. RC1 compact HUD and map fixes plus acceptance record QA-BLACKWOOD-3.0.md. RC1 CI pending; RC8 remains public. No GOLD declaration.

## 3.1 Artistic Overhaul A
RC1 automated regression passed (49550600268). New candidate: 141 atlas cells, distinct interior materials and room-specific panels, roof and trim geometry, Other Side stone arches and glyphs; no new gameplay or collision. Lighting cost reduction is a hypothesis pending measurements. Full physical/human acceptance remains pending.

## 3.2 Creatures of the Void
3.1 automated regression passed. Redesigned all eight bestiary sprites, 64 baked animation phases, 189 total atlas cells. Distinct speeds, reduced-motion frame selection, Titan fog and observed-creature gallery. No new mechanics or save format changes. Acceptance pending.

## 3.3 The Living Darkness
3.2 regression passed. Nine regional visual profiles, ground materials, varied forests and verge detail, Coldwater water, distant mountains, density-based fog. 202 atlas cells. Scenery uses bounded streaming, no collision changes. No traversable terrain elevation added. Validation pending.

## 3.4 The Sound of Madness
3.3 CI passed. 9 regional sound profiles, 8 differentiated creature signatures, 7 footstep surfaces, speed-dependent engine and tire noise, stereo attenuation and bounded reverb. Existing audio toggles preserved. Validation pending, no external audio or new game mechanics.

## 3.5 Premium Experience
Operational atlas, six category inventory, immediate captured image preview, service settings, touch shortcuts and D-pad menu focus/confirmation. No campaign or save schema change. Regression and visual acceptance pending.

## 3.6 Performance & Stability
3.4 and 3.5 CI passed. 3.6 optimizes collision broad phase, active sector aggregation, Canvas geometry conversion, WebGL upload buffer, fragment alpha test, HUD/weather update rate and paused rendering. Adds reference equivalence and 30-second multi-region soak. No gameplay or save format change. Validation pending. 4.0 acceptance remains gated.

## 4.0 RC1 — Final Acceptance
Candidate prepared, expanded fixture coverage and isolated local preview package after CI passes. 3.5 artifact reviewed; 3.6 and RC1 exact-head validation pending. Physical, human and commercial acceptance remains blocked. RC8 stays published.
