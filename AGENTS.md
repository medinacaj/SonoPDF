# SonoPDF — instrucciones obligatorias para agentes

Este archivo obliga a **todo agente** (Claude, Codex u otro) y a cualquier persona que trabaje en el proyecto. Por encima de él solo están las instrucciones explícitas del propietario (@medinacaj) dadas en la tarea actual.

**El repositorio es la fuente oficial de continuidad.** Ningún chat, memoria personal del agente ni repositorio externo sustituye lo que está aquí. Si algo solo existe en una conversación, no existe para el siguiente agente: hay que registrarlo en el repositorio.

| Documento | Para qué sirve |
|---|---|
| [`docs/MEMORIA_OPERATIVA.md`](docs/MEMORIA_OPERATIVA.md) | Estado vigente, trabajo en curso, cambios pendientes, bloqueos, última sesión y siguiente acción |
| [`docs/DECISIONES.md`](docs/DECISIONES.md) | Decisiones confirmadas del producto y del proceso (no se reabren) |
| [`docs/CRITERIOS_FUNCIONALIDAD_REAL_Y_FIXTURES.md`](docs/CRITERIOS_FUNCIONALIDAD_REAL_Y_FIXTURES.md) | Norma transversal: funcionalidad real, fixtures y entornos |
| [`docs/ESTADO_GITHUB_AUTO.md`](docs/ESTADO_GITHUB_AUTO.md) | Snapshot automático de GitHub (puede estar desactualizado; no editar a mano) |
| [`README.md`](README.md) | Qué es SonoPDF, cómo ejecutarlo y probarlo |
| [Issue #2](https://github.com/medinacaj/SonoPDF/issues/2) | Auditoría abierta con los pendientes de QA |

## 1. Antes de empezar (obligatorio)

1. **Sincronizar:** `git fetch origin`, `git status` y revisar ramas y PR abiertos (`git ls-remote --heads origin` o la lista de PR en GitHub).
2. **Leer** `docs/MEMORIA_OPERATIVA.md` completo: estado, cambios pendientes, bloqueos y siguiente acción.
3. **Leer** `docs/DECISIONES.md`: lo marcado como confirmado no se discute ni se rehace.
4. **Comprobar en vivo** el issue #2 y la CI del SHA actual de `main`. `ESTADO_GITHUB_AUTO.md` es solo un indicio.
5. **Si la memoria y el repositorio no coinciden, manda el repositorio** (código, historial de Git, PR y CI). Corrige la memoria como parte de la tarea.

## 2. Durante el trabajo

- **Continuar sin duplicar:** antes de crear algo, busca ramas, PR o documentos que ya lo traten y amplíalos o intégralos. No abras un segundo PR para lo mismo.
- **Respetar las decisiones confirmadas.** Solo cambian por instrucción expresa del propietario, y el cambio se registra en `docs/DECISIONES.md` con fecha y origen.
- **Cambios mínimos:** no modificar funcionalidades que la tarea no pide. Conservar los `id` y textos accesibles que usan las pruebas (`#play`, `#speed`, `#voice`, `#progress`, `#file-input`, `#reading-text`, `#page-select`, botones «Reproducir», «Pausar», «Probar con un ejemplo», «Ayuda»).
- **Cambios visuales:** enseñar capturas u opciones al propietario y esperar su elección antes de publicar (decisión D-09).
- **Nunca dejar trabajo solo en el contenedor o en el chat:** todo cambio va en un commit dentro de una rama subida a GitHub, aunque esté incompleto. El estado incompleto se documenta en la memoria.

## 3. Al terminar cada tarea (obligatorio, también si queda a medias)

Actualizar `docs/MEMORIA_OPERATIVA.md` en el mismo PR o commit que el trabajo:

- [ ] **Estado verificado:** solo hechos comprobados, con fecha y SHA o enlace a la ejecución.
- [ ] **Última sesión:** fecha, tarea, rama, PR y SHA.
- [ ] **Pruebas realizadas:** comando exacto y resultado real (aprobadas/fallidas). Lo no ejecutado se escribe como «no ejecutado» y se explica por qué.
- [ ] **Bloqueos:** qué impide avanzar y quién puede desbloquearlo.
- [ ] **Cambios pendientes:** ramas o PR sin fusionar, trabajo incompleto y archivos afectados.
- [ ] **Siguiente acción concreta:** un paso ejecutable, con responsable (propietario o agente).

Además:

- Toda decisión nueva del propietario se añade a `docs/DECISIONES.md`.
- Si cambia algo visible para quien usa la app o la desarrolla, se actualiza `README.md`.
- La memoria guarda **solo el estado vigente**: se reemplaza, no se acumula. La historia queda en Git (D-11).

## 4. Flujo de trabajo autorizado

- **Una rama por tarea**, con el nombre `tipo/descripcion-AAAAMMDD` (por ejemplo `fix/voz-ios-20261024`), y un PR hacia `main`.
- **Fusionar o publicar en `main` requiere la aprobación expresa del propietario** (D-10). Cada push a `main` vuelve a publicar la web en GitHub Pages.
- Mensajes de commit en español, con el prefijo `feat:`, `fix:`, `docs:`, `style:`, `test:`, `ci:` o `chore:`. Un commit que solo toca documentación puede llevar `[skip ci]`.
- Prohibido reescribir el historial de `main`, hacer force-push sobre ramas ajenas, desactivar o saltarse pruebas, o publicar secretos o datos personales.
- **CI verde no equivale a verificación en dispositivos reales** (voz, iPhone, lectores de pantalla): se registra por separado.

## 5. Comandos de verificación

```sh
python3 -m http.server 8765 --bind 127.0.0.1 --directory dist   # servir la app
node --test tests/*.test.mjs                                    # lógica y regresiones (Node 22)
python3 -m unittest discover -s tests -p 'test_project_memory.py'
python3 tests/browser_qa.py        # Chromium E2E; usa /usr/bin/chromium, pymupdf y playwright
python3 tests/browser-privacy.py   # PDF local, privacidad de red y responsive
```

Las dos pruebas de navegador necesitan el servidor anterior en marcha. En CI se ejecutan `verify-and-pages.yml` (Node y publicación) y `browser-qa.yml` (`browser-privacy.py`).

## 6. Trato con el propietario

- Escribir en español, con pasos sencillos y sin jerga. El propietario suele probar desde un iPhone con Safari.
- Antes de afirmar que algo funciona en su dispositivo, pedirle que lo pruebe. Indicar qué no se pudo verificar.
- No exponer su correo ni otros datos privados en el repositorio.
