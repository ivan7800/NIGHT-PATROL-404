# NIGHT PATROL — 404 · Native Web Edition 0.1 Alpha

Blackwood County, 1987. A new standalone web implementation, not a complete port of the Godot RC3 campaign. Six shifts, three investigations, three endings, first-person movement and vehicle patrol.

Open index.html in a modern browser for local play. Use a static HTTP server for PWA/offline features. No external runtime libraries or inherited Godot models/audio. Procedural geometry, original synthesized sound, adapted investigation premises from the supplied source project. Godot RC3 remains separate; its resource rights are not resolved here.

Controls: WASD, arrows, E vehicle, F inspect, Space brake, Escape pause, mouse-look by clicking the scene. The golden beacon marks the objective.

Pages: Settings > Pages > Source: GitHub Actions. Run NIGHT PATROL Native Web. The workflow tests the actual browser and deploys only after the test job passes. It cannot itself enable Pages if the repository has not configured it.

QA: local Chromium Canvas fallback validated first traversal, exit and entry, campaign logic (position fixtures for turns 2–6), simulated storage resume and no uncaught JS errors. Local WebGL, actual persisted browser storage, offline and public URL not verified due sandbox browser restrictions. GitHub end-to-end test is pending. No GOLD certification.
