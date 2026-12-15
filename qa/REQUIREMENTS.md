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
