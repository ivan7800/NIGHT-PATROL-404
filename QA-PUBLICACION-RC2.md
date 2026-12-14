# OMEGA-404 v2.1 — Auditoría de publicación RC2 (2026-12-14)

## Evidencia ejecutada en el paquete adjunto

- CRC de ambos ZIP: sin errores. Proyecto: 101 archivos (100 incluidos en SHA256-PROJECT.txt, más el manifiesto), 77.522.351 bytes descomprimidos.
- SHA-256: 100/100 coincidencias.
- Recursos heredados assets/ y data/ comparados con el ZIP RC1: 32/32 idénticos.
- Python: verify_assets 21, verify_cinematic 26, verify_cosmic 17, verify_criminal 13, verify_experience 34, verify_interiors 30, verify_living 14, verify_quality 24, verify_release 18. Total 197/197; todos con código de salida 0.
- test_linux_runner.py: 10/10 con motor simulado.
- test_web_shell.py: WEB_SHELL_MOCK_OK en Chromium, código de salida 0; cargador, controles, cámara, menú, selección de archivo y pérdida de foco. No es una prueba de Godot.

## Bloqueos

- README.md del paquete, línea 119: derechos de distribución de los recursos heredados pendientes; no se ha asignado licencia comercial nueva. No se halló autorización documental en el ZIP. Los modelos GLB contienen un identificador de generador, no una licencia. Debe confirmarse procedencia y permiso de redistribución, incluidos los avisos correspondientes, antes de publicar los recursos en este repositorio público.
- Git directo: `git ls-remote` falló con `Could not resolve host: github.com`. El conector permite objetos Git con contenido suministrado como texto/base64, pero no acepta el ZIP local como entrada de archivo ni dispone de una acción de transferencia directa de sus bytes.
- Godot y plantillas no instalados; WebAssembly y pruebas GDScript no ejecutados.
- Antes de este commit, main solo contenía PUBLICACION.md; consulta de Actions: cero ejecuciones. Consulta de Pages rechazada por el conector. No se modificó configuración de Pages.
- Intento real de navegación con Chromium a https://ivan7800.github.io/NIGHT-PATROL-404/ : net::ERR_BLOCKED_BY_ADMINISTRATOR. Disponibilidad pública no verificada.

## Aceptación

VERIFICADO: integridad local, pruebas estáticas, pruebas simuladas. BLOQUEADO: derechos, transferencia completa, compilación, despliegue. PENDIENTE: ejecución GDScript, arranque WASM, jugabilidad, rendimiento, dispositivos físicos, revisión independiente y aceptación. No hay certificación GOLD ni publicación del juego. Este documento no contiene código ni recursos del juego.
