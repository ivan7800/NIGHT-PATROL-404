# NIGHT PATROL — 404 · Publicación RC2

Repositorio destinado al proyecto Godot 4.5.1, edición Web / Windows / Linux. Candidata RC2, no GOLD.

## Estado inicial

- El paquete de fuentes RC2 existe fuera del repositorio. La presencia de este documento no implica que el código o los recursos hayan sido transferidos.
- Compilación WebAssembly, ejecución de las pruebas nativas y publicación de Pages pendientes de evidencia.
- Revisar derechos de distribución de los recursos heredados antes de transferirlos a un repositorio público. Conservar avisos y atribuciones.

## Despliegue

1. Subir los contenidos completos de la carpeta que contiene `project.godot` a `main`, incluidas `.github`, `.gitignore`, `assets`, `data` y `web`.
2. Configurar Settings > Pages > Source: GitHub Actions.
3. Ejecutar el workflow `web-pages.yml`; el modo `publish=false` genera una candidata para QA, y `publish=true` activa Pages tras las pruebas automatizadas. La aceptación de derechos y la revisión humana siguen siendo necesarias.
4. Confirmar el resultado de Actions y comprobar la página en un navegador real antes de anunciarla como jugable.

URL prevista: https://ivan7800.github.io/NIGHT-PATROL-404/

No se ha certificado la edición GOLD.
