# Auditoría de producto · The Blackwood Files 5.0 RC

## Base de comparación

La [matriz](REQUIREMENTS.md) conserva los identificadores, las sumas y los informes de las ramas previas. En la auditoría inicial se enumeraron los archivos versionados y se revisaron las entradas de juego y publicación, los ensayos y el historial de cambios. Las PR 25 a 28 son acumulativas. El árbol de main coincide con DEV7. La incorporación de main al extremo de DEV11 conservó su árbol completo. Se preservó una referencia recuperable. No se repitieron los parches de PR anteriores.

El principal riesgo técnico es la concentración del motor, las tablas, el renderizado y la interfaz en index.html. El archivo facilita la carga local y complica la revisión. El límite de 256 celdas del atlas deja dos disponibles. Antes de crecer más, conviene separar las tablas de contenido y generar el HTML de distribución de forma determinista. Se conserva la estructura original para evitar una migración simultánea de motor, formato de partida y publicación.

## Revisión narrativa con detalles de trama

|Noches|Lectura y criterio|
|---|---|
|1–2|June y Elias enlazan el restaurante y el motel con la segunda cucharilla. El registro y las fechas incompatibles enseñan a preservar la fuente.|
|3–4|Los golpes del padre del agente cambian el significado de la cama vacía. La carta de Ruth anticipa la firma y conecta con el hospital.|
|5–6|La respuesta de Daniel y el equipo de Nora introducen la alteración del orden temporal. La investigación ya afecta al agente.|
|7–8|La cinta y el huésped del motel recuperan lugares que ya conoce el jugador. El regreso tiene sentido, aunque la ruta se repite.|
|9–10|El reloj de Hale y la fotografía de Ruth acercan la investigación al cuerpo y a la identidad del protagonista.|
|11–12|El papel plegado y los relojes preparan el mapa del lago y la alteración de la frecuencia. La decisión documental resulta previsible.|
|13–14|El interfono y la grabación del padre cierran el primer arco. El punto de guardado conserva la posibilidad de empezar el segundo acto.|
|15–17|La firma de mañana recupera la cucharilla. La cabaña y el bosque piden pruebas distintas, un expediente y una imagen.|
|18–21|La campana, el mapa, el historial y la lápida introducen sonido, espacio e identidad clínica. Se distingue el hospital urbano del pabellón de distrito.|
|22–24|El álbum, la llamada de hace sesenta años y el segundo observador enlazan 1927 con 1987. Nora mantiene su función de testigo técnico.|
|25–27|Cambian la escala del horror y la distancia de observación. En la mina regresan los golpes. La estación de servicio devuelve un recuerdo del padre.|
|28–30|La prueba de carretera, el papel carbón y el archivo ponen a prueba conducción, memoria e investigación. Se puede cerrar bajo reserva. Los calcos recuperan conexiones sin inventar los avisos perdidos.|

Los cinco cierres del primer acto se distinguen por la evidencia preservada y las señales documentadas. Los tres del segundo dependen de informes contrastados, expedientes y criaturas. Son dos momentos de resolución con ocho láminas. La vuelta a una escena familiar cambia su significado, aunque se reconocen la plantilla de diálogo y la respuesta prudente en muchos casos. Revisión humana de ritmo y continuidad PENDIENTE.

## Valoración editorial provisional

Opinión de desarrollo a partir de código, texto, informes y capturas. No procede de un panel externo ni de una partida humana. Cada dimensión pesa lo mismo. Los apartados de sonido y rendimiento califican los controles técnicos observados, con alcance limitado por el entorno.

|Criterio|/10|Razón y límite|
|---|---:|---|
|Dirección artística|7,5|La portada, los cielos y las láminas comparten paleta. La escala y el volumen de algunos edificios aún parecen esquemáticos.|
|Atmósfera|8,0|Faros, luna, líneas telefónicas y niebla construyen una noche coherente. Se repite el encuadre frontal.|
|Horror cósmico|8,0|Los desfases de la voz, el tamaño del Titán y los objetos que recuerdan al padre sostienen la inquietud. La repetición puede hacer predecibles algunas señales.|
|Mundo|6,5|Los hitos ayudan a orientarse. El terreno plano y los tramos rectos reducen la sensación de viaje.|
|Exploración|7,0|La llave, la habitación y el albarán premian volver. Las balizas a veces resuelven demasiado pronto la búsqueda.|
|Conducción|6,5|Se diferencian firme y lluvia. El tráfico y el retrovisor son sencillos. Falta valorar el tacto en mando real.|
|Jugabilidad|7,0|Funciona la alternancia entre patrullar, caminar y examinar. Algunas acciones están escondidas en la pausa.|
|Investigaciones|7,5|Las dos orientaciones de radio y el acompañamiento añaden decisiones de posición. Se repite el patrón de dos balizas.|
|Narrativa|8,0|Los motivos regresan muchas noches después y tienen desenlace. La elección correcta de varios partes es demasiado evidente.|
|Personajes|7,0|June, Elias, Nora y el agente tienen motivos recurrentes. El gesto y la interpretación dependen mucho del texto.|
|Criaturas|7,5|La luz, la quietud, el encuadre y el equipo exigen distintas conductas. Los sprites aún muestran sus límites al acercarse.|
|Iluminación|7,5|El haz permite leer las marcas del asfalto. La proyección de sombras y los reflejos son aproximaciones.|
|Sonido|7,0|Mezcla, transiciones y señales espaciales programadas. Sin escucha crítica ni diálogo interpretado.|
|Interfaz|6,5|Jerarquía clara en portada y botones accesibles por foco. La pausa y el HUD ampliado siguen siendo densos.|
|Rendimiento|7,0|El control del repintado y las cachés reduce trabajo. Faltan tiempos de GPU y perfiles térmicos reales.|
|Estabilidad|7,5|Hay recuperación de posiciones y pruebas repetibles. Falta uso prolongado en equipos del público.|
|Accesibilidad|7,0|Brillo, reducción de efectos y subtítulos ayudan. Falta una evaluación con usuarios y ayudas técnicas.|
|Originalidad|8,0|El trabajo policial con documentos contradictorios da carácter propio al condado.|
|Rejugabilidad|7,0|Los informes y ecos admiten otras rutas. El itinerario central cambia poco.|
|Acabado comercial|6,0|Paquete reproducible y documentación de entrega. Quedan aceptación, catálogo de derechos y pruebas físicas.|

**Media editorial de 7,2/10.** El objetivo de 9,5 queda PENDIENTE. La siguiente mejora de mayor impacto sería variar el trazado y la composición de las rutas largas, seguida de una revisión de las decisiones demasiado obvias y pruebas de lectura del HUD en movimiento.
