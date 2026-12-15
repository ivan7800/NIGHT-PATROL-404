# NIGHT PATROL — 404 / 4.0 RC2 local preview
This is a candidate, not GOLD or a public release. Extract the entire archive into a new directory.
- Windows: `py -3 serve-preview.py` (Python 3.9+).
- Linux / Steam Deck desktop: `python3 serve-preview.py`.
- Open http://127.0.0.1:8404/ if the browser does not open. Stop with Ctrl+C. Use --no-browser to avoid launching the browser. The server binds to loopback only, not the LAN.
- The local origin differs from GitHub Pages; saves remain in the local browser profile. Use the existing JSON backup/export/import UI for campaign transfer. Endless Night is separate. Do not overwrite a real save with a test fixture.
- Use Chromium first, then Firefox and the physical device/browser of choice. `?renderer=canvas` forces the fallback. No install or external audio assets required.
- Record findings in the checklist. For performance open DevTools and collect a representative 10-minute frame pacing sample; do not treat the CI fixture soak as physical certification.
- This package is produced only after the automated workflow succeeds. Its BUILD.txt records the exact tested commit and run. It is not a published release and does not change GitHub Pages.

RC2 migrates the original RC8 storage key on the same origin when no newer campaign exists. The original remains intact. Cross-origin transfer still requires JSON export/import.
