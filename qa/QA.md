# Informe de QA · 5.0 RC

## Alcance de las pruebas

La referencia de ejecución del juego es [2e8f272](https://github.com/ivan7800/NIGHT-PATROL-404/commit/2e8f27243fcb60c57162ac47b9116be1581d2fca). Las revisiones siguientes de pruebas y documentación se comparan por contenido de runtime. El SHA-256 de index.html es `58efdb5d13aad807ce4716a702b483a5ca7842690cacb178e96da6a5e1042a06`.

Se usaron estas categorías de evidencia.

- **Reglas directas**. Se evalúan funciones del juego en el navegador o mediante JavaScript local con DOM simulado. No se pulsa un control por cada combinación.
- **Posiciones preparadas**. Los ensayos colocan al agente y a veces asignan equipamiento, tiempo o registros. Se verifican geometría, interacción y consecuencias a partir de ese punto.
- **Controles automatizados**. Playwright envía teclas, pulsa botones o emula entradas. En la aceptación de la primera noche el agente sale del punto inicial, conduce, baja, camina, selecciona una respuesta y recupera el registro tras recargar.
- **Recorrido humano**. PENDIENTE. Ninguna duración de un proceso automático permite calcular las horas que necesitará una persona.

## Resultado por batería

El [flujo 49747356011](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49747356011) de la PR sobre 3e71b52 ejecutó siete grupos y empaquetó la web. El SHA temporal de prueba en BUILD.txt fue 5aea9b3fe82fc476eec0a65e9b8b9feba7d7fce1. Los seis archivos de ejecución, el servidor y los dos documentos del paquete 16975726553 coincidían byte a byte con la rama. El despliegue no correspondía a este evento.

|Grupo y artefacto|Estado|Alcance de la comprobación|
|---|---|---|
|native · 16975063495|VERIFICADO|Arranque, primera ruta, archivos históricos, 14 noches con estados preparados, cinco cierres del acto I, tutorial, perfiles, patrulla libre, audio y comparación visual contra 0.8.|
|campaign · 16975585960|VERIFICADO|35 grupos funcionales, incluidos 16 partes del acto II con posiciones de prueba, 18 plantillas de Endless Night, archivos de campo, cámaras alternativas y tres cierres de campaña.|
|acceptance · 16975191312|VERIFICADO|Siete verificaciones de aceptación y ocho de dispositivo. Primera noche con controles, móvil y mando simulados, reinicio offline, recuperación de copia, fallo de cuota, colisiones y modo Canvas.|
|systems · 16974203694|VERIFICADO|Interiores, horror, relato, patrulla, pantalla y migración de instalación sobre la misma subruta HTTP. Se detallan más abajo.|
|engines · 16975380719|VERIFICADO|Firefox 135 y WebKit 18.4, pruebas breves bajo Linux.|
|stability · 16974558032|VERIFICADO|122,55 segundos. Posiciones preparadas y pulsaciones.|
|endurance · 16975526891|VERIFICADO|602,18 segundos. Misma metodología con ventanas de un minuto.|
|deploy|NO APLICABLE|La PR prepara un artefacto sin actualizar Pages.|

Dentro de systems se verificaron 540 contextos de horror, cuatro escenas, zonas de exclusión y recarga. Se ejercitaron ocho respuestas, cuatro variantes, 30 entradas y 16 variaciones de texto, tres cotejos, los desenlaces ilustrados, control de frenada y la nueva operación. En el [trabajo de sistemas](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49747356011/job/153250277029) la muestra digital de lluvia y sirena alcanzó un pico absoluto de 0,42836. El test exige una señal no nula y un pico inferior a 1. Esta ventana no basta para certificar la mezcla completa ni el consumo sostenido de audio.

En la migración PWA se sirven primero los archivos históricos de main y de DEV11. El navegador inicia una partida en cada instalación, sale del coche y la guarda. Se reemplaza la web y se solicita la actualización normal del trabajador. Al terminar la activación ya solo se conserva la caché rc-20261216d. Con la red deshabilitada se recuperan las coordenadas, la noche y el modo a pie. El contenido de cinco recursos recuperados por el navegador coincide mediante SHA-256. En Xvfb se registran seis desplazamientos de 15 unidades y uno de 70 con cambio de orientación. El desplazamiento DOM sintético se comprueba por separado.

## Campaña por controles y ensayo prolongado

**VERIFICADO · Accesibilidad de los ocho desenlaces mediante controles.** La [matriz 49750572872](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49750572872) de fa8d43d ejecutó cinco partidas nuevas en perfiles limpios. La [regresión paralela](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49750581784) y su empaquetado también terminaron correctamente. El juego es idéntico al de 2e8f272. Los cambios intermedios abarcan ensayos y evidencias.

|Ruta · artefacto|Noches|Acto I · aciertos|Acto II · informes contrastados|Tiempo del ensayo en s|
|---|---:|---|---|---:|
|archive · 16979750821|30|Archivo preservado · 14|El archivo del horizonte · 15|2.066,70|
|witness · 16978981725|30|Testigo de la noche · 12|La conspiración bajo reserva · 9|1.976,99|
|silence · 16977129420|30|El condado guarda silencio · 7|El condado que se borró · 0|1.928,91|
|nameless · 16976716058|14|La patrulla sin nombre · 4|NO APLICABLE|161,74|
|signal · 16976707942|14|La señal te ha encontrado · 0|NO APLICABLE|161,44|

El programa consulta en modo de lectura la posición, la función de colisión, los destinos y las respuestas. Conduce al comienzo y sigue a pie con el teclado, usando botones de interfaz. No escribe el estado de campaña, no importa un guardado ni acelera el reloj. Cada partida vuelve a abrir el último desenlace tras recargar. Los cinco informes contienen cero errores de página. Los 30 o 14 partes y las pantallas de resolución se conservan en capturas individuales. Se revisaron las ocho láminas de los recorridos y las preparadas con estados de prueba.

La ruta archive incluye ocho señales, cinco notas de interiores, cinco expedientes de distrito y tres criaturas. Resuelve dos cotejos en la noche 29. En las tres rutas largas, la noche 28 se cierra sin contrastar. El doble paso con vehículo por Route 404 se verifica aparte desde una posición de ensayo en final_qa. No se ha recorrido una campaña que obtenga absolutamente todas las pruebas en la misma sesión.

El [primer recorrido continuo](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49744677392) ya había confirmado la ruta de archivo en 2.060,31 segundos, artefacto 16975158633. La tabla refleja las cinco rutas de la matriz posterior. Ningún tiempo se extrapola a una duración humana. La automatización omite lectura, orientación libre y gran parte del contenido secundario. El ritmo comercial necesita evaluación humana.


**VERIFICADO · Ensayo de dos horas.** La [ejecución 49744677301](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49744677301) produjo el artefacto 16982398954. En 7.208,26 segundos de reloj se completaron 120 fases, con 216.071 dibujos del mundo. Se superó el control de guardado y recarga final. Son posiciones preparadas con aceleración y frenada, independientes de las partidas completas de la tabla. El [informe de rendimiento](PERFORMANCE.md) distingue entre dibujos, callbacks y rendimiento físico.

## Integridad de los archivos

Se revisaron los archivos versionados con siete patrones de detección de claves privadas y credenciales comunes y se inspeccionaron las referencias externas de recursos en el HTML. Sin candidatos en esta revisión. Este barrido no analiza todos los commits ni garantiza que nunca haya existido un secreto en el historial. No se distribuye el directorio Git. El paquete lleva un inventario, referencias de artefactos, JSON originales y SHA256SUMS.txt. La comprobación de los documentos históricos y de la atribución de cada contribución corresponde al titular.

## Antecedentes de regresión

|Ejecución|Estado|Observación|
|---|---|---|
|[49740440223](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49740440223)|FALLIDO|Fachadas, ubicación de elementos, controles táctiles y coste del render en el ensayo largo.|
|[49741169822](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49741169822)|VERIFICADO|Seis grupos y empaquetado sobre 663c3a6. No incluye las correcciones posteriores.|
|[49742953146](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49742953146)|FALLIDO|Se perdió el contexto de medición en device_qa. Las comprobaciones de migración, Firefox y WebKit sí se ejecutaron.|
|[49744687859](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49744687859)|FALLIDO|La medición de dispositivo ya termina. Se consultó la lista de cachés en controllerchange, cuando el nuevo trabajador aún podía estar en activación. Se conserva la observación transitoria y se exige la limpieza al llegar a activated.|
|[49746397703](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49746397703)|FALLIDO|El servidor de ensayo devolvió HTTP 304 al sustituir sw.js dentro del mismo segundo. Se conserva la marca histórica de los archivos extraídos.|
|[49746859427](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49746859427)|FALLIDO|El giro con puntero capturado no se observó en Chromium sin pantalla. Se separó el movimiento absoluto del relativo con Xvfb y se mantuvo el control del ángulo.|

## Fronteras y colisiones

El primer acto comprueba 16.384 patrones de decisión por 15 posibles cantidades de señales. El segundo comprueba 65.536 patrones de informes por cuatro combinaciones de umbral del archivo, con 3 o 4 expedientes y 2 o 3 entidades. Son 507.904 evaluaciones independientes. No es el producto cartesiano de los dos actos ni una simulación de todas las rutas que conducen a esos estados.

|Resolución|Evaluaciones que la seleccionan|
|---|---:|
|Archivo preservado|848|
|Testigo de la noche|21.217|
|El condado guarda silencio|126.555|
|La patrulla sin nombre|90.090|
|La señal te ha encontrado|7.050|
|El archivo del horizonte|137|
|La conspiración bajo reserva|105.195|
|El condado que se borró|156.812|

Las frecuencias dependen del muestreo. No representan probabilidades de juego. Se compararon el título, la etiqueta accesible y la imagen de ocho resoluciones preparadas.

La búsqueda en anchura prueba 62 recorridos hacia objetivos concretos, con radio peatonal 0,32 y validación de vértices y puntos medios. Incluye seis interiores urbanos, nueve del condado, habitaciones laterales, puntos de distrito y tres espacios del Otro Lado. El número de rutas no es un recuento de habitaciones. La comprobación de la habitación 12 usa teclas desde recepción, interacción y recarga.

La comparación local contra DEV11 examinó 277.368 muestras por versión a paso 0,1 en cripta, taller, observatorio y motel con radios 0,32 y 1. Se contabilizaron 2.686 muestras adicionales obstruidas tras la primera ampliación y cero adicionales tras la recuperación. El resultado se repitió en 2e8f272. Los conjuntos se comparan después de aplicar la recuperación en cada versión. No implica que se hayan probado todos los valores continuos de coordenadas. El navegador añade 18 recuperaciones de posición, 16 ciclos de reimportación y cinco entradas inválidas. El paquete conserva el resumen en Evidencias/migration-grid.json.

## Cómo repetir

Usar un clon con historial completo en un equipo Linux aislado con Xvfb, xauth y libXtst y seguir los pasos de .github/workflows/native-pages.yml. El comparador necesita el commit 622f66a y la prueba de actualización extrae los archivos reales de c71f79f y c8a6058. Desde la raíz, en Linux con Python 3.12 y Node, ejecutar cada proceso sin colisiones de puerto. Conservar los JSON y PNG antes de repetir una prueba que use los mismos nombres.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install playwright==1.51.0
python -m playwright install --with-deps chromium firefox webkit
node --check sw.js
python tests/native_web.py
python tests/visual_compare.py
python tests/final_qa.py
python tests/acceptance_qa.py
python tests/device_qa.py
python tests/engines_qa.py
python tests/interiors_qa.py
python tests/horror_qa.py
python tests/narrative_qa.py
python tests/patrol_qa.py
python tests/display_qa.py
NP404_ISOLATED_XVFB=1 xvfb-run -a python tests/update_qa.py
for branch in archive witness silence nameless signal; do
  NP404_ROUTE="$branch" python tests/traversal_qa.py || exit 1
  mkdir -p "results/$branch"
  mv qa-route-report.json visual-route-*.png "results/$branch/"
done
for duration in 120 600 7200; do
  NP404_SOAK_SECONDS="$duration" python tests/extended_qa.py || exit 1
  mv qa-extended-report.json "qa-extended-$duration-report.json"
done
```

## OMEGA-404 v2.1 aplicado a esta revisión

|Protocolo|Aplicación y límite|
|---|---|
|FIRST-PRINCIPLES-404|El agente debe llegar, documentar, decidir y recuperar su partida. Cada etapa tiene una comprobación separada.|
|COMBINATORIAL-404|Se barren los patrones binarios por acto, los límites del archivo y las combinaciones de región, noche y cordura.|
|ADVERSARIAL-404|Se rechazan JSON roto, versión incompatible, tamaño excesivo, posiciones no finitas y registros inválidos. Se provoca una excepción de cuota.|
|VERIFICATION-404|Se comparan el árbol Git y los bytes de la build con la rama. Se exige un resultado comprobable por afirmación.|
|CAUSAL-404|Se aíslan el punto inicial que desplazaba vegetación, las nuevas paredes y el reloj de muestreo. Se conserva la incertidumbre sobre la pérdida de contexto.|
|BAYESIAN-404|La confianza en la navegación aumenta con colisiones, interacción y recorrido continuo. Una observación en CI no permite inferir una probabilidad de éxito en móvil.|
|SYSTEMS-404|La migración se prueba con guardado, obstáculos, cachés y recarga. El director se contrasta con operaciones y refugios.|
|OPTIMIZATION-404|Se mide el mundo dibujado junto a la cadencia del navegador. Se limita la caché y el trabajo durante las pausas.|
|ITERATIVE-404|Cada fallo conserva su referencia. Los cambios se integran en la misma rama y vuelven a someterse a la matriz.|
|COUNTERFACTUAL-404|Se comprueba el acto II sin avisos previos, entrada alternativa Canvas, falta de red y recuperación tras un guardado fallido.|
|UNCERTAINTY-404|Se separan mediciones virtuales, revisión editorial, acceso físico y decisiones comerciales.|
|RESILIENCE-404|Hay referencia estable de main, copia JSON, recuperación de obstáculos y un plan de reversión.|
|QA-404|Pruebas fuera del runtime en tests/. El paquete jugable no contiene interfaces de teletransporte para ensayos.|
|REGRESSION-404|Se conservan las baterías de base, las comparaciones de 0.8 y los artefactos de DEV9 a DEV11 como referencias históricas.|
|EVIDENCE-404|Se guardan JSON, imágenes directas del juego, identificadores de ejecución y hashes. Los logs técnicos conservan sus códigos originales.|
|INDEPENDENT-404|Un agente de revisión distinto de los autores de los módulos elaboró la prueba de aceptación. Hubo interrupción antes de una firma de revisión. La integración y la valoración editorial las realiza el mismo equipo asistido. No hay auditor independiente externo ni aceptación humana.|
|RELEASE-404|La PR no despliega. La aprobación exige cerrar la matriz física, la revisión de derechos y la aceptación del recorrido.|
