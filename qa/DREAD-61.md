# Blackwood 6.1 — DREAD UPDATE

Base publicada: main 76987a59a1de2cd47e553773e68cf001d8582c85. Run 50004205144: siete suites, paquete y despliegue VERIFICADOS. Desarrollo aislado; no publicar automáticamente.

## Alcance
El comentario de juego humano de cinco minutos indica atmósfera satisfactoria pero miedo insuficiente. No constituye una evaluación completa. Se reutiliza el director con cinco señales breves, voluntarias y no sólidas: una transmisión anticipada mediante interferencia sintetizada y subtítulo (no voz interpretada); figura periférica que se disipa por mirada/linterna; luces fantasmales del retrovisor que desaparecen al girar; golpes en la comisaría; dos carteles escénicos repetidos. No hay seguimiento físico, mapa alterado ni teletransporte. El retrovisor depende de la presentación existente y puede no verse en todas las pantallas; la señal acústica/subtítulo se conserva.

La primera señal se habilita tras 14 segundos de juego elegible (no tiempo de reloj garantizado); operaciones, tutorial, otras dimensiones, encuentros y cordura baja suspenden el contador. Los sucesos tienen reposo de 38–65 segundos más ajuste nocturno, exclusión de los dos últimos, coordinación con el director previo y registro acotado de 12 señales sin contrastar. No penalizan, cambian la puntuación, bloquean controles ni modifican evidencias. El evento visual se elimina al recuperar una partida; el historial y descanso persisten. No hay destellos nuevos ni nodos de audio nuevos por fotograma. La señal de radio no sustituye el texto de misión.

| Control | Estado | Evidencia |
|---|---|---|
| Cinco señales y adaptación al contexto | IMPLEMENTADO | index.html |
| Primer disparo tras 14 s elegibles, 5 señales y 7 exclusiones, persistencia, ausencia de cambio de puntuación/cordura | VERIFICADO | tests/dread_update_logic.cjs, VM DOM/Canvas simulado |
| Regresión de siete pruebas lógicas anteriores y 507.904 combinaciones de reglas | VERIFICADO | Node local |
| Inicio mediante controles, primera señal sin inyectar reloj/posición y cuatro fixtures posteriores, capturas, audio | PENDIENTE | tests/dread_update_qa.py; Chromium real CI |
| Siete suites CI y paquete del nuevo SHA | PENDIENTE | PR de 6.1 |
| Sensación de miedo, mezcla escuchada, duración, campaña humana y hardware físico | BLOQUEADO | Requiere aceptación humana; no puntuación ni GOLD |

## Criterios de aceptación
Comparar los primeros 5, 15 y 30 minutos de la 6.0 y 6.1 con auriculares y sin ellos; valorar inquietud, anticipación, legibilidad y saturación de forma independiente. No considerar las capturas o el inicio automatizado una medida del miedo humano. Revisar aparición periférica y retrovisor, comprobar que el audio adaptativo, subtítulos y preferencias respetan los ajustes. Verificar regresiones y mantener la 6.0 publicada hasta autorización y aceptación. OMEGA-404: desarrollo y pruebas CI separados, pero sin evaluación humana independiente disponible.
