# Compatibilidad · 5.0 RC

Entorno de integración de [GitHub Actions](https://github.com/ivan7800/NIGHT-PATROL-404/actions/runs/49747356011), Ubuntu 24.04 x86-64, Python 3.12 y Playwright 1.51.0. Ejecución sin interfaz de usuario visible. Cada fila tiene su propio alcance.

|Entorno|Estado|Alcance|
|---|---|---|
|Chromium 134.0.6998.35|VERIFICADO|Playwright en Linux con SwiftShader y ruta alternativa Canvas. Ver desglose en QA.md.|
|Firefox 135.0|VERIFICADO|Compilación Playwright en Linux. Arranque en Canvas, aceleración, frenada, salir, pausa, brillo, recarga y continuar.|
|WebKit 18.4|VERIFICADO|Compilación Playwright en Linux. Mismo recorrido breve con WebGL. Esta prueba no certifica Safari.|
|Teclado y botones de interfaz|VERIFICADO|Eventos del navegador, desplazamiento y acciones de expediente.|
|Giro con ratón en Xvfb|VERIFICADO|Captura del puntero, eventos del navegador, desplazamiento relativo en pantalla virtual Linux y comprobación del ángulo.|
|Actualización desde main y DEV11|VERIFICADO|Controlador activado, limpieza de caché antigua, cinco archivos sin conexión comparados mediante SHA-256, posición conservada, foco al pausar y volver con Enter.|
|Mando virtual|VERIFICADO|Ejes y botones simulados mediante Gamepad API, foco y navegación por menús.|
|Táctil emulado|VERIFICADO|Chromium, 390 × 844 y 844 × 390, controles compactos y expandidos.|
|PWA en HTTP local|VERIFICADO|Registro, control de ámbito, arranque sin red y restauración en subruta.|
|Windows 11 y Linux Mint|BLOQUEADO|No hay equipos con esos sistemas para comprobar drivers, atajos y modo de suspensión.|
|Steam Deck|BLOQUEADO|Faltan pantalla, Steam Input y medición de autonomía y temperatura.|
|Google Chrome, Edge y Safari comerciales|BLOQUEADO|No hay instalaciones disponibles de esas distribuciones para validación completa.|
|Android e iPhone|BLOQUEADO|Faltan navegación con los dedos, zonas seguras, audio autorizado, presión de memoria y rotación físicas.|
|Mando, teclado, ratón y pantalla táctil físicos|BLOQUEADO|Faltan latencia, zonas muertas reales y prueba de conectividad.|
|Instalación PWA en dispositivo y actualización desde Pages|PENDIENTE|Exige comprobar instalación gestionada por el navegador y la actualización de la versión desplegada.|
|Aceptación auditiva|BLOQUEADO|Se requieren altavoces y auriculares, además de un oyente humano.|

Guardar en la [lista de aceptación](acceptance-checklist.csv) el hardware, controlador gráfico, navegador, versión, perfil, resolución, método de medición, incidencia y captura. Probar primero en perfil aislado. Repetir con una partida anterior exportada. Ningún navegador de CI sustituye el ensayo de la plataforma correspondiente.
