# 4.0 RC1 — acceptance record (OMEGA-404 v2.1)
Decision: release candidate for testing only. Main RC8 remains protected. No GOLD or public deployment. 3.6 exact head 7a86472bdcb439d279c5efd88b3ac1fa07aa79d7, run 49567344058, was still executing final_qa at last inspection. RC1 starts a fresh exact-head regression including preview packaging.
## Verified baseline
3.5 head 30c26b92f66d922e6d9a31203601da682cddb909, run 49563553905, artifact 16892282871. SHA256 82dadd752456d3c05d373caee3053a92a571c1c44652cbec2e76e33dd679e742 independently matched downloaded ZIP. 19 final_qa checks and 6 device_qa checks PASS; native_web and visual_compare completed. Automated scenarios include actual driving, UI interactions, downloads and controlled positions/evidence fixtures. Brief software GPU median/p95 ms: low 16.7/33.4, balanced 33.3/33.4, high 33.3/50.
Reviewed 15 real capture thumbnails: title, station facade/interior, chapel interior, realm ruins, watcher/Titan, bestiary, Ashwood/Mountains, atlas, inventory, two mobile orientations, Canvas. Improved material identity, silhouettes and interface, but sparse facades and interiors, billboard skyline rather than traversable mountain terrain, low-detail creature appearance in-world, lengthy scrollable dossiers and crowded mobile landscape controls. No professional commercial art acceptance. No human listening or full playthrough.
## Candidate coverage additions
Remaining four creature documentation paths, all three artifacts via real gateway and portal buttons, all three sequel ending rules, all eighteen event templates through two report steps. Position fixtures explicitly used. Preview artifact only after CI passes; local loopback server and checklist, no external dependencies besides Python. Neither automated coverage nor a preview is a substitute for human QA.
## Release gates
| Gate | State |
|---|---|
| 3.5 exact CI | VERIFIED |
| 3.6 exact CI / 30-second soak | PENDING at inspection |
| 4.0 RC1 exact CI and preview artifact | PENDING |
| Physical W11 / Linux Mint / Steam Deck / iOS / Android | PENDING |
| Full 30-night human campaign and measured duration | PENDING |
| All eight entities, three artifacts, eighteen incident templates human run | PENDING |
| Sustained ten-minute low-profile p95 <=33.3 ms | PENDING |
| Independent visual, audio and usability acceptance | PENDING |
| No known critical/high defects | UNKNOWN beyond automated coverage |
## Release procedure
Confirm exact candidate head and successful tests. Download the preview artifact and use the local checklist; record observed failures with device/build/evidence. Fix critical/high defects, rerun regression, obtain explicit acceptance before merging. Verify the main deployment exact SHA and actual Pages URL. Preserve RC8 until approval; use revert to roll back if deployment fails. Never mark unexecuted tests passed. Target duration 10–15 hours, 40 interiors, 25 entities, 80 unique incidents and commercial 9.5 quality are not demonstrated: current authored scope is 30 nights, 13 interiors, eight new bestiary entities, 18 recurring incident templates and three linked pocket spaces. No new gameplay or art claimed for RC1.

## RC2 — Final Release Fix (2026-12-15)
RC1 automated run 49568413961 and 3.6 run 49567344058 completed successfully. Independent follow-up identified the RC8 storage-key incompatibility and the completed-story recovery path skipping normalization. RC2 implements one-time same-origin migration while retaining the legacy record, validates sequel metadata, normalizes incomplete archive fields, and scopes service-worker cache lookup and cleanup. Obstructed legacy positions recover at the station spawn; progress and the original record remain preserved. New browser regression covers legacy-key migration, no resurrection, ending recovery, malformed story rejection, and actual PWA activation with unrelated cache preservation.
Status: IMPLEMENTED; exact RC2 CI and physical/manual acceptance PENDING. No merge or GOLD approval. The previous gates remain in force.
