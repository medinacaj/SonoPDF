# SonoPDF — memoria operativa vigente

**Revisión:** 2026-11-28 · **Base:** `main` en `9d73aaa` · **Fuente única:** este repositorio.
Este archivo guarda **solo el estado vigente** y se reemplaza en cada tarea (D-11). La historia está en `git log`, en los PR y en el [issue #2](https://github.com/medinacaj/SonoPDF/issues/2). El protocolo obligatorio está en [AGENTS.md](../AGENTS.md).

## Orden para continuar

1. Leer [AGENTS.md](../AGENTS.md), [DECISIONES.md](DECISIONES.md) y [CRITERIOS_FUNCIONALIDAD_REAL_Y_FIXTURES.md](CRITERIOS_FUNCIONALIDAD_REAL_Y_FIXTURES.md).
2. Comprobar **en vivo** las ramas, los PR, el issue #2 y la CI del SHA actual. [ESTADO_GITHUB_AUTO.md](ESTADO_GITHUB_AUTO.md) puede estar desactualizado.
3. Distinguir entre código implementado, CI aprobada, web publicada y verificación en un dispositivo real. No inventar pruebas ni porcentajes.
4. Retomar la **siguiente acción** de este archivo. Al terminar, actualizarlo como indica AGENTS.md §3.

## Estado verificado

| Ámbito | Estado | Evidencia |
|---|---|---|
| Web publicada | https://medinacaj.github.io/SonoPDF/ desde `main` mediante GitHub Pages. El código de la app no ha cambiado desde `e8e7ffa` (15/11); el PR #9 fue solo documentación. | Último «Verificar y publicar» en `main` confirmado: success, run [`44596160530`](https://github.com/medinacaj/SonoPDF/actions/runs/44596160530) (19/11, SHA `71ff7ed`). **Tras fusionar el #9 (`9d73aaa`) no se observó todavía ninguna ejecución nueva en `main` (consulta del 28/11).** Desde este entorno no se puede abrir github.io. |
| Funciones | Lectura en voz alta de PDF con texto (≤ 30 MB) mediante PDF.js en el navegador; voz y velocidad (menú 0,5×–2×); barra de progreso continua; fragmentos y páginas; posición guardada; ejemplo integrado; modo oscuro automático con botón; aviso accesible si no se puede guardar el progreso; firma del autor. | `dist/`, D-01…D-08 |
| Pruebas automáticas | Node 32/32, unittest de memoria 2/2, `browser_qa.py` superada (14 comprobaciones), `browser-privacy.py` superada. | Ejecución local del 28/11 sobre `1e8c4da`; CI del PR #9 success en `c5c24dc` ([run `46144459135`](https://github.com/medinacaj/SonoPDF/actions/runs/46144459135)). Sobre `9d73aaa` no se han vuelto a ejecutar. |
| Voz en iPhone | **No confirmada.** El 24/10 el propietario informó de que no sonaba. Se publicó la corrección `571a277` (D-08), pero el propietario no ha confirmado si ahora funciona. | Conversación del 24/10 |
| QA manual (issue #2) | Pendiente: PDF reales variados (protegidos, grandes, de varios idiomas), lectores de pantalla, voces y dispositivos físicos, WCAG completo. | [AUDITORIA-WEB-2026-11-15.md](AUDITORIA-WEB-2026-11-15.md) |
| Protección de `main` | `protected: false` (comprobado el 14/11). Configurarla depende del propietario. | Issue #2 |

**Decisión de referencia [CONFIRMADO]:** el PDF se procesa en el navegador. No se envían documentos a un servidor sin necesidad técnica y sin permiso.

## Trabajo en curso y cambios pendientes

- **Fusionado el 28/11 por orden del propietario:** [PR #9](https://github.com/medinacaj/SonoPDF/pull/9) (squash, `9d73aaa`): `AGENTS.md`, `CLAUDE.md`, README, memoria y decisiones D-01…D-13.
- **Cerrado sin fusionar el 28/11:** [PR #8](https://github.com/medinacaj/SonoPDF/pull/8); su contenido está integrado en el #9.
- **Pendiente de fusionar:** el PR de esta actualización de memoria (rama `docs/memoria-post-merge-20261128`), que necesita la aprobación del propietario (D-10).
- **Ramas remotas ya fusionadas que se pueden borrar:** `diseno-colorido`, `modo-oscuro`, `codex/fix-storage-warning-20261114`, `codex/sonopdf-browser-privacy-qa-20261115`, `codex/sonopdf-error-recovery-qa-20261115`, `chore/project-memory-sync-20261119`, `docs/decentralized-continuity-20261120`, `docs/memoria-permanente-20261128` (PR #9, fusionado) y `docs/readme-continuidad-20261121` (PR #8, cerrado; su contenido está en `main` vía #9). Comprobado el 28/11: no contienen trabajo pendiente.
- No hay cambios locales sin subir.

## Bloqueos

- **Pruebas en dispositivos reales** (voz en iPhone, lector de pantalla): solo puede hacerlas el propietario o alguien con el dispositivo.
- **Entorno cloud de los agentes:** el proxy corta `git push --delete`, así que borrar ramas remotas lo hace el propietario en *github.com/medinacaj/SonoPDF/branches*. Tampoco se puede abrir `medinacaj.github.io` para comprobar la web publicada.
- **Protección de rama:** pendiente de la decisión del propietario.

## Siguiente acción concreta

1. **Propietario:** revisar y fusionar el PR de esta actualización de memoria.
2. **Agente:** comprobar en vivo si «Verificar y publicar» se ejecutó en `main` tras `9d73aaa`; si no hay ejecución, no asumir que Pages se republicó y avisar al propietario.
3. **Propietario:** en el iPhone, sin el modo silencio, abrir la web, pulsar «Probar con un ejemplo» → «Reproducir» y confirmar si suena la voz.
4. **Agente siguiente:** con esa respuesta, actualizar la fila «Voz en iPhone». Si no suena, depurar `dist/reader-core.mjs` y `dist/app.mjs` (voces de iOS y `voiceschanged`) en una rama nueva con pruebas de regresión. Después, continuar con el primer P1 abierto del issue #2.

## Última sesión

- **Fecha:** 2026-11-28 · **Agente:** Claude Code (sesión cloud) · **Rama:** `docs/memoria-post-merge-20261128` · **Base:** `9d73aaa`.
- **Tarea:** fusionar el PR #9 y cerrar el #8 (orden expresa del propietario) y actualizar esta memoria. Solo documentación; no se tocaron `dist/` ni las pruebas.
- **Pruebas:** no ejecutadas en esta tarea (solo cambia este archivo). Las últimas pruebas completas son las de `1e8c4da` (ver «Estado verificado»).
- **Bloqueos:** los indicados arriba. Ninguno nuevo.
- **Siguiente acción:** la indicada arriba.

## Independencia

Ningún paso requiere consultar, sincronizar ni actualizar un repositorio central de coordinación (D-12). Las decisiones explícitas posteriores del propietario prevalecen y se registran en `DECISIONES.md`. Las acciones automáticas solo actualizan `ESTADO_GITHUB_AUTO.md`: no sobrescriben decisiones ni inventan estados de producción.
