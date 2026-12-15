# NIGHT PATROL — 404 / The Blackwood Files 3.0 RC1
## Release decision
RC8 stays on main. This is a release candidate, NOT GOLD. The release gate is not satisfied by passing CI alone. Developer-led audit, not independent human QA.
## Evidence from 2.9
Exact head 678e19ee56fc96c97a967f4974bcc50bd92755f9, run 49548018331, job 152554385720, artifact 16883700843 (SHA-256 51b3a83ec5e59b15f30f8931d85dbd87e505e984a85a597c7645e4486442dc90). native_web, device_qa, final_qa, visual_compare all success.
- VERIFIED in CI: classic 14-night rules and Act II 16 report paths (mostly fixtures), actual first drive and expanded road crossing, deterministic sector cache, 24 accessible evidence coordinates, 7 interior evidence UI paths (actual station entry), tool actions and actual PNG/JSON downloads, road loop, selected creature encounters, one pocket-space walking route/portal/reload/return, Endless Night two-stage UI and isolated storage, Canvas movement, simulated gamepad and mobile touch, offline.
- Brief software GPU timing (median/p95 ms): low 16.7/33.4, balanced 25.0/33.4, high 33.3/49.9. Not sustained performance; high profile regressed compared with 2.8 p95 33.4. No physical FPS claim.
- Reviewed 12 actual screenshot thumbnails from artifact: road, cabin, station, perception, Titan, Other Side, Endless, UMBRAL facade, wet road, title and two mobile orientations. Improved readable atmosphere and sign/window detail, but buildings are still mostly simple boxes, interior surfaces repetitive, Titan mostly dark silhouette, Other Side sparse, and HUD crowded. Mobile controls occupy much of lower screen; not commercial polish. Screenshots are fixtures, not independent play sessions.
## RC1 changes and gates
Compact objective HUD with expandable detail and accessible clickable map. Automatically show county map for remote Act II goals. Added touch HUD interaction regression. RC1 verification PENDING until exact head CI completes. No merge or public deployment authorized by this audit.
## Required before GOLD
| Gate | State |
|---|---|
| Exact RC1 CI + new HUD tests | PENDING |
| Physical Windows 11 / Linux Mint / Steam Deck | PENDING |
| Physical iOS / Android touch and controller | PENDING |
| 10-minute representative low-profile p95 <=33.3 ms | PENDING (2.9 brief p95 33.4 ms, insufficient) |
| Full human campaign 30 nights and duration | PENDING |
| All 8 beast records, all 3 artifacts, all 18 event types by human | PENDING |
| Independent acceptance, visual and listening review | PENDING |
| Commercial artistic density and HUD mobile playability | PENDING |
| Known critical/high defects | UNKNOWN beyond automated coverage |
## Manual acceptance protocol
Use a clean browser profile and an exported copy of your campaign. Test main campaign from start to finish, never teleport or prefill evidence. Record actual times, blocked paths, input problems, audio, screenshots and save/reload at checkpoints. Explore all three pocket rooms, exercise emergency return and all eight creatures. Play 60 min Endless Night and verify progression does not affect campaign. Capture 10-minute frame intervals in representative towns/forest/realm on physical target devices. For each defect record version, device/browser, steps, expected/actual, severity, evidence, and regression. No result is assumed passed. GOLD requires zero known critical/high defects, all mandatory tests passed, sustained performance targets and accepted visual/audio quality.

## RC1 verification / 3.1 candidate
RC1 exact head 24a8bdd6fc57d424dcdc121eb5edc59fe11e053b passed CI 49550600268 including mobile detail/map touch controls. Short software GPU samples median/p95 low 33.3/50, balanced 33.3/66.7, high 50/66.6 ms. Performance is not accepted. 3.1 introduces original art/materials and a cheaper radial-light approximation; verification pending. No new claims of sustained speed or commercial art quality.

## 3.1 / 3.2
3.1 exact head 9994f26c2a2971ad12f70807026d6e53f5630204 passed CI job 152574193933, run 49553617969. Brief software GPU timing: low {'samples': 68, 'median_ms': 33.3, 'p95_ms': 50}; balanced {'samples': 61, 'median_ms': 33.3, 'p95_ms': 50}; high {'samples': 51, 'median_ms': 33.4, 'p95_ms': 50.1}. 3.2 adds pixel-data checks, eight creature screenshots and bestiary portrait check. Pending exact-head CI and actual visual review, physical tests and human acceptance.

## 3.2 / 3.3
3.2 exact head 1ec95c1d92979de1ad61d9efc493ab7ea26f2610 passed CI 49554811338, including all 64 sprite frame checks and portrait UI. Short software-GPU measurements: low {'samples': 85, 'median_ms': 16.7, 'p95_ms': 33.4}; balanced {'samples': 72, 'median_ms': 33.3, 'p95_ms': 33.4}; high {'samples': 62, 'median_ms': 33.3, 'p95_ms': 50}. 3.3 adds deterministic regional scenery checks and captures; exact-head regression and actual screenshot review pending. No new physical or human acceptance.

## 3.3 / 3.4
3.3 exact head e549db8654daff2ee2d84a0e31161c10ec56d648 passed CI 49561421126. Short software GPU medians/p95: low 16.7/33.4, balanced 33.2/33.4, high 33.3/33.4 ms. 3.4 adds initialized audio graph, spatial gain/pan, reverb and real foot movement regression; pending exact-head CI and listening review. Synthesized sounds are not independently evaluated recordings or professional soundtrack tracks.

## 3.4 / 3.5
3.4 run 49562828743 status at patch: in_progress. 3.5 adds menu gamepad navigation, expanded atlas, inventory and settings UI regression. Pending exact-head CI and physical acceptance. No claim of professional UI or full controller support.

## 3.5 / 3.6
3.4 exact CI 49562828743 and 3.5 exact head 30c26b92f66d922e6d9a31203601da682cddb909 CI 49563553905 successful. 3.5 short software GPU median/p95 ms: low 16.7/33.4, balanced 33.3/33.4, high 33.3/50. 3.6 broad-phase collision grid with unchanged strict narrow phase, aggregate and Canvas box cache, reusable sprite uploads, early alpha discard, paused rendering suppression, rate-limited HUD/weather. Added independent reference collision checks, paused render counter check and 30-second multi-region fixture soak. Exact-head tests pending; no claim of improved FPS, memory leak absence or physical-device performance. Ten-minute physical p95 goal remains pending.
