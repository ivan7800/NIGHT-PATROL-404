# NIGHT PATROL — 404 · The Blackwood Files · 5.0 RC

Extrae todo el paquete en una carpeta nueva. Abre un terminal dentro de la carpeta que contiene este documento y el archivo index.html. El servidor requiere Python 3.9 o posterior.

- En Windows usa `py -3 serve-preview.py`.
- En Linux usa `python3 serve-preview.py`.
- Si no se abre el navegador, visita <http://127.0.0.1:8404/>. Cierra el servidor con Ctrl+C. El servidor solo escucha en el propio equipo. El parámetro `--port 8405` permite resolver un conflicto de puerto.
- Si WebGL falla, prueba <http://127.0.0.1:8404/?renderer=canvas>. Para reducir la carga selecciona el perfil bajo.
- Elige Entrenamiento interactivo o Nueva campaña. En la primera noche conduce despacio hacia el restaurante, frena, baja con E, camina hasta la evidencia y pulsa F. Esc abre la pausa.
- Las partidas dependen del navegador, perfil, dirección y puerto. Antes de importar, exporta la campaña en Copias de seguridad y conserva el original. Endless Night tiene su propio registro. Cambiar de puerto o usar Pages separa los guardados.
- Para ensayar sin conexión carga primero el sitio mediante HTTP local, espera a la instalación del Service Worker y vuelve a abrir la misma dirección. El archivo abierto con doble clic no permite validar la PWA.

Anota equipo, resolución, navegador, versión, pasos, resultado y evidencia en acceptance-checklist.csv. El identificador de BUILD.txt puede ser el commit temporal de integración de la PR. No publiques partidas personales. La candidata está pendiente de aceptación física.
