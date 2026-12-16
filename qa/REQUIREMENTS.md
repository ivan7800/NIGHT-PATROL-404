# Matriz de aceptación · 5.0 RC

Auditoría del 15 de diciembre de 2026. La columna inicial describe DEV11. El cierre y las excepciones se registran por separado en DEFINITIVE-EDITION.md y el informe de QA. Una verificación parcial solo cubre la comprobación que se indica.

| Fase | Base revisada | Criterio de aceptación para la candidata | Inicial |
|---|---|---|---|
|0|26 archivos, 2 workflows, PR 25–28 acumulativas|Comparar árboles, preservar main y verificar los informes 9–11|VERIFICADO|
|1|236 celdas, escenas de carretera poco pobladas|Comparar vistas homólogas de nueve distritos y siluetas|PENDIENTE|
|2|Faros, patrulla y lluvia|Controlar brillo, destellos, movimiento y perfiles con persistencia|PENDIENTE|
|3|9 regiones, 12 sitios, carreteras y sectores|Revisar hitos, límites y exclusión de obstáculos|PENDIENTE|
|4|6 locales clásicos, 7 distritales y 6 salas laterales|Cruzar puertas, llegar a cada pista y migrar partidas|PENDIENTE|
|5|8 criaturas y 4 variantes|Verificar animación, percepción y archivo|PENDIENTE|
|6|Eventos independientes, riesgo de coincidencia|Comprobar exclusiones y descanso en encuentros|PENDIENTE|
|7|14 noches y 16 del acto II|Resolver con decisiones distintas, sin perder acceso por omisiones previas|PENDIENTE|
|8|Simulación de patrulla y operaciones|Medir frenada, firme y objetivos interactivos|PENDIENTE|
|9|Síntesis Web Audio|Medir mezcla y transiciones, escuchar en dispositivos|PENDIENTE|
|10|Menús largos y mando limitado en ajustes|Revisar foco, selección, pantallas estrechas y táctil|PENDIENTE|
|11|9 sectores activos, 36 en caché|Medir p95, memoria, restauración y peso real|PENDIENTE|
|12|5 baterías y pruebas de posiciones|Ejecutar regresiones, nuevos escenarios y ensayos prolongados|PENDIENTE|
|13|Chromium automatizado|Validación cruzada en navegadores, hardware y controles físicos|BLOQUEADO|
|14|Sin aceptación comercial|Valoración documentada, licencias, control de cambios y reversión|PENDIENTE|

## Evidencia de partida

El árbol de main c71f79f es idéntico al de su ancestro DEV7 ff2fde9. Las ramas de DEV8 a DEV11 son una cadena, la diferencia acumulada frente a main afecta a ocho archivos. La copia backup-main-c71f79f conserva el punto de retorno. La integración 2ac4172 tiene dos padres, c8a6058 y c71f79f, y conserva intacto el árbol 5652be6 de DEV11. El workflow manual web-pages.yml invoca scripts Godot ausentes y no se usa en la publicación nativa.

|Base|Ejecución correcta|Artefacto descargado|Controles de final_qa|Duración de extended_qa|SHA-256 del ZIP|
|---|---:|---:|---:|---:|---|
|DEV9 · 141acf4|49631437417|16923058267|33|122,15 s|e3caf56244cb1f1bdcbe4df336af8ca5df3f62a88033ef3323efcad5c34045ff|
|DEV10 · fd0f7f9|49633378686|16924987077|34|127,97 s|58c592aa3d01df55a5c5324977df184f195120d75af1a5a90daa2b76e0c531bf|
|DEV11 · c8a6058|49634318211|16923623958|35|128,31 s|8ca2be64d35ac51241a9422c2a7f63c2fa242bd3c651093b0e6e8e067bcc8ed4|

Los nueve informes JSON de dispositivo, final y estabilidad de estas tres versiones indican éxito. El contacto visual de DEV11 permite comparar el mobiliario repetido, la escasez de referencias en las carreteras y los controles densos. Estos resultados no certifican la nueva candidata.

## Cierre por alcance · 16 de diciembre

Cada estado se refiere únicamente a la comprobación descrita en la misma celda. La última columna delimita lo que queda fuera de ella. Los archivos de QA están en tests/ y los artefactos descargados en la carpeta Evidencias del paquete.

|Fase|Trabajo y evidencia concreta|Pendiente o límite|
|---|---|---|
|0|VERIFICADO · Comparación de árboles, referencia de main, artefactos DEV9–11, rama y PR 29.|PENDIENTE · Revisión y firma de responsables.|
|1|VERIFICADO · 254 celdas, nueve combinaciones de arcén, vistas de portada, regiones, interiores y finales en display_qa, visual_compare y [selección de imágenes](evidence/README.md).|PENDIENTE · Aceptación artística. La forma de varias habitaciones se repite.|
|2|VERIFICADO · Recarga del brillo y de los dos controles de reducción. Faros, meteorología y reflejos en capturas. IMPLEMENTADO · Pulso de tormenta, oclusión simulada y variaciones por zona.|PENDIENTE · Contraste de pantallas reales, percepción durante tormentas y fotosensibilidad.|
|3|VERIFICADO · Nueve referencias regionales, carreteras secundarias y puntos de observación en display_qa y final_qa.|PENDIENTE · Pendientes transitables y túneles. Los fondos y vehículos abandonados no tienen interacción propia.|
|4|VERIFICADO · 62 objetivos de navegación, pistas de cripta y taller, acceso al teléfono, retorno a la partida y archivos de ocho salas laterales en interiors_qa y final_qa.|PENDIENTE · Barrido manual sin posiciones de prueba de todos los espacios.|
|5|VERIFICADO · 64 fotogramas de base, ocho respuestas y cuatro manifestaciones en horror_qa y final_qa.|PENDIENTE · Calibrar detección y animación con jugadores.|
|6|VERIFICADO · 540 contextos de distrito, noche y cordura, cuatro escenas, restricciones y recarga en horror_qa.|PENDIENTE · Frecuencia percibida de repetición durante sesiones humanas.|
|7|VERIFICADO · 30 entradas, 16 variaciones, tres cotejos y ocho cierres por controles en traversal_qa. Reglas contrastadas con narrative_qa y rules_qa.|PENDIENTE · Revisión de ritmo y duración humana.|
|8|VERIFICADO · Superficie, frenada, lluvia y cuatro operaciones con posiciones y entradas en patrol_qa y final_qa.|PENDIENTE · Tacto físico y equilibrio de operaciones cronometradas.|
|9|VERIFICADO · Ganancias, silencio, persistencia, muestra de salida y radio en patrol_qa y native_web.|BLOQUEADO · Escucha humana. Sin voces grabadas.|
|10|VERIFICADO · Interacción con teclado, Gamepad API y tacto emulados, pausa y paneles de ajustes en acceptance_qa y device_qa.|PENDIENTE · Pruebas de ayudas técnicas y tamaño de lectura.|
|11|VERIFICADO · Presupuestos medidos en [rendimiento](PERFORMANCE.md).|BLOQUEADO · Objetivos de 60 y 30 FPS físicos.|
|12|VERIFICADO · Resultados desglosados por ejecución en [QA](QA.md), con fallos históricos conservados.|PENDIENTE · Partida humana de aceptación y evidencia de cada combinación relevante en dispositivos.|
|13|VERIFICADO · Tres motores en Linux según [compatibilidad](COMPATIBILITY.md).|BLOQUEADO · Sistemas y controles físicos indicados.|
|14|IMPLEMENTADO · Valoración editorial y [plan de reversión](../PUBLICACION.md).|BLOQUEADO · Aceptación GOLD, acreditación de derechos y publicación.|

Las incorporaciones de la candidata son aditivas. No se eliminan campañas, archivos de partida ni modos de juego. El flujo manual de exportación sin proyecto Godot se conserva inactivo.
