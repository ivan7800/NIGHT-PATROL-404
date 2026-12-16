# Incidencias, riesgo y criterio de cierre

Las severidades expresan impacto potencial. Las pruebas sin realizar no cuentan como superadas. Una incidencia técnica identificada con el identificador de un trabajo conserva la evidencia de origen aunque la regresión posterior se haya superado.

## Registro de cambios correctivos

|ID|Impacto y evidencia inicial|Intervención y comprobación|
|---|---|---|
|01 · Regresión de arte|El ensayo de fachadas esperaba 24 piezas y ahora hay 48. Primera matriz 49740440223.|Se revisó la geometría y se comprobó la cuenta con el nuevo contenido. La prueba nativa de 49741169822 quedó VERIFICADO.|
|02 · Solapamiento|Un punto de inicio de la operación interfería con la exclusión de vegetación y se perdía una colocación determinista.|Se desplazó el inicio de la señal cuatro metros. Distribución de 1.934 objetos y regresión de operaciones en 49741169822, VERIFICADO.|
|03 · Táctil|Riesgo alto de que la radio tapase controles al expandir acciones o girar la pantalla.|El panel táctil participa en la distribución en vez de depender de una medida anterior. Prueba de rectángulos y pulsación en dos orientaciones, VERIFICADO en emulación.|
|04 · Coste de render|El perfil bajo alcanzó 83,4 ms de p95 en una fase del ensayo inicial frente al límite de 66,7.|Descarte de caras ocultas y menor frecuencia de repintado del mundo en Ahorro. Se comprueba también el número de dibujos, conservando el umbral anterior. Los 602,09 s de 49741169822 quedaron VERIFICADO.|
|05 · Migración|Riesgo alto de quedar en los muros de cripta y taller tras ampliar su perímetro, incluido el coche aparcado.|Recuperación solo dentro de esos perímetros y si hay colisión. Pruebas de copia, 18 recuperaciones y 16 repeticiones idempotentes, VERIFICADO en 49742953146.|
|06 · Temporización|Trabajo 153235723422, se perdió el contexto de la página en la medición de 30 s. La operación previa y las siete pruebas de aceptación habían terminado correctamente.|Se detectó una posible fase negativa si el primer timestamp era anterior a la llamada. Se inicia el reloj en el primer fotograma y se notifican excepciones. No se ha demostrado una causa única. Consultar nueva ejecución en QA.md.|
|07 · Repetición gráfica|En la primera revisión se veía el mismo coche en el mismo arcén de las nueve regiones.|Se limita esa aparición al pueblo y la carretera 404. El control de escenarios compara las nueve distribuciones de elementos.|
|08 · Riesgo de publicación|El workflow manual de Godot hacía referencia a fuentes y scripts ausentes.|Se conserva inactivo. Solo el flujo nativo puede desplegar desde main. El despliegue real queda PENDIENTE.|
|09 · PWA|Los trabajos 153241361855 y 153246965641 mostraron lectura prematura de cachés y una respuesta 304 al copiar archivos históricos.|Se espera al estado activado sin borrar ninguna caché desde la prueba. Se conservan las fechas Git de las versiones previas. VERIFICADO en 153250277029.|
|10 · Ratón|La prueba de giro sin pantalla agotó el plazo en 153248612037.|En una pantalla virtual aislada se midió el giro con eventos del navegador y con desplazamientos de X11, VERIFICADO en 153250277029. Se desconoce la causa exacta de la diferencia sin pantalla.|

## Pendientes que condicionan la publicación

|Prioridad|Estado|Criterio para cerrar|
|---|---|---|
|Alta · aceptación independiente|BLOQUEADO|Equipo externo debe revisar una ruta humana completa, los finales, accesibilidad, contenido sonoro y comportamiento en hardware. Registrar versión y evidencias.|
|Alta · soporte de dispositivos|BLOQUEADO|Adjuntar mediciones y capturas de la matriz de equipos, controles e instalación indicados en COMPATIBILITY.md.|
|Alta · derechos|BLOQUEADO|Acreditar titularidad y permisos del material heredado y definir términos de distribución.|
|Media · dirección visual|PENDIENTE|Reducir repetición de tramos rectos, aspecto prismático de locales y similitud entre salas. Seguir separando el mobiliario útil del fondo.|
|Media · interacción|PENDIENTE|Validar densidad de la pausa y legibilidad de controles ampliados en pantallas pequeñas. Revisar el equilibrio entre búsqueda libre y balizas.|
|Media · continuidad dramática|PENDIENTE|Revisar el ritmo con personas que no conozcan las respuestas. Evitar que la decisión más larga sea sistemáticamente la más convincente.|
|Media · mantenimiento|PENDIENTE|Vigilar capacidad del atlas, concentración de código y coste de carga. Revisar versiones de herramientas de CI antes de ampliar destinos.|
|Baja · opcionales|PENDIENTE|La edición incluye un retrovisor esquemático. Siguen fuera del alcance comprobado el relieve transitable avanzado, los túneles funcionales y las voces interpretadas.|

El cierre comercial exige repetir las pruebas tras cada corrección relevante. Esta relación recoge lo observado y las incertidumbres, sin certificar ausencia universal de defectos.
