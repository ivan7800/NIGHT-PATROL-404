# NIGHT PATROL — 404 · Registro de cambios

## Blackwood 6.2 — Retrovisor
- Proyección trasera pixelada a 192 × 64 de carretera, árboles, edificios y tráfico, con actualización limitada a 8 Hz.
- Retrovisor adaptativo junto al mapa en pantallas estrechas y táctiles; silueta del segundo vehículo más legible y aproximación de 24 a 7 metros.
- Conserva las exclusiones de seguridad y desaparición al girar. Pruebas de lógica y de navegador específicas; aceptación PENDIENTE.

## Blackwood 6.1 — Dread Update (rama independiente)
- Señales tempranas de radio, presencias periféricas, luces en el retrovisor, golpes en la comisaría y carteles que se repiten.
- Envolventes graduales, subtítulos, periodos de descanso, exclusiones y registro no contrastado persistente.
- Sin cambios de mapa, física, puntuación ni rutas. Validación de publicación PENDIENTE.

## Beyond the Blackwood 6.0 — pulido de juego
- Anatomía expresiva en 64 fotogramas del bestiario; mayor legibilidad del eco EMF.
- 290 detalles ambientales en once interiores, sin nuevos obstáculos.
- Conducción progresiva, inversión de marcha tras detenerse e inercia por superficie.
- Silencios y cuatro subtítulos vinculados al director; nuevas pruebas de regresión.
- Aceptación y publicación PENDIENTES.

## Beyond the Blackwood 6.0 — acabado atmosférico
- Arquitectura imposible elevada y perfiles de color diferenciados en las tres dimensiones.
- Niebla regional localizada, luces próximas acotadas y remates de cuatro fachadas.
- Pruebas de lógica y capturas WebGL/Canvas; aceptación PENDIENTE.

## Beyond the Blackwood 6.0 — Ecos vinculados
- Cuatro manifestaciones secundarias adicionales vinculadas a expedientes e investigaciones.
- Observación con oscuridad, grabadora, detector EMF y percepción en dos fases; guía, archivo y epílogo.
- Composiciones de sprites, efectos acústicos y subtítulos; salida voluntaria sin penalización.
- Ajuste de baliza y figura en vigilancia; pruebas nuevas. Publicación PENDIENTE.


## Beyond the Blackwood 6.0 — diligencias policiales
- Dos operaciones de reconstrucción y vigilancia, con medición orientada, contraste, resultado y persistencia.
- Conexiones opcionales a los expedientes de realidad y epílogos; guía en el atlas y audio adaptativo.
- Diferenciación del motivo de la primera cámara del Otro Lado, orientación lateral y pruebas nuevas.
- Publicación en main PENDIENTE.


## Beyond the Blackwood 6.0 — El Otro Lado (rama de desarrollo)
- Tres cámaras laterales diferenciadas, contrastes instrumentales opcionales, archivo y epílogo.
- Recuperación de partidas antiguas dentro de nuevas paredes, conservación entre turnos, modulación acústica y subtítulos.
- Ampliación de la regresión de campaña de nueve a once interiores; nuevas pruebas de estudios y rutas de colisión.
- Publicación en main no autorizada para esta candidata; aceptación PENDIENTE.


## Beyond the Blackwood 6.0 — enclaves y habitantes (rama de desarrollo)
- Dos edificios transitables con habitaciones conectadas y dos investigaciones de realidad opcionales.
- Seis habitantes con desplazamientos acotados, consecuencias visitables en otra noche y archivo persistente.
- Recuperación de posiciones antiguas que colisionen con las estructuras nuevas; revisión de caché PWA.
- Nuevas pruebas de lógica, colisión y navegador; aceptación y publicación PENDIENTE.


## 5.0 Definitive Edition · Release Candidate · 16 de diciembre de 2026

### Mundo, luz y sonido

- Nueva portada procedural y láminas de los ocho cierres. El atlas pasa de 236 a 254 celdas. Las nueve regiones reciben perfiles de horizonte y referencias en los márgenes de las carreteras.
- Ajustes de brillo y reducción de movimiento y destellos. Tormenta distante, alumbrado local y nueva presentación de la cabina. El perfil de ahorro limita el repintado del mundo sin limitar la entrada al mismo ritmo.
- Mezcla independiente de música, ambiente, patrulla y señales con control de ganancia. Señal orientable en la búsqueda de Elsie y respuesta sonora de las entidades.

### Investigación

- Acceso a la cripta y al taller. Dos dependencias del observatorio se suman a las seis salas de DEV10. Habitación 12, llave y albarán permiten reconstruir una desaparición.
- Cintas personales para las treinta noches, recuerdos ligados a decisiones y tres cotejos de Papel carbón. La noche 29 admite pruebas de interiores recuperables si se omitieron sucesos temporales.
- Director con cuatro escenas, pausas, historial acotado y exclusiones cerca de refugios e investigaciones. Ocho criaturas con reacciones propias y cuatro ecos revisados.
- Cuarta operación especial con localización por radio, rescate y escolta. Ajustes de giro, frenada y adherencia según el firme y la lluvia.

### Integridad y pruebas

- Migración local de coordenadas afectadas por tabiques y muros ampliados. Ajuste del panel táctil y de la navegación con mando. Iconos de instalación y caché PWA renovados.
- Validación separada en GitHub Actions, incluidas rutas de colisión, recuperación, pruebas de actualización desde ediciones anteriores, comprobación de desenlaces y recorridos con controles. Los resultados y límites se documentan en DEFINITIVE-EDITION.md.

## Historial anterior


## 0.2 Alpha — Atmosphere (candidate)
- Procedural road-edge markings and roadside details in WebGL and Canvas.
- Restyled patrol dashboard with a real-time digital speedometer.
- Switchable slow police-light wash and rain; reduced-motion support.
- New browser assertions for the controls and speedometer.
- Pull request QA isolated from Pages deployment.
- No new campaign content or inherited assets. Not GOLD.

## 0.3 Alpha — Witnesses (candidate)
- Six named witness encounters, one per shift; optional, not part of evidence score.
- Visible procedural NPC, blue map marker and distance; accessible G and J buttons.
- Persistent witness log across shifts and reloads, compatible with previous saves.
- Automated conversation, journal and persistence regression. No indoor exploration or full AI routines yet.

## 0.4 Alpha — Open Doors (candidate)
- Six walk-in procedural rooms sharing geometry and collision definitions in WebGL/Canvas.
- Illuminated entrances, basic furniture, contextual H inspection and six optional narrative notes.
- Rain overlay hidden indoors; notes persist in existing journal across shifts and reloads.
- Browser tests for six doorway collision rules, actual first-room entry/exit, inspection and persistence. No advanced NPC routines yet.

## 0.5 Alpha — Signals Beyond (candidate)
- Six distinct procedural cosmic anomalies along patrol routes, proximity triggers and persistent exposure (0–96).
- Optional R documentation and journal; encounters never block existing campaign progression or move the player.
- Peripheral visual distortion without flashing/camera shake; reduced-motion support.
- Browser tests for first road trigger, documentation, repeated interactions, persistence, reset and accessible placement. No advanced creature AI, audio overhaul or fourteen-night campaign yet.

## 0.6 Alpha — The Fourteen Nights (candidate)
- Eight newly authored web shifts extend the original six to fourteen; seven connected cases, fourteen witnesses and fourteen anomalies.
- Five outcome conditions based on preserved evidence and anomaly records; prior case context in late investigations.
- Preserves legacy active saves; existing six-room geometry reused intentionally.
- Regression covers fourteen case decisions (fixtures for later travel), five ending rules, save migration and prior systems. No claim of full manual campaign traversal or original Godot content parity.

## 0.7 Alpha — Ghost Frequencies (candidate)
- One bounded synthesized audio graph: engine linked to speed, rain and wind, siren linked to police lights, radio static and stereo anomaly tones.
- Persistent volume and mute, safe autoplay activation on player action, fade to silence in pause/menu, no external samples.
- Browser tests for audio context, engine frequency, master gain, mute, pause and saved settings. Subjective audio quality remains unverified.

## 0.8 Alpha — Living Blackwood (candidate)
- Two moving civil vehicles with lane routes, braking for player/parked patrol and collision exclusion.
- Procedural car bodies, wheels, headlamps, tail lamps and police livery; roadside and building accents.
- Small witness position routines, simulated patrol clock and two timed dispatch notices per shift in journal.
- Persistent current-shift traffic and time with legacy default migration. Tests cover movement, braking, timed event and paused clock. Full traffic AI, art overhaul and visual human acceptance pending.

## 0.9A — Pixel Luxe vertical slice (candidate)
- 240p adaptive-width nearest-neighbor world, original 16-cell texture/sprite atlas, textured asphalt, ground, wall, roof, floor and furniture, layered distance fog and subtle ordered dither in WebGL.
- Replaced cube tree/witness/anomaly visuals with alpha-cutout textured billboards; Canvas fallback uses same sprites.
- Pixel-drawn dashboard, restrained high-contrast HUD and journal. No changes to campaign, collision geometry or saves except cache version.
- Added regression checks and reproducible matched before/after screenshots. Detailed vehicle art, distinct facades and human visual approval remain pending.

## 0.9B — Vehicle sprites and visual refinement (candidate)
- Eight original front/rear/quarter-view sedan sprite cells plus objective icon; existing side cells used for police and civilian traffic. Direction selected by relative camera position, collision/simulation unchanged.
- Reduced asphalt and grass contrast/noise, banded night sky, compact HUD and lighter rain; removed large 3D objective marker.
- Added three matching vehicle camera captures and angle-selection tests. Subjective quality and full device performance not yet approved.

## 0.9C — Distinct locations (candidate)
- Eighteen original 64px illustrated atlas cells: unique signs, windows and interior panels for six sites, 24 fixed wall placements; atlas 512x512.
- Diner/motel/hospital canopies, differentiated cornices, church roof structure and field station antenna. Posts no longer use masonry texture. Existing room collision and evidence rules unchanged.
- Matched exterior/interior captures of all six sites, clear quarter-angle vehicle fixture, atlas/placement regression. Visual and performance acceptance still pending.

## 0.9D — Cosmic Nightmares (candidate)
- Eighteen authored organic 64px anomaly frames across six families: asymmetrical limbs, vertebrae, tendrils, split faces and geometric fragments. Three-frame looping at slow speed, stable middle pose with reduced motion.
- Rasterized rain and subtle animated ground-level mist, static contact-shadow atlas tile with world-space projection, improved vehicle ground alignment. No flash, shake or gameplay changes.
- Adds anomaly frame coverage, weather resolution and shadow checks plus six controlled anomaly camera captures. Manual visual quality and performance pending.

## 0.9E — Cinematic Dispatch (candidate)
- Cinematic title menu, aged-paper journal, accessible service manual.
- Session-only free patrol with six selectable reference destinations and isolated five-step interactive training. Campaign save key unchanged.
- Persistent 180/240/320p quality profiles; tests cover save isolation, tutorial sequence with final approach fixture, settings persistence, and menu screenshots. No dedicated loading film or illustrated dossier portraits yet.

## 0.9F — Quality Assurance (candidate)
- Explicit Canvas diagnostic route, stricter malformed-save checks, touch layout with safe area, free-destination record reset.
- Added device regression for emulated mobile, simulated gamepad, Canvas fallback and malformed saves; diagnostic frame timings and machine-readable report.
- Release gate documented; physical devices, human art acceptance and performance targets remain pending.

## RC2 Patrol Depth (candidate)
- Directional guidance and optional dispatch navigation, fourteen authored dispatches with two archival choices each, green atlas marker and separate persistent journal. Does not alter the primary campaign score or required decisions.
- Optional event triggers after 18 active seconds or proximity, deduplicated and preserved across nights; legacy saves migrate. Free patrol resets optional records when selecting a destination; training excludes dispatches.
- Regression covers first dispatch via explicit position fixture, save/reload and next-night persistence. Not a full 14-dispatch traversal test.

## RC3 Road Apparitions (candidate)
- Six transient road encounters, one per eligible night, triggered only while driving along a clear road after a variable time threshold. Crossing silhouettes, ghost sedan, mirror/door/signal sprites and subtle existing audio layer. Non-solid, no camera or input manipulation.
- Sightings within approximate unobstructed forward view are recorded in a persistent separate journal. No campaign score change; active encounter expires after 5.2 active seconds. Tutorial excluded.
- Browser fixture checks actual render list, visibility registration, screenshot, pause, persistence and expiry. Full manual encounter experience and device testing pending.

## RC4 Voices of Blackwood (candidate)
- Six named character profiles and individual original pixel sprites, 28 authored optional questions and responses across fourteen nights. Returning witnesses remember previous case handling and recorded interviews; additional replies branch according to prior verified decisions.
- Persistent deduplicated supplementary statements in the journal, migrated from earlier saves; original witness records and campaign score preserved.
- Browser checks for first interview, response persistence/deduplication and cross-night memory logic; screenshot of interview. No voice acting or full conversation traversal claimed.

## RC5 Beyond Blackwood (candidate)
- World dimensions grow from 200 to 320 units square; main roads extended, four peripheral road segments, new forest belt and eight physical outdoor landmarks with original signs and evidence markers. Covered tunnel has collision walls and a drivable passage; bunker exterior only.
- Optional discovery and evidence records persist across nights, legacy saves and expanded coordinates supported; no primary score effect. Map scale updated; H inspects nearby field evidence on foot.
- Tests cover actual travel beyond former boundary, tunnel/limit collision, all evidence coordinates, first discovery/record/reload/deduplication. No claim of full exploration or interior bunker.

## RC6 Consequences (candidate)
- Trust derives from unique statements, follow-up interviews, careful dispatch records and prior case decisions. Six explicitly contrasted connections require two compatible recorded sources; six confidential testimonies unlock through trust and corresponding connection.
- Case dialogues reflect recorded links, optional observations persist, five existing ending categories preserved with five contextual epilogue outcomes based on exploration, links, witness records and score. No claim that a link proves supernatural causation.
- Browser tests cover first connection, trust, confidential statement, deduplication, journal, reload and next-night persistence plus ending variants. Remaining connections are authored logic, not full manual playthrough.

## RC7 Blackwood After Dark (candidate)
- Four nearby warm/cool light pools in both renderers, rain-dependent road highlights, procedural dithered ground glints, small lamp halos and reduced-motion-aware moth sprites. Added decorative fixtures without collision changes.
- Original synthesized three-voice ambient score with seven location palettes, filtered environmental noise and nonverbal whisper-like interference. Independent persistent music switch; master mute and pause still apply.
- Regression checks bounded lights, wet-road predicates, atlas, audio graph and actual gain fade. No raytraced reflections, recorded voices or full soundtrack recordings. Visual and listening acceptance pending.

## RC8 Final Quality (candidate)
- Local campaign JSON export/import, version/size/position validation, explicit replacement confirmation and rejection without modifying current save.
- Added real continuous driving test, actual file backup round trip and controlled all-link/all-field-evidence regression with JSON report. GOLD manual/device gates remain open.

## The Blackwood Files 2.0 world alpha
- 2048-unit county, 128-unit streaming sectors, bounded active window/cache, deterministic roadside forests and nine district anchors. Central map and campaign preserved. County overview and persistent visits. This is a foundation, not completed expansion.

## 2.1 Forgotten County (expansion alpha)
- Twelve physical exterior sites, twenty-four optional evidence records, twelve independent case reports, atlas navigation and persistent discovery. Separate local save from classic. CI dependency feed adjustment after 403 failure.

## 2.2 Behind Closed Doors
- Seven walk-in rooms, collision-aware doors, original signs, furnishings, optional interior notes and police station access to atlas and evidence links. Existing district clues preserved. Interior rain/audio handling. Regression adds actual station entry and all seven evidence paths.

## 2.3 Field Equipment
- Five tools with gameplay effects, persistent photo/signal records, PNG capture, evidence inventory, and station access. Moved grove evidence away from the stone ring after collision failure. Added equipment regression.

## 2.4 The Fractured Mind
- Exposure-based sanity and persistent perception anomalies, station recovery, bounded Route 404 loop and subtle visual/audio distortion. Fixed PNG signature assertion using explicit eight-byte signature. Added perception and loop regression.

## 2.5 Beyond Human Understanding
- Eight cosmic creatures, 16 authored pixel frames, camera/recorder/EMF/binocular/observation conditions, local motion, light response, bestiary and save persistence. CI 2.4 successful; 2.5 pending regression.

## 2.6 Blackwood Conspiracy
- Optional Act II, 16 authored nights, evidence-gated reports, 3 new endings and persisted progress. 30 nights total; original 14 and five endings retained. EMF feedback fix and regression pending.

## 2.7 The Other Side
- Three connected pocket spaces with separate geometry, collision, original artifacts and portal sprites. Return via pause or portal. Persistent exploration and safe surface return. Regression pending.

## 2.8 Endless Night
- Separate persistent patrol mode; 18 incident stories, 70 candidate roadside positions, shuffle, two-stage investigation, decisions, independent journal and guidance. Regression pending.

## 2.9 Cinematic Nightmare
- Per-fragment local lighting, corrected reflection/halo placement, district window art, tree variants, other-realm palette and audio, foliage culling, low weather budget and title polish. CI 2.8 successful; 2.9 pending.

## 3.0 RC1
- Compact expandable HUD, actual map touch target, remote campaign goal overview, mobile regression and explicit acceptance gates. 2.9 CI passed; RC1 pending.

## 3.1 Artistic Overhaul A
- Expanded original pixel atlas, seven room panels, siding/institution/realm stone/water materials, roof and facade detailing, interior props, ruin ornament, squared-distance light approximation and visual regression. RC1 CI passed; 3.1 pending.

## 3.2 Creatures of the Void
- Reworked eight creatures with eight animation frames each, observed-creature portraits and distant Titan fog adjustment. 3.1 CI passed; 3.2 pending.

## 3.3 The Living Darkness
- Nine regional landscapes, five ground looks, new verge foliage, road markers and cracks, lake texture, distant mountain silhouettes and region fog. 13 new atlas cells. 3.2 CI passed; 3.3 pending.

## 3.4 The Sound of Madness
- Adaptive regional sound beds, spatial creature synthesis, movement-based surface footsteps, richer engine/tire sound and interior/realm reverb; added Web Audio regression. 3.3 CI passed; 3.4 pending.

## 3.5 Premium Experience
- Refined period UI, operational county atlas, inventory cards, current image preview, service settings, touch shortcuts and simulated gamepad menu checks. Candidate validation pending.

## 3.6 Performance & Stability
- Spatial collision broad phase, cache reuse, bounded sprite uploads, early alpha discard, HUD/weather rate control, paused render suppression and 30-second soak. 3.4/3.5 CI passed; 3.6 pending.

## 4.0 RC1
- Acceptance candidate, extra creature/artifact/ending/event regression, local preview package and manual acceptance checklist. Not GOLD; exact-head CI pending.

## 6.0 · Beyond the Blackwood (rama de desarrollo)
- Archivo de frecuencias con cuatro investigaciones encadenadas, dos puestos de campo, medición y custodia, consecuencias opcionales y epílogo.
- Filtro CRT estático opcional, aparición del observador, dos nuevas celdas de arte original y portadora acústica contextual.
- Conservación del formato de guardado base, actualización de caché y prueba de regresión específica. Véase BEYOND-BLACKWOOD.md para estados y límites.
