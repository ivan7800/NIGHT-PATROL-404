# NIGHT PATROL — 404 / Definitive Edition
## Release separation
The public baseline is 4.0 RC2 (fa21e1c). Integrity Update 4.0.1 is PR #17. This development branch includes its changes, but is not a public release. Do not merge this draft until all commercial acceptance gates have evidence.
## DEV1 implemented, awaiting exact-head CI
- One-time persisted checkpoint after night 14, final report and conclusion replay; destructive new campaign confirmation; visible storage-write failures; correct act-II backup progress (inherited from integrity branch).
- Seven distinct interior/exterior architectural set-dressing profiles: station, cabin, chapel, ward, house, lab and observatory. Non-solid decoration preserves core collision and evidence coordinates; no claim of new playable rooms.
- Stronger regional sky palette differences and gradual sanity-linked color changes.
- Radio 404 optional director with three distinct measured actions: stationary listening, on-foot heading observation, and controlled-speed signal tracking. Persistent bounded history, decline/timeout, cooldown, separate from mandatory evidence; temporary speed limiter during the third task.
- Compact mobile action layout with expandable service controls, accessible directional labels.
- Browser regression for transition, reset, storage failure, distinct geometry, director fixture paths and actual radio observation, touch layout hit testing. Status: IMPLEMENTED, not verified until CI completes.
## Remaining production gates
| Area | Acceptance evidence | Status |
|---|---|---|
| Art direction | Each region recognizable without labels; before/after real renders, lighting/material consistency, unique recognizable silhouettes; independent art critique | Partial |
| World | Authored roads, curves, elevation/bridges, landmarks, navigation, interiors with distinct layouts; validated traversability and actual exploration | Pending |
| Patrol simulation | Meaningful pursuit, missing-person search, multi-step investigation, testimony contradictions, vehicle problems, surveillance and rescues; gameplay tests instead of only text variants | Partial |
| Cosmic horror | Persistent supernatural consequences, impossible spaces, altered records, temporal/celestial effects; no flashes; test and narrative consistency | Partial |
| Narrative | Recurring characters and persistent relationships, original dialogue, branching consequences, distinct playable endings; complete campaign review | Pending |
| Sound | Original licensed or created recordings, police radio, adaptive soundscape; human listening on speakers/headphones, no clipping | Pending |
| Mobile/accessibility | Physical iOS/Android; mouse, keyboard, controller, Steam Deck; readable HUD, reduced motion, usable action targets | Partial |
| Performance | Defined hardware and browser matrix; 10-minute frame pacing and 2-hour soak; memory trends, save/reload; physical 60 FPS target PC, 30 FPS mobile | Pending |
| Quality and commercial | Zero known critical/high defects; 100% mandatory checks executed and passed; 30-night unassisted playthroughs and measured duration; human external evaluation | Pending |
## Scope
Quality is the priority, not raw quantities. Targets such as 10–15 hours, 40 interiors, 25 entities, 80 incidents and 9.5/10 remain aspirational. No scoring uplift, completed campaign or GOLD certification is claimed without evidence. Keep changes in independent branches and protect main. Do not add a placeholder merely to count it as a feature.

## DEV2 — Living County
DEV1 corrected exact head 0a8f4563d0506761afd5bdd07ffaf1583975930d passed CI run 49605021548 (syntax, native web, device, final and visual suites). DEV2 implements three secondary flat-world routes (~1,661 world metres combined; 288 samples), six discoverable optional observations, 38 decorative geometry elements, atlas markers visible after discovery, persistent records across nights and region-specific tree proportions. Spatial road lookup tested independently against linear lookup at 10,000 points with no discrepancies. All 288 route centres pass existing vehicle collision, and all six observations pass pedestrian collision in extracted actual game geometry. New browser regressions for driving segments and actual observation UI are added but not yet verified. No continuous terrain elevation, bridge simulation, expanded interiors, or commercial 9.5 claim. Full routes remain subject to visual and unassisted playthrough acceptance.

## DEV3 — Patrol Simulation (isolated branch)
Built from exact DEV2 head a0a25203b9491c171a315a09d9ba1bc7d55b54ba while DEV2 CI was queued; no changes to DEV2 or main. Three optional operations: moving non-solid suspect car following with speed limiter, ordered three-clue missing-person search and stopped vehicle recovery with exit/inspect/re-entry. Navigation, time limits, cancellation, bounded persistent history, and end-of-night archival; campaign score untouched. 500 extracted game-logic scenarios passed (100 repetitions of five scenarios); start points, three clues, and 141 pursuit coordinates passed existing collision checks. Browser tests added, not yet passed. No full vehicle AI, combat, general car physics or voice acting claimed. Draft must not merge before DEV2 and DEV3 regressions pass.

## DEV4 — Cosmic Dread (isolated branch)
Stacked on exact DEV3 head cd2bf6eb900244cc54c4b770be0b71fb109baa05; DEV2 and DEV3 CI not verified when development began. Implements three optional reality incidents: consent-based bounded road repeat, two-step contradictory archive with departure and return, and stationary orientation-based observation of a colossal celestial presence. Completed incident IDs persist across shifts; original and contradictory authored records remain distinct in the dossier. Regional sky/fog alterations and existing pixel-art sprites react to active and archived incidents. Cancellation and shift reset clear incomplete investigations; no compulsory movement or modifications to primary campaign score. Syntax and 400 repeated logic scenarios passed in extracted game code; 81 road coordinates and 3 anchors clear under existing collision logic. Browser tests added, not yet verified. No complete procedural building transformation, new creature atlas, or commercial 9.5 claim. Do not merge before stacked candidates and manual acceptance pass.
