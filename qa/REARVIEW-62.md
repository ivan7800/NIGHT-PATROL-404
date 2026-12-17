# OMEGA-404 — Blackwood 6.2 / Retrovisor

Base recuperable: main `acc611b1eeb9bb47aed28bcafbe6d06fac04f5f3`.

El jugador detectó baja legibilidad. El retrovisor anterior estaba oculto a <=1110 px y en dispositivos de puntero grueso; representaba tráfico con puntos diminutos. La nueva vista 192 × 64 proyecta coordenadas reales del condado (superficie de carretera, árboles, edificios y tráfico). No replica el renderizador 3D completo. Límite: 8 Hz, 28 objetos ambientales, raster de suelo de 672 muestras por fotograma. La aparición dura hasta 14 s, se aproxima de 24,1 a 7 m, no es un perseguidor físico; conserva oclusión, exclusiones y desaparición al girar. No cambia la persistencia.

| Control | Estado |
|---|---|
| Proyección, selección, aproximación, giro, límite de objetos y ausencia de mutación del estado | VERIFICADO (VM Node) |
| Regresión de señales 6.1 | VERIFICADO (VM Node) |
| Retrovisor en cuatro tamaños de escritorio/táctil y píxeles de los faros, desaparición y HUD | IMPLEMENTADO; PENDIENTE de navegador CI |
| Ejecución local Chromium | BLOQUEADO (lanzador sin binario instalado) |
| Revisión artística de capturas reales | PENDIENTE |
| Rendimiento físico y aceptación humana | PENDIENTE |
| Publicación | PENDIENTE |

Separación entre código y pruebas automatizadas, sin revisor humano independiente. Reversión mediante revert del merge de esta PR; no requiere migrar partidas. Caché PWA versionada. Mantener main estable hasta controles obligatorios superados.
