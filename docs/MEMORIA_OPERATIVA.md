# SonoPDF — memoria operativa vigente

**Revisión:** 2026-12-27 · **Base:** `main` en `8104f82` · **Fuente única:** este repositorio.
Este archivo guarda **solo el estado vigente** y se reemplaza en cada tarea (D-11). La historia está en `git log`, en los PR y en el [issue #2](https://github.com/medinacaj/SonoPDF/issues/2). El protocolo obligatorio está en [AGENTS.md](../AGENTS.md).

## Orden para continuar

1. Leer [AGENTS.md](../AGENTS.md), [DECISIONES.md](DECISIONES.md) y [CRITERIOS_FUNCIONALIDAD_REAL_Y_FIXTURES.md](CRITERIOS_FUNCIONALIDAD_REAL_Y_FIXTURES.md).
2. Comprobar **en vivo** las ramas, los PR, el issue #2 y la CI del SHA actual. [ESTADO_GITHUB_AUTO.md](ESTADO_GITHUB_AUTO.md) puede estar desactualizado.
3. Distinguir entre código implementado, CI aprobada, web publicada y verificación en un dispositivo real. No inventar pruebas ni porcentajes.
4. Retomar la **siguiente acción** de este archivo. Al terminar, actualizarlo como indica AGENTS.md §3.

## Estado verificado

| Ámbito | Estado | Evidencia |
|---|---|---|
| Web publicada | https://medinacaj.github.io/SonoPDF/ desde `main` mediante GitHub Pages. El código de la app en `main` no ha cambiado desde `e8e7ffa` (15/11). | Último «Verificar y publicar» en `main`: success, run [`46236224281`](https://github.com/medinacaj/SonoPDF/actions/runs/46236224281) (29/11, SHA `7bca74a`). Los commits posteriores solo actualizan el snapshot automático. Desde este entorno no se puede abrir github.io. |
| Funciones | Lectura en voz alta de PDF con texto (≤ 30 MB) mediante PDF.js en el navegador; voz y velocidad (menú 0,5×–2×); barra de progreso continua; fragmentos y páginas; posición guardada; ejemplo integrado; modo oscuro automático con botón; aviso accesible si no se puede guardar el progreso; firma del autor. | `dist/`, D-01…D-08 |
| Pruebas automáticas | En la rama `aj/project-thread-oplhtu`: Node 39/39, unittest de memoria 2/2, `browser_qa.py` y `browser-privacy.py` superadas. En `main`: Node 32/32. | Ejecución local del 27/12. La CI del PR se consulta en el propio PR. |
| Voz en iPhone | **No confirmada.** El 24/10 el propietario informó de que no sonaba. Se publicó la corrección `571a277` (D-08), pero el propietario no ha confirmado si ahora funciona. | Conversación del 24/10 |
| Primer P1 del issue #2 (PDF variados) | Comprobado en Chromium con PDF **generados para la prueba**: contraseña (RC4, AES-128 y AES-256), permisos restringidos, 28 MB, más de 30 MB (rechazado), 1500 páginas, español, ruso, griego, chino y japonés. Se corrigió la lectura en chino y japonés (pendiente de fusionar). **Sin comprobar:** PDF reales del propietario, coreano y árabe. | `tests/browser-privacy.py`, `tests/reader-core.test.mjs`, [AUDITORIA-WEB-2026-11-15.md](AUDITORIA-WEB-2026-11-15.md) |
| Resto de QA manual (issue #2) | Pendiente: lectores de pantalla, voces y dispositivos físicos, WCAG completo. | [AUDITORIA-WEB-2026-11-15.md](AUDITORIA-WEB-2026-11-15.md) |
| Protección de `main` | `protected: false` (comprobado el 14/11). Configurarla depende del propietario. | Issue #2 |

**Decisión de referencia [CONFIRMADO]:** el PDF se procesa en el navegador. No se envían documentos a un servidor sin necesidad técnica y sin permiso.

## Trabajo en curso y cambios pendientes

- **Pendiente de fusionar:** el PR de la rama `aj/project-thread-oplhtu` (PDF en chino y japonés, y pruebas de PDF protegidos y grandes). Necesita la aprobación del propietario (D-10); al fusionarlo se publica la web.
- **Abierto:** [PR #12](https://github.com/medinacaj/SonoPDF/pull/12) (plantilla de issue en Markdown), sin relación con lo anterior.
- **Observado en el código, sin corregir:** las palabras cortadas con guion a final de línea se leen partidas («lec- tura»), y la voz no cambia sola según el idioma del PDF: hay que elegirla en Ajustes.
- **Ramas remotas ya fusionadas que se pueden borrar:** `diseno-colorido`, `modo-oscuro`, `codex/fix-storage-warning-20261114`, `codex/sonopdf-browser-privacy-qa-20261115`, `codex/sonopdf-error-recovery-qa-20261115`, `chore/project-memory-sync-20261119`, `docs/decentralized-continuity-20261120`, `docs/memoria-permanente-20261128` (PR #9, fusionado), `docs/memoria-post-merge-20261128` (PR #10, fusionado), `codex/registro-actualizaciones-20261129` (PR #11, fusionado) y `docs/readme-continuidad-20261121` (PR #8, cerrado; su contenido está en `main` vía #9). Comprobado el 28/11 (las de los PR #10 y #11, solo por el estado del PR): no contienen trabajo pendiente.
- No hay cambios locales sin subir.

## Bloqueos

- **Pruebas en dispositivos reales** (voz en iPhone, lector de pantalla): solo puede hacerlas el propietario o alguien con el dispositivo.
- **Entorno cloud de los agentes:** el proxy corta `git push --delete`, así que borrar ramas remotas lo hace el propietario en *github.com/medinacaj/SonoPDF/branches*. Tampoco se puede abrir `medinacaj.github.io` para comprobar la web publicada.
- **Protección de rama:** pendiente de la decisión del propietario.

## Siguiente acción concreta

1. **Propietario:** revisar y fusionar el PR de `aj/project-thread-oplhtu`.
2. **Propietario:** en el iPhone, sin el modo silencio, abrir la web, pulsar «Probar con un ejemplo» → «Reproducir» y confirmar si suena la voz. Después, abrir uno o dos PDF propios.
3. **Agente siguiente:** con esa respuesta, actualizar la fila «Voz en iPhone». Si no suena, depurar `dist/reader-core.mjs` y `dist/app.mjs` (voces de iOS y `voiceschanged`) en una rama nueva con pruebas de regresión. Después, continuar con el segundo P1 del issue #2 (reproductor, teclado y accesibilidad).

## Última sesión

- **Fecha:** 2026-12-27 · **Agente:** Claude Code (sesión cloud) · **Rama:** `aj/project-thread-oplhtu` · **Base:** `8104f82`.
- **Tarea:** primer P1 del issue #2 (PDF variados). Fallo confirmado y corregido: en chino y japonés los fragmentos se cortaban a mitad de frase y la duración salía muy baja (5 segundos para unos 500 caracteres). Tampoco se parten ya emojis ni ideogramas raros al cortar un texto sin espacios.
- **Archivos:** `dist/reader-core.mjs`, `dist/app.mjs`, `tests/`, `.github/workflows/browser-qa.yml` (rutas que activan la prueba).
- **Pruebas:** `node --test tests/*.test.mjs` 39/39; `python3 -m unittest discover -s tests -p 'test_project_memory.py'` 2/2; `python3 tests/browser_qa.py` superada; `tests/browser-privacy.py` superada con el Chromium preinstalado (falla con el código anterior, como se esperaba). En español, ruso y griego los fragmentos y el número de palabras son idénticos a los de antes en los PDF probados.
- **No ejecutado:** voz real, iPhone y lectores de pantalla (requieren dispositivo).
- **Bloqueos:** los indicados arriba. Ninguno nuevo.
- **Siguiente acción:** la indicada arriba.

## Independencia

Ningún paso requiere consultar, sincronizar ni actualizar un repositorio central de coordinación (D-12). Las decisiones explícitas posteriores del propietario prevalecen y se registran en `DECISIONES.md`. Las acciones automáticas solo actualizan `ESTADO_GITHUB_AUTO.md`: no sobrescriben decisiones ni inventan estados de producción.
