# Publicación y reversión

**Decisión de esta entrega · BLOQUEADO**. Se mantiene la PR de integración como borrador. El paquete de prueba funciona en un origen local, independiente de Pages. La rama de desarrollo es blackwood-definitive-final. La referencia de recuperación de partida es backup-main-c71f79f, commit c71f79fb158c6ae3d9013346c8d16e3f82a89a53.

## Antes de autorizar una fusión

1. Revisar la diferencia de la PR contra el main actual, comprobar que el respaldo apunta al commit indicado y conservar el SHA anterior al despliegue. Si main ha avanzado, integrar solo lo necesario, preservar sus aportaciones y repetir las pruebas sobre la combinación.
2. Exigir los resultados de la matriz Native Web, del recorrido de campaña y de la ejecución prolongada para el mismo juego. Tras cualquier cambio de runtime, repetir los ensayos y actualizar la versión de caché en sw.js y el control correspondiente de tests/native_web.py.
3. Guardar los artefactos, verificar las sumas del paquete y completar qa/acceptance-checklist.csv por dispositivo. Exigir revisión humana de arte, sonido, narrativa, accesibilidad y recorrido integral, confirmación de derechos y cero defectos críticos o graves conocidos. Registrar aceptación explícita y resolución de incidencias.
4. Si todo se cumple, pasar el borrador a revisión y fusionar por PR controlada. Las PR acumulativas anteriores no deben volver a aplicarse sobre esta integración. Conservar el padre y SHA resultantes.

## Comprobar el despliegue

El workflow native-pages.yml ejecuta las pruebas antes de construir dist. Solo una subida a main habilita el despliegue. La definición de Godot se conserva inactiva porque faltan sus fuentes de exportación. La prueba de dos horas se lanza en la rama candidata al cambiar el juego o el ensayo. El recorrido continuo se lanza al cambiar el HTML o su prueba. Ambos son controles adicionales a la matriz de la PR y requieren revisión explícita.

Una vez publicado, verificar el trabajo deploy del commit exacto y el contenido de [Pages](https://ivan7800.github.io/NIGHT-PATROL-404/). Comparar las sumas del HTML, manifiesto, iconos y sw.js con el artefacto. Usar un perfil limpio y otro con la edición previa. Confirmar que el controlador corresponde a /NIGHT-PATROL-404/sw.js, la caché antigua desaparece y la edición correcta abre en línea y sin conexión. Probar nueva partida, conducción, pausa, continuar, exportación, restauración y paso a la noche 2. Conservar evidencia antes de cerrar.

## Si hay una regresión

- Antes de la fusión, detener la aprobación y conservar rama y evidencias. No hay que tocar Pages por una incidencia de la candidata.
- Si ya se fusionó, pausar otros despliegues. Guardar el SHA que falla y el último comprobado. Crear una rama desde el main actual. Revertir el commit de integración en una PR nueva. Para un merge con main como primer padre, usar `git revert -m 1 SHA_DEL_MERGE`. Para una fusión condensada, usar `git revert SHA_DEL_COMMIT`. Revisar conflictos y preservar los cambios independientes posteriores.
- Usar la referencia de respaldo para cotejar archivos, sin restablecer por la fuerza la rama compartida. Cambiar el identificador de caché de la reversión para evitar una copia parcial y adaptar la comprobación correspondiente. Ejecutar nuevamente las pruebas y revisar el cambio antes de fusionar.
- Probar la vuelta desde un perfil actualizado, con conexión, después de cerrar las demás pestañas. Comprobar que la PWA queda bajo el controlador anterior y que abre sin conexión. No borrar el almacenamiento de los jugadores. Si una copia nueva contiene campos incompatibles, conservarla y recuperar la exportación anterior a la actualización en un perfil aparte. Documentar la pérdida potencial de avances posteriores.
