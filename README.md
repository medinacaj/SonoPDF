# SonoPDF · Lector de PDF en voz alta

Aplicación web en español para escuchar documentos PDF desde móvil y ordenador. El código original de Codex usaba el nombre provisional «A viva voz»; el producto se llama **SonoPDF**.

**Web publicada:** https://medinacaj.github.io/SonoPDF/ (GitHub Pages desde `main`).

> **Estado:** la migración del ZIP original está completa y verificada byte a byte. Pasan 39 pruebas de Node y las pruebas de Chromium con PDF local, y la CI de Pages está aprobada. Todavía falta QA manual con archivos reales variados, tecnología asistiva y dispositivos físicos (entre ellos, confirmar la voz en iPhone) antes de considerar completas la accesibilidad y la compatibilidad. El estado vigente está en [`docs/MEMORIA_OPERATIVA.md`](docs/MEMORIA_OPERATIVA.md).

## Funciones

Presentes en el ZIP original:

- Lectura en voz alta de PDF con texto seleccionable (hasta 30 MB).
- Voz y velocidad ajustables (0,5×–2×).
- Reproducir, pausar, avanzar, retroceder y seleccionar fragmentos.
- Recuperación de la última posición al volver a abrir el mismo PDF en el navegador.
- Ejemplo integrado para probar sin archivo.
- Procesamiento local con PDF.js, sin subir el PDF a un servidor de la aplicación.

Añadidas después (detalle en [`docs/DECISIONES.md`](docs/DECISIONES.md)):

- Diseño con los colores del PDF, optimizado para móvil, con el reproductor fijo abajo.
- Barra de progreso continua con tiempo estimado y salto al soltarla; menú de velocidades desde el reproductor.
- Modo oscuro automático, con botón luna/sol para elegirlo a mano.
- Corrección para que la voz suene en iPhone/Safari.
- Aviso accesible cuando no se puede guardar el progreso de lectura.
- PDF en chino y japonés: fragmentos por frases completas y duración estimada realista.
- Firma del autor en el pie, con enlace a LinkedIn.

## Ejecutar en local

Desde la raíz del repositorio:

```sh
python -m http.server 8765 --bind 127.0.0.1 --directory dist
```

Abrir http://127.0.0.1:8765 en un navegador moderno.

## Pruebas

```sh
node --test tests/*.test.mjs                                    # lógica y regresiones
python3 -m unittest discover -s tests -p 'test_project_memory.py'
python3 tests/browser_qa.py        # Chromium E2E (con el servidor local en marcha)
python3 tests/browser-privacy.py   # PDF local, privacidad de red y responsive
```

**Verificación:** suite Node y prueba Chromium con PDF local en GitHub Actions. Consultar la ejecución del commit vigente; no asumir que PDFs grandes, protegidos o escaneados han pasado un ensayo humano.

## Arquitectura

- `dist/app.mjs`: interfaz y preferencias.
- `dist/reader-core.mjs`: reproducción y fragmentación.
- `dist/pdf-loader.mjs`: validación y extracción.
- `dist/index.html` y `dist/styles.css`: interfaz.
- `dist/vendor/pdfjs`: PDF.js 6.4.299 y activos.
- `tests/`: pruebas de lógica, PDF y navegador.
- `scripts/vendor-pdfjs.py`: actualización verificada de dependencias.

## Privacidad y limitaciones

El PDF se procesa localmente; algunas voces del sistema pueden requerir servicios en línea. Las preferencias y últimas posiciones se almacenan localmente, sin guardar los PDF. No incluye OCR, exportación MP3 ni sincronización entre dispositivos. La reproducción con la pantalla bloqueada no está garantizada.

## Migración

Completada el 24/10/2026: todos los archivos del ZIP original están en el repositorio, verificados byte a byte. El propietario conserva el ZIP como respaldo. Detalle y verificaciones en [`docs/MIGRACION.md`](docs/MIGRACION.md).

## Continuidad del proyecto

**El repositorio es la fuente oficial de continuidad.** Cualquier agente o persona que retome el trabajo debe seguir el protocolo obligatorio de [`AGENTS.md`](AGENTS.md): recuperar el contexto, continuar sin duplicar, respetar las decisiones confirmadas y, al terminar, actualizar la memoria con las pruebas realizadas, los bloqueos y la siguiente acción.

- [`docs/MEMORIA_OPERATIVA.md`](docs/MEMORIA_OPERATIVA.md): estado vigente, cambios pendientes y siguiente acción.
- [`docs/DECISIONES.md`](docs/DECISIONES.md): decisiones confirmadas del producto y del proceso.
- [Issue #2](https://github.com/medinacaj/SonoPDF/issues/2): auditoría y QA pendientes.

CI verde o una demo no acreditan funcionamiento en dispositivos reales ni en producción: se verifican y registran por separado. Preservar los fixtures sintéticos, separar los entornos y no divulgar credenciales ni datos reales.
