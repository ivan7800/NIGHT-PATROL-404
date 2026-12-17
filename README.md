# NIGHT PATROL — 404 · The Blackwood Files

**Definitive Edition 5.0 · Release Candidate** · Blackwood County, 1987.

Al empezar el turno, Central pregunta por una unidad que no regresó. Su indicativo coincide con el de tu coche. Conduce, para en el arcén y comprueba los avisos a pie. Lo que entregues en comisaría decidirá qué recuerda el condado.

La campaña reparte treinta noches entre dos actos. Hay cinco desenlaces en el expediente de la noche 14 y tres al cerrar la investigación UMBRAL en la 30. También hay entrenamiento, patrulla libre y Endless Night. La duración real de la campaña sigue sin medir.

## Jugar

Extrae el paquete completo y sigue [las instrucciones de arranque](qa/PREVIEW.md) en la carpeta Jugar. En una copia del repositorio con Python 3.9 o posterior, ejecuta desde la raíz lo siguiente.

```sh
python3 -m http.server 8404 --bind 127.0.0.1
```

En Windows puedes sustituir `python3` por `py -3`. Abre <http://127.0.0.1:8404/>. La [web pública](https://ivan7800.github.io/NIGHT-PATROL-404/) sigue la rama main y puede contener una versión anterior. Exporta una copia de la campaña antes de cambiar de entorno.

- [Manual de patrulla y controles](MANUAL.md)
- [Cambios de esta edición](RELEASE-NOTES.md) · [Historial](CHANGELOG.md)
- [Registro de procedencia y licencias](LICENSES.md)
- [Auditoría, evidencias y riesgos](DEFINITIVE-EDITION.md) · [Publicación y reversión](PUBLICACION.md)

## Desarrollo y revisión

El juego se ejecuta en el navegador. El HTML contiene motor, arte procedural, historia y síntesis Web Audio. El manifiesto, el trabajador de servicio y tres iconos completan el paquete estático. No hay compilación ni servidor de partidas. Las pruebas usan Python y Playwright. La comparación visual histórica requiere un clon Git completo.

Revisa la [PR de integración](https://github.com/ivan7800/NIGHT-PATROL-404/pull/29) y sus [comprobaciones](https://github.com/ivan7800/NIGHT-PATROL-404/pull/29/checks). La aceptación humana y de dispositivos físicos sigue pendiente. Los documentos que llevan números de versiones anteriores se conservan como antecedentes.

## Beyond the Blackwood 6.0
Desarrollo en la rama `beyond-blackwood-6`. El archivo de frecuencias se abre desde Pausa; los cuatro expedientes son opcionales y se incorporan a la campaña de 30 noches. Consultar [BEYOND-BLACKWOOD.md](BEYOND-BLACKWOOD.md) para controles, evidencias y requisitos pendientes. La publicación 5.0 permanece separada.
