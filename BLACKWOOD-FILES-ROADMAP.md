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
