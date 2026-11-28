# SonoPDF — decisiones y límites del producto

**Fuente de verdad:** decisiones de este archivo → issues/ADR del producto → PR, commit y pruebas GitHub del propio repositorio. **Actualizado:** 2026-11-28. Las notas anteriores se conservan como historia, no se presumen vigentes.

## Registro de decisiones confirmadas

Cada decisión la tomó o la aprobó expresamente el propietario (@medinacaj). Solo se cambia con una nueva instrucción suya: se edita la fila, se indica la fecha del cambio y se cita el PR. Para el procedimiento de los agentes, ver [AGENTS.md](../AGENTS.md).

| ID | Fecha | Decisión | Evidencia |
|---|---|---|---|
| D-01 | 2026-10-24 | El producto se llama **SonoPDF**. «A viva voz» era un nombre provisional del código de Codex. Las claves de `localStorage` `avv-settings` y `avv-positions` se mantienen para no perder posiciones guardadas. | commit `3e39fa4` |
| D-02 | 2026-10-24 | El repositorio es **público** y la app se publica en **GitHub Pages** desde `main`, con el origen «GitHub Actions» (`verify-and-pages.yml`). URL: https://medinacaj.github.io/SonoPDF/ | PR #1, run `40102774535` |
| D-03 | 2026-10-24 | La migración del ZIP original está **completa y verificada byte a byte**. Se conserva el `README.md` del repositorio en lugar del que traía el ZIP. | PR #1, [MIGRACION.md](MIGRACION.md) |
| D-04 | 2026-10-24 | **Diseño colorido con los colores del PDF**: rojo `#e5322d`, naranja, violeta y turquesa. Dos botones grandes de inicio (Elegir un PDF / Probar con un ejemplo), ilustración con pasos numerados y, en móvil, reproductor fijo abajo y botones compactos al abrir un documento. | commit `3ae2b1c` |
| D-05 | 2026-10-24 | **Barra de progreso continua**: avanza palabra a palabra, muestra el tiempo («0:37 / 0:45») y salta al soltarla. El botón «1× ▾» del reproductor abre un **menú de velocidades** (0,5×–2×) sincronizado con Ajustes. | commit `658a351` |
| D-06 | 2026-10-24 | **Firma del pie**: «Diseñado por @medinacaj 🎧 ↗», en una cápsula que enlaza a https://www.linkedin.com/in/medinacaj/ y se abre en una pestaña nueva. Sin logo de LinkedIn. Cápsula **oscura en el tema claro y clara en el tema oscuro**. Sustituye a «PDF con texto seleccionable · Sin registro», que ya se explica en Ayuda. | commits `67aa87c` → `d581ca2` |
| D-07 | 2026-10-24 | **Modo oscuro**: sigue al dispositivo y hay un botón luna/sol en la cabecera. Elegir el modo que ya usa el dispositivo vuelve al automático. Clave `sonopdf-theme`. Un script mínimo en `<head>` aplica el tema sin parpadeo. | commit `2cbf71e` |
| D-08 | 2026-10-24 | **Compatibilidad con iOS Safari**: no llamar a `speechSynthesis.cancel()` justo antes de `speak()` si no hay voz sonando, porque Safari descarta esa voz en silencio. Las pruebas de `reader-core` protegen este comportamiento. | commit `571a277` |
| D-09 | 2026-10-24 | **Proceso visual**: antes de publicar un cambio de diseño se enseñan capturas u opciones al propietario y se espera su elección. | instrucción del propietario («Muéstrame varias opciones para elegir antes de cambiar») |
| D-10 | 2026-10-24 → 2026-11-15 | **Publicación**: se trabaja en una rama con PR. Fusionar o publicar en `main` requiere la aprobación expresa del propietario, porque cada push a `main` publica la web. | En octubre, push directo a `main` aprobado por el propietario en cada caso; desde el 15/11, PR #3–#7 |
| D-11 | 2026-11-20 | **Memoria**: `MEMORIA_OPERATIVA.md` guarda solo el estado vigente. La historia queda en Git y en los PR. | commit `e5fc5f8` |
| D-12 | 2026-11-20 | **Independencia**: la continuidad vive en este repositorio y no depende de `medinacaj/ai-project-control`. | PR #7 |
| D-13 | 2026-11-28 | **Protocolo obligatorio para agentes** en [AGENTS.md](../AGENTS.md): recuperar el contexto, continuar sin duplicar, actualizar la memoria al terminar y registrar pruebas, bloqueos y siguiente acción. `CLAUDE.md` solo importa `AGENTS.md`. | este PR |

## Decisiones específicas

- **[CONFIRMADO]** Conservar las capacidades de procesamiento local de PDF que ya sean funcionales; no trasladar documentos privados a servidor por mera imitación de otro producto.
- **[PENDIENTE/REVISAR]** Validar el issue #2 y las auditorías del repositorio; no inferir producción ni funcionamiento a partir de una demo o CI.
- Los mecanismos de persistencia/backend aplican solo a funciones que realmente los necesiten.

## Criterios obligatorios del producto

- **[NO MODIFICAR]** Conservar fixtures y datos ficticios útiles. Los escenarios sintéticos y los mecanismos de reset deben quedar aislados de producción.
- **[NO MODIFICAR]** No presentar DEMO ni GitHub Actions/CI satisfactoria como prueba de despliegue, funcionamiento en hosting o autorización comercial.
- Para datos mutables, exigir UI funcional, API con permisos, persistencia real, errores, pruebas y auditoría según el riesgo; no sustituir procesos reales por botones decorativos.
- Separar desarrollo, staging y producción; verificar identidades de bases antes de ejecutar migraciones o limpiezas. Respaldos/restauración y rollback cuando corresponda.
- Reutilizar módulos existentes y registrar pruebas, SHA, entorno efectivamente verificado, pendientes y siguiente acción.
- No exponer credenciales, datos reales de clientes ni información privada en documentación pública.
- Las decisiones confirmadas se modifican solo mediante nueva instrucción expresa del propietario y registro revisado **en este repositorio**. El snapshot automático no puede cambiarlas.

## Independencia operativa

La continuidad de SonoPDF reside en este repositorio. La memoria local y `docs/ESTADO_GITHUB_AUTO.md` se consultan aquí, y este último puede estar desactualizado. No se exige leer, actualizar ni sincronizar `medinacaj/ai-project-control`. Las decisiones históricas de ese centro se migran por revisión humana, sin sobrescribir este archivo automáticamente.
