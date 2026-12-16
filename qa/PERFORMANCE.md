# Rendimiento, carga y memoria

## Qué se ha medido

Chromium 134.0.6998.35, Linux y SwiftShader en GitHub Actions. Las ejecuciones de estabilidad usan el perfil Ahorro, ventana de 1000 × 650 y movimiento reducido. Se alternan nueve distritos y una cámara, con posición preparada, pulsaciones de aceleración y freno y espera. Los recorridos continuos y las pruebas de perfil se registran aparte.

La frecuencia de dibujo cuenta las llamadas al motor durante el intervalo observado. Los percentiles de tiempo se calculan sobre requestAnimationFrame. Un callback puede atender controles sin redibujar el mundo. Los percentiles indicados son el máximo de los percentiles de cada fase, no el percentil de la serie concatenada. La duración real incluye la captura de pantallas y el control entre fases. Una fase se considera lenta si supera 66,7 ms en p95 o registra menos de 10 muestras o dibujos por segundo. Es un umbral de regresión para CI.

|Ensayo solicitado en s|Real en s|Fases|Dibujos|Mínimo por s en una fase|Mediana por s|Peor p95 ms|Peor p99 ms|Máx. caché/activos|Heap JS reportado en bytes|Estado|
|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
|120|122,55|10|3560|27,61|30,01|33,3|50,1|36/9|10600000–10600000|VERIFICADO|
|600|602,18|10|17980|29,52|30,0|16,8|16,8|36/9|12700000–12700000|VERIFICADO|
|7200|7208,26|120|216071|29,48|30,0|16,8|16,8|36/9|10600000–35100000|VERIFICADO|

Las dos primeras filas corresponden a los artefactos 16974558032 y 16975526891 de la [ejecución 49747356011](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49747356011). El ensayo de dos horas tiene una [ejecución independiente](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49744677301). La API de memoria ofrece valores cuantizados y no incluye toda la memoria nativa ni la GPU. La repetición de una cifra no descarta fugas.

El artefacto 16982398954 conserva el ensayo largo. Los 120 intervalos suman 7.203,04 segundos de muestreo. Con las capturas y transiciones se midieron 7.208,26 segundos. El último valor del heap de JavaScript fue de 23,1 MB frente a un máximo de 35,1 MB. No hubo fases lentas según los umbrales de CI, errores de página ni coordenadas no finitas en las muestras.

## Comparación corta de perfiles

En la misma revisión, artefacto 16975191312. Muestra aproximada de dos segundos por perfil. Los tiempos se refieren a callbacks.

|Perfil|Altura interna|Muestras|Mediana ms|p95 ms|
|---|---:|---:|---:|---:|
|Ahorro|180|120|16,7|16,7|
|Equilibrado|240|86|16,7|50,0|
|Detalle|320|64|33,3|50,0|

El ensayo de 30,016 s contabilizó 1.798 iteraciones, 900 dibujos del mundo, 900 de clima y 362 actualizaciones del HUD. El índice de colisión se contrastó en 19.840 muestras, con 54 particiones. La selección de caras y el límite de redibujado en Ahorro corrigen el coste observado en la primera matriz. Ahorro prioriza unos 30 dibujos por segundo. Para comprobar 60 FPS en escritorio hay que medir Equilibrado o Detalle.

## Presupuesto y carga

- La web contiene 415.288 bytes en seis ficheros, de los que 390.474 corresponden al HTML. La suma al comprimir cada fichero con gzip en local fue de 161.317 bytes. No mide la transferencia efectiva de Pages. La marca loadEventEnd fue 1.113,7 ms en el servidor de bucle local de la prueba de pantalla 16974203694, una observación sin valor de distribución de red.
- El atlas de 512 × 2048 contiene 254 de 256 celdas. Una copia RGBA8 sin mipmaps ocupa 4 MiB. No equivale al coste total del renderizador. Hay un máximo de nueve sectores activos y 36 en caché.
- El HUD se actualiza al cambiar el estado o a intervalos de 80 ms en Ahorro y 50 ms en los demás perfiles. Las copias importadas admiten 262.144 bytes. La prueba prolongada vuelve al menú y recupera una campaña guardada en la fase de cierre.

## Objetivos físicos

BLOQUEADO · Medir intervalos de presentación reales, tirones superiores a 100 ms, consumo térmico, RAM del proceso y VRAM en una ruta con lluvia, población, interior y Otro Lado. Registrar perfil, pantalla, energía y versión del controlador. Objetivos orientativos de 60 FPS en escritorio y 30 sostenidos en móviles compatibles. Los datos de CI no certifican ninguno de los dos.
