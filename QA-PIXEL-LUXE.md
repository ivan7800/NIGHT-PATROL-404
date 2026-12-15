# 0.9F — Release gate (OMEGA-404 v2.1)
Candidate, not GOLD. No test is marked PASS until its actual run succeeds.
| Gate | Evidence / criterion | State at commit |
|---|---|---|
| Campaign | Existing native_web regression: all 14 decisions, five ending rules, first real route | Pending on current head |
| Save | Resume, legacy migration, malformed log rejection, free/tutorial isolation | Pending |
| Offline | Real HTTP Chromium service-worker reload | Pending |
| Renderer | WebGL plus explicit Canvas fallback start and movement | Pending |
| Mobile | Emulated 390x844 and 844x390, hit-test and actual touch movement | Pending |
| Gamepad | Injected axes/buttons through real frame loop | Pending |
| Performance | Raw median/p95 frame intervals per profile; no physical FPS certification | Pending |
| Art | Matched screenshots, manual acceptance | Pending |
| Physical devices | Windows/Linux browsers, iOS/Android, Steam Deck, Xbox controller | Not executed |
| Commercial scope | 14 nights, 7 cases, 6 rooms; not original Godot parity | Partial |
| Loading/case portraits | Dedicated cinematic loader and illustrated dossier portraits | Not implemented |
Target for physical baseline: sustained 30 FPS (p95 frame interval <=33.3ms) in low profile over 10-minute representative patrol, no freezes, input loss, crashes or save corruption. CI timings are diagnostic only. GOLD requires zero known critical/high issues and all mandatory gates verified, including physical play and manual art review. A passing CI build may be considered for public beta, not GOLD.
