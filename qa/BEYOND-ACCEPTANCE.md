# Aceptación Beyond 6.0 — OMEGA-404 v2.1

17/12/2026. Candidata aislada de main. No GOLD.

| Control | Estado | Evidencia y limitación |
|---|---|---|
| Baseline exacta a4c176ca, siete suites y paquete sin despliegue | VERIFICADO | Run 49926084248; la base de PR sigue en 1b0e7c1e |
| Atmósfera en ambos motores | VERIFICADO | 20 capturas y cero errores (17058767231); revisión de WebGL, cámaras diferenciadas, avenidas similares |
| Campaña, finales, guardado y PWA de la baseline | VERIFICADO | Suites campaign/native/acceptance/systems, 17059630081; automatizado, incluye fixtures |
| Estabilidad baseline | VERIFICADO | 122,29 s y 602,41 s; SwiftShader, sin errores ni fases bajo umbral CI; no FPS físicos |
| Nuevos detalles y dinámicas | VERIFICADO | Lógica simulada: 290 piezas, 11 interiores, 64 poses, 11.520 pasos, tres superficies y tres dt, seis regresiones previas, 507.904 combinaciones adicionales |
| Revisión de render y controles del nuevo commit | PENDIENTE | tests/polish_qa.py; 8 escenas de criaturas, 11 interiores, cabina, teclado y audio en Chromium; sin ejecutable Chromium local |
| Regresión de siete suites del nuevo commit | PENDIENTE | Consultar checks de PR #30 y el SHA exacto; paquete solo si las siete suites se superan |
| Pruebas físicas Windows, Linux Mint, Steam Deck, Android, iPhone y mandos | BLOQUEADO | Sin dispositivos físicos; no se atribuye compatibilidad por emulación |
| Aceptación humana completa, escucha, revisión de ritmo, derechos heredados | BLOQUEADO | Requiere revisión externa, no sustituible por pruebas automáticas |
| Publicación en main | PENDIENTE | No fusionar por petición del usuario; conservar main como punto de retorno |

## Procedimiento de aceptación
1. Comprobar la cabecera de PR 30 y confirmar los siete jobs, capturas e informes del mismo commit.
2. Revisar las capturas a tamaño completo: legibilidad de criaturas EMF, ausencia de objetos fuera de lugar, contraste de interiores y fidelidad visual retro.
3. Probar teclado, mando y pantalla táctil: frenado seco/mojado, reversa, giros, salida del coche, seguimiento y retorno. Comparar control y sensación de peso con 5.0.
4. Escuchar en auriculares y altavoces: ruido de lluvia, recuperación tras el terror, pistas direccionales, faders, subtítulos y silencio adaptativo. Verificar picos y fatiga acústica.
5. Completar campaña humana y ocho finales según rutas relevantes; no computar teletransporte como campaña humana. Validar todas las operaciones opcionales, migraciones y copias.
6. Ejecutar soak de dos horas sobre esta candidata, medir rendimiento y memoria en dispositivos físicos, documentar licencias heredadas. Registrar cualquier incidencia.
7. Si falta una validación imprescindible, conservar Release Candidate. Revisar GOLD solo con aceptación independiente y autorización de publicación.

## Independencia y reversión
Desarrollo y pruebas de CI separados; las pruebas fueron diseñadas por el mismo desarrollador y no sustituyen aceptación independiente. Reversión: mantener main 1b0e7c1e y el commit a4c176ca como referencia funcional previa; no reescribir ramas. Si se detecta regresión, revertir el commit de pulido con un commit nuevo y volver a ejecutar la matriz.
