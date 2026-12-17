# Beyond the Blackwood 6.0 — desarrollo

Base de publicación 5.0 RC: main 1b0e7c1e914d9d4f973e45b2c948b7318a270fc6.
Rama beyond-blackwood-6. No fusionar hasta comprobar regresiones y aceptación.

## Alcance incorporado

- Cuatro expedientes opcionales de tres etapas (testimonio, medición con grabadora durante tres segundos, custodia contrastada). Desbloqueos de campaña en noches 1, 4, 8 y 15. Patrulla libre permite acceder a los cuatro.
- Dos posiciones nocturnas de Nora, dos puestos abiertos nuevos con colisiones, cuatro testimonios y ocho desenlaces del archivo. Los resultados se anexan al epílogo sin alterar los ocho finales principales.
- Balizas, rumbo, mapa, persistencia de etapas y recuperación de guardado viejo. En pausa, Beyond · Archivo de frecuencias. Guiar un expediente, recorrer el mapa y pulsar H en las escenas. En la medición, equipar Grabadora (I), H y permanecer quieto. Cancelar guía recupera las interacciones normales.
- El observador del horizonte tiene una silueta pixel art propia y una aparición contextual en el mirador. Dos nuevas celdas del atlas original de 512×2048. El filtro CRT opcional es estático y no afecta al HUD; se conserva con los ajustes de brillo y accesibilidad.
- La portadora acústica se modula durante la medición en el mezclador existente. No contiene voces interpretadas.
- Nuevos elementos generados de forma original mediante código; no se han importado recursos externos.

## Matriz OMEGA-404 v2.1

| Requisito | Estado | Evidencia actual |
|---|---|---|
| Base y rama aislada | VERIFICADO | Commit de main contrastado, blob index.html idéntico a copia local |
| Casos, persistencia, controles, epílogos | IMPLEMENTADO | index.html, tests/beyond_qa.py |
| Dos puestos con colisiones | IMPLEMENTADO | 13 puntos sin colisión en ejecución JS con DOM simulado; aproximación frontal y colisión de estructura |
| Atlas y CRT | IMPLEMENTADO | 256 celdas únicas en ejecución JS con DOM simulado |
| PWA y migración | IMPLEMENTADO | Clave de caché nueva, formato de campaña existente, prueba de actualización adaptada |
| Sintaxis JS | VERIFICADO | Node new Function y ejecución con DOM simulado |
| Ensayos de navegador y CI de expansión | PENDIENTE | tests/beyond_qa.py incorporado a systems. El Chromium local carece de ejecutable real |
| Campaña, finales, estabilidad y revisión independiente | PENDIENTE | Reejecutar batería completa sobre el commit de expansión |
| Ampliación de rutinas de todos los habitantes, edificios nuevos y dimensiones de gran alcance | PENDIENTE | Las cuatro cadenas reutilizan interiores y amplían dos emplazamientos exteriores |
| Horror y narrativa de larga duración | PENDIENTE | Validación de ritmo y duración mediante juego humano |
| Hardware físico, audio humano, derechos heredados, GOLD | BLOQUEADO | Requiere evidencia y revisión externa |

FIRST-PRINCIPLES, SYSTEMS y CAUSAL: extensión opcional, conservar guardados, puntuaciones y rutas base.
COMBINATORIAL, COUNTERFACTUAL y ADVERSARIAL: estados de archivo inválidos, bloqueo, movimiento durante medición, selección y diferentes resultados.
VERIFICATION, QA, REGRESSION y EVIDENCE: compilación, ejecución JS sin navegador, suites de navegador separadas y documentación.
BAYESIAN, UNCERTAINTY, OPTIMIZATION, ITERATIVE y RESILIENCE: capacidad del atlas, límites de audio/render, restauración de estados y persistencia, pruebas pendientes explícitas.
INDEPENDENT y RELEASE: ejecución CI reproducible separada, aceptación humana independiente pendiente. main permanece en 5.0 y sirve como reversión.

Ninguna duración comercial ni puntuación final se certifica con esta ampliación. Las capturas del motor deben provenir de la ejecución de QA.

### Corrección de migración y prueba de lógica

La posición antigua dentro de una estructura nueva se desplaza únicamente si colisiona con esas piezas. El punto libre más cercano se busca con radio máximo de cuatro metros; se comprueban vehículo, peatón y posición de retorno al condado.

`node tests/beyond_logic.cjs` — VERIFICADO, empleando DOM y Canvas simulados. Resultado real: 8 desenlaces opcionales ejercitados, 24 visitas mediante posiciones de prueba, cuatro migraciones idempotentes, 256 celdas únicas y persistencia al pasar de noche 1 a 2. La lógica se ejecuta en el motor JavaScript original; las composiciones, controles físicos y audio no quedan verificados por esta prueba.

## Ampliación: enclaves y habitantes

- IMPLEMENTADO: estación de relevo Ashwood y depósito de pruebas Route 404. Dos habitaciones conectadas por una apertura real en cada edificio; geometría sólida, señalización y mobiliario propios. Dos nuevos expedientes de realidad, con registro posterior y contraste de una señal o de una prueba de custodia. Localización a través del atlas y del expediente, archivo y epílogo opcionales.
- IMPLEMENTADO: los seis habitantes existentes realizan recorridos cortos y acotados, con regreso al punto habitual. Tras resolver una historia, una visita en una noche posterior permite encontrar al testigo o la señal de su ausencia según el desenlace. La ruta se calcula contra las colisiones una sola vez por persona/dirección, con límite de 24 entradas. No se altera la puntuación primaria.
- VERIFICADO (Node con DOM/Canvas simulados): `tests/living_county_logic.cjs` ejercita las dos investigaciones, 213 muestras de paso, cuatro migraciones idempotentes, nueve resultados posteriores y 3264 muestras de rutinas. El atlas mantiene 256 celdas, 1934 elementos de entorno y 48 emplazamientos escénicos. La búsqueda de colisiones de `tests/interiors_qa.py` devuelve 66 rutas al ejecutarse contra el motor con DOM simulado.
- VERIFICADO (Node con DOM simulado): regresión de 507904 combinaciones de reglas, 18 estados recuperados, 16 preservados y cinco inválidos; prueba previa del archivo Beyond con ocho desenlaces y cuatro migraciones.
- PENDIENTE: `tests/living_county_qa.py` en CI real, interacción con teclado a partir de posiciones de prueba exteriores, orientación y equipo mediante fixture, temporizador real, recarga y capturas del motor. No es una campaña humana.
- PENDIENTE: ampliación sustancial de espacios extradimensionales, dirección artística y revisión humana de atmósfera, sonido, duración y ritmo; no se declara GOLD.
- BLOQUEADO: validación física, aceptación independiente humana y derechos heredados. La rama de publicación no se modifica.

## Resultado de la ampliación anterior y estudios del Otro Lado

- VERIFICADO en CI del commit d7a4d6e: seis suites de siete (native, acceptance, engines, systems, stability y endurance); el informe de sistemas registra ambos casos nuevos, recorrido de teclado, recarga y cero errores de ejecución. Capturas `visual-living-3.png` y `visual-living-4.png`, artefacto 17051981538, run 49911611071.
- FALLIDO en ese mismo commit: campaign, línea 153 de final_qa.py; esperaba 9/9 interiores cuando el inventario contiene 11. No se generó paquete. El ensayo se amplía a los once interiores, no se elimina la comprobación. PENDIENTE de verificar en el nuevo commit.
- IMPLEMENTADO: tres cámaras laterales, una por cada dimensión original, con geometría sólida, acceso abierto y paletas propias. La cartografía imposible, las voces futuras y la mirada ajena conservan dos observaciones independientes. Se exige el instrumento correspondiente, mirada hacia el pedestal y quietud durante tres segundos. Los tres contrastes se añaden al expediente y al epílogo, sin modificar la puntuación primaria. La cámara documenta un encuadre ficticio; no se guarda un archivo PNG en este estudio.
- IMPLEMENTADO: modulación acústica sintetizada y subtítulos de contraste; sin voces interpretadas. Diferenciación de materiales entre los dos edificios previos.
- VERIFICADO (Node con DOM simulado): `other_study_logic.cjs` ejercita 1033 muestras de recorrido, tres estudios, tres recuperaciones idempotentes, rechazo por instrumento, orientación y movimiento, persistencia al pasar de turno. La búsqueda de colisión devuelve 72 rutas en total.
- PENDIENTE de navegador: `tests/other_study_qa.py` entra mediante la puerta original, recorre la avenida y la cámara mediante teclado, selecciona equipo en el menú, espera el temporizador real, sale mediante Pausa, recarga y comprueba el archivo. Capturas del nuevo motor pendientes de CI.
- PENDIENTE: revisión humana de horror, composición, mezcla acústica, campaña completa y pruebas sobre equipo físico. No GOLD; main no se modifica.

## Diligencias policiales 6.0

- VERIFICADO en CI de 5e58f5a: siete suites superadas, paquete de prueba generado, deploy omitido. Run 49914398229, artefacto de sistemas 17050734991. El informe de los tres estudios confirma entrada H, recorrido con teclado, selección de equipo, contraste temporizado, retorno y recarga, sin errores de ejecución. Las tres capturas del motor fueron revisadas; las cámaras 0 y 2 tenían motivos similares, se diferencia el primero con un glifo y se ajusta el rumbo lateral. El nuevo aspecto sigue PENDIENTE de captura.
- IMPLEMENTADO: dos operaciones nuevas, ahora seis en total. La unidad que nunca salió exige inventario físico, orientación y cámara durante cuatro segundos, y decisión de custodia. La vigilancia del relevo exige detener el vehículo, observación orientada de seis segundos, aparición contextual, huellas a pie y contraste documental. No se obliga a perseguir o combatir.
- IMPLEMENTADO: archivo persistente de los dos resultados, que conserva una conclusión contrastada incluso tras repetir y cancelar. Conexiones de contexto con los dos expedientes de realidad de los enclaves, epílogo opcional, baliza y atlas, modulación acústica y subtítulos. La puntuación y los finales principales no se modifican. El registro de cámara de la operación es una observación ficticia, no un PNG descargable.
- VERIFICADO con DOM simulado: `tests/field_operations_logic.cjs` ejercita cuatro desenlaces de dos operaciones, 12 visitas por posiciones de prueba, dos caducidades, dos migraciones de archivo, rechazo de instrumento/orientación/movimiento y persistencia entre turnos. Las cuatro trayectorias lineales comprobadas no colisionan.
- PENDIENTE: `tests/field_operations_qa.py` en Chromium, aproximaciones mediante fixtures y desplazamientos con teclado, frenado, temporizadores, menú de equipo, selección de custodia, recarga y capturas reales. Prueba no equivalente a campaña humana.
- PENDIENTE: nueva batería de regresión, validación sonora y física, aceptación humana; main no se modifica.

## Ecos vinculados (Bestiario 6.0)

- VERIFICADO en CI de 26f720f: siete suites, paquete generado, despliegue omitido. Run 49917310049, artefacto de sistemas 17052788970; ambas diligencias completadas por controles reales tras aproximaciones de prueba, sin errores de ejecución y con recarga. Capturas revisadas. En vigilancia se observó una baliza demasiado cerca de la cámara; se oculta al llegar al punto y se ubica la figura ante la estación, no detrás del muro. PENDIENTE de nueva captura.
- IMPLEMENTADO: cuatro ecos contextuales adicionales, para un total de ocho manifestaciones secundarias y ocho entidades base. Marea de los rostros (oscuridad y quietud), coro de la llamada anterior (grabadora), parásito del expediente (EMF), boca que recuerda el mapa (apartar la mirada y después observar). Cada eco requiere documentar la entidad base y contrastar el expediente o estudio relacionado.
- IMPLEMENTADO: composición de siluetas mediante los sprites originales del atlas, comportamiento, señales acústicas sintetizadas, subtítulos, guía de destino, atlas, persistencia y epílogo. No se asignan nuevas celdas del atlas ni se introduce combate o daño obligatorio. El jugador puede retirarse en cualquier momento o dejar pasar el encuentro.
- VERIFICADO con DOM/Canvas simulados: cuatro desbloqueos, cuatro registros, cuatro retiradas sin penalización, cuatro migraciones del encuentro, continuidad de noche, 256 celdas conservadas. Bloqueo de observación por luz, instrumento, movimiento y mirada; rechazo antes de obtener las evidencias. Pruebas previas de operaciones, dimensiones y habitantes superadas.
- PENDIENTE: `tests/context_echo_qa.py` en Chromium real, desbloqueos y posiciones mediante fixtures, guía, equipos, giro por teclado, observación temporizada, recarga y capturas reales. No es una campaña jugada de principio a fin.
- PENDIENTE: revisión humana de dificultad, dirección visual, audio y rendimiento físico; main no se modifica.

## Acabado atmosférico y arquitectura imposible

- VERIFICADO en CI de a8424f34: seis suites (native, acceptance, engines, systems, stability y campaign), endurance PENDIENTE al registrar esta revisión. Run 49924352713, artefacto de sistemas 17058530351. Los cuatro ecos se contrastaron con guía, selección de equipo, giro y temporizador real desde posiciones y prerrequisitos de prueba, recarga y ausencia de errores de página. Se revisaron las capturas visual-context-echo-1/2/5/7.png y visual-field-watch.png: la vigilancia muestra la figura delante del edificio; el eco 5 se distingue poco a distancia. La legibilidad artística y dificultad final siguen PENDIENTES.
- IMPLEMENTADO: 68 piezas arquitectónicas elevadas no sólidas (23/26/19) para las tres dimensiones existentes: ciudad invertida, archivo suspendido y marcos imposibles. No son plataformas transitables ni añaden destinos de misión.
- IMPLEMENTADO: seis bancos de niebla localizada con transición continua, tres perfiles cromáticos propios del Otro Lado, variación regional y con cordura, doce luminarias extradimensionales y dos nuevos puntos interiores. WebGL y Canvas usan los mismos perfiles; no se pretende simular niebla volumétrica física. Máximo cuatro luces próximas, densidad acotada; niebla interior diferenciada.
- IMPLEMENTADO: remates arquitectónicos de hospital, laboratorio, estación de relevo y depósito; conservan puertas y colisiones originales. Reutilización del atlas original de 256 celdas, sin texturas externas. Caché PWA actualizada.
- VERIFICADO en Node con DOM/Canvas simulados: tests/atmosphere_logic.cjs comprueba las 68 piezas, altura libre mínima de 3,8 m, límites de luces, tres perfiles, 606 muestras de niebla y los 11 interiores, además del atlas. Las cinco pruebas lógicas de Beyond y la regresión de 507904 combinaciones de reglas (18 estados recuperados, 16 preservados y cinco inválidos) también se ejecutaron con éxito.
- PENDIENTE: tests/atmosphere_qa.py en Chromium; veinte capturas reales programadas (diez por renderizador), comprobación de WebGL y Canvas forzado, errores de página y rutas libres. Las posiciones de prueba no son recorridos humanos. No se declaran rendimiento físico ni calidad artística comercial a partir de pruebas simuladas.
- BLOQUEADO: aceptación humana independiente y hardware físico. main permanece intacto.

## Pulido de criaturas, interiores, conducción y sonido — 17/12/2026

- VERIFICADO en CI de a4c176ca: siete suites, paquete generado y despliegue omitido. [Run 49926084248](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49926084248). Informe de atmósfera del artefacto 17058767231: veinte capturas reales, diez por renderizador (WebGL y Canvas), cero errores de página. Se revisó la cuadrícula WebGL: las cámaras son distinguibles; las avenidas extradimensionales aún tienen elementos comunes. Ensayos de 122,29 y 602,41 s en SwiftShader sin errores ni fases lentas según umbrales de CI (artefactos 17058193425 y 17057749313). Informe de campaña 17059630081: resultado VERIFICADO en ese commit mediante automatización y pruebas de posición, no una partida humana.
- IMPLEMENTADO: detalles expresivos específicos en los 64 fotogramas de las ocho criaturas originales; relieves, dientes, garras, branquias, costuras y rostros según anatomía. El eco EMF aumenta de tamaño para mejorar legibilidad, sin cambiar distancia ni requisitos de observación. Atlas de 256 celdas, sin importar recursos.
- IMPLEMENTADO: 290 detalles de mobiliario de época sobre muebles existentes o adosados a paredes, distribuidos en once interiores. Consolas, expedientes, libros, instrumental, camas, velas y herramientas; no son nuevas evidencias ni objetos interactivos. Colisiones y puertas permanecen intactas.
- IMPLEMENTADO: aceleración y frenada graduadas por velocidad y superficie, mayor inercia al levantar el acelerador, dirección progresiva con menor respuesta a gran velocidad y transición de marcha adelante/atrás pasando por velocidad cero. Conserva los límites de misión y del terreno.
- IMPLEMENTADO: envolvente gradual de nueve segundos para las escenas dirigidas de terror, sonido espacial, mezcla más silenciosa y cuatro subtítulos contextuales. No añade nodos de audio por fotograma. Desactivación adaptativa, faders y preferencias conservados. No se afirma que la mezcla haya sido escuchada por una persona.
- VERIFICADO en Node con DOM/Canvas simulados: tests/polish_logic.cjs comprueba 290 piezas decorativas, 11 interiores, 11.520 pasos de dinámica en tres superficies, seco/mojado y tres pasos temporales, 64 poses con referencias al atlas, envolvente y exclusión por operación. Las seis pruebas lógicas anteriores y las 507.904 combinaciones de reglas superadas. Sintaxis JS y Python comprobada.
- PENDIENTE: ejecución de tests/polish_qa.py y batería completa del nuevo commit, 20 capturas de criaturas, interiores y cabina, variedad real de píxeles de los 64 fotogramas, conducción con teclado, muestras del mezclador y verificación de regresión. Las vistas son fixtures, no recorrido humano. Chromium local carece de ejecutable funcional.
- BLOQUEADO: medición física y revisión independiente humana de arte, sonido, controles, campaña y licencias heredadas. No se asigna nota 9,5/10 ni GOLD. main permanece intacto.

## DREAD UPDATE 6.1
La versión 6.0 fue fusionada en main 76987a5; run 50004205144: siete suites, paquete y despliegue VERIFICADOS. La mejora de terror 6.1 se desarrolla de forma independiente; cinco señales, activación inicial a los 14 segundos elegibles, descanso y memoria, sin cambiar colisiones ni puntuación. [Matriz de aceptación DREAD](qa/DREAD-61.md). Pruebas lógicas VERIFICADAS; navegador y aceptación humana PENDIENTES/BLOQUEADAS según el control.

### Blackwood 6.2 — Retrovisor
- Proyección trasera simplificada del condado, accesible también en táctil. Segundo vehículo más legible, sin colisión ni daño. Véase [QA](qa/REARVIEW-62.md).
