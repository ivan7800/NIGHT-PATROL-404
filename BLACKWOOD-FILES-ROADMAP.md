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
