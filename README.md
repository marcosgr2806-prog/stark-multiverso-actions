# Operación Multiverso - STARK-CI

[![STARK - Control del Multiverso](https://github.com/marcosgr2806-prog/stark-multiverso-actions/actions/workflows/stark-ci.yml/badge.svg)](https://github.com/marcosgr2806-prog/stark-multiverso-actions/actions/workflows/stark-ci.yml)

Proyecto educativo para aprender Git, GitHub Actions e integración continua (CI) a partir del multiverso de los Vengadores.

```bash
python multiverso.py                       # ejecutar el programa
python -m unittest discover -s tests -v    # ejecutar las pruebas
python generar_informe.py                  # generar informe_multiverso.txt
```

---

## 1. Datos del proyecto

| Campo | Valor |
|---|---|
| **Alumno** | Marcos Granjo ([@marcosgr2806-prog](https://github.com/marcosgr2806-prog)) |
| **Grupo** | _(completar)_ |
| **Repositorio** | <https://github.com/marcosgr2806-prog/stark-multiverso-actions> |
| **Fecha** | 20/12/2026 |
| **Pull Requests** | [#1](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/1) · [#2](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/2) · [#3](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/3) · [#4](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/4) · [#5](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/5) · [#6](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/6) · [#7](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/7) |

## 2. Objetivo

Tony Stark necesita proteger el universo principal (`main`) de modificaciones defectuosas. Para ello se construye **STARK-CI**, un workflow de GitHub Actions que, cada vez que se sube código a `main`, se abre o actualiza una Pull Request hacia `main` o se lanza a mano:

1. valida la sintaxis del código Python,
2. ejecuta las pruebas unitarias,
3. y, solo si todo es correcto, genera un informe del multiverso y lo guarda como **artefacto** descargable.

La práctica recorre el ciclo completo: crear el proyecto, programar las pruebas, automatizarlas, **provocar un fallo real**, verlo detectado en una Pull Request, corregirlo y fusionar. Después se amplía con varios jobs, protección de ramas, trabajo con varias ramas a la vez (con conflictos reales) y un reto individual.

## 3. Estructura del proyecto

```text
stark-multiverso-actions/
├── .github/
│   └── workflows/
│       └── stark-ci.yml        # Workflow STARK-CI (3 jobs)
├── docs/
│   └── capturas/               # Evidencias (capturas de pantalla)
├── heroes/
│   └── __init__.py             # Paquete Python (vacío)
├── tests/
│   ├── __init__.py             # Paquete Python (vacío)
│   └── test_multiverso.py      # 19 pruebas unitarias
├── generar_informe.py          # Genera informe_multiverso.txt
├── multiverso.py               # Datos de los universos y funciones
├── README.md                   # Esta memoria
└── .gitignore                  # Ignora __pycache__, venv, informe generado…
```

| Archivo | Descripción |
|---|---|
| `multiverso.py` | Diccionario `universos` (7 universos, 17 héroes) y las funciones `obtener_heroes`, `contar_heroes`, `agregar_heroe`, `existe_heroe`, `transferir_heroe` (misión Vision) y `buscar_heroe` (reto individual). |
| `tests/test_multiverso.py` | Pruebas con `unittest`. `setUp()` restaura el diccionario antes de cada prueba para que ninguna prueba altere el resultado de otra. |
| `generar_informe.py` | Escribe `informe_multiverso.txt` con los héroes de cada universo y el total. El archivo **no** se sube al repositorio (está en `.gitignore`): lo genera el workflow. |
| `.github/workflows/stark-ci.yml` | Definición de STARK-CI. GitHub solo busca workflows en `.github/workflows/`. |

Ejecución y pruebas en local (fases 1 y 2):

| Programa (`python multiverso.py`) | Pruebas (`python -m unittest discover -s tests -v`) |
|---|---|
| ![Ejecución local](docs/capturas/01-ejecucion-local.png) | ![Pruebas locales](docs/capturas/03-pruebas-locales.png) |

Repositorio publicado (punto de control 1):

![Repositorio creado](docs/capturas/02-repositorio-creado.png)

## 4. GitHub Actions

### 4.1. ¿Qué es un workflow?

Un **workflow** es un proceso automático definido en un archivo YAML dentro de `.github/workflows/`. Indica **cuándo** se ejecuta (`on`, los eventos), **con qué permisos** (`permissions`) y **qué hace** (`jobs`). Cada job se ejecuta en una máquina virtual nueva (un *runner*, aquí `ubuntu-latest`, gestionada por GitHub) y está formado por *steps* que se ejecutan en orden. Un step puede usar una acción ya hecha (`uses`, por ejemplo `actions/checkout@v6`) o ejecutar comandos de terminal (`run`). Si algún comando termina con un código de salida distinto de 0, el step falla, el job falla y GitHub marca el commit o la PR con ❌.

### 4.2. Eventos utilizados

- **`push`** (solo rama `main`): se ejecuta cada vez que llega código nuevo a `main`, también cuando se fusiona una PR, porque la fusión es un nuevo commit en `main`. Ejecuciones #1, #5, #6, #9, #13, #15, #18, #20, #22.
- **`pull_request`** (hacia `main`): se ejecuta al abrir una PR y en cada nuevo push a su rama. Prueba el código propuesto **antes** de fusionarlo. Un push a `feature/ultron` por sí solo **no** lanza el workflow; lo lanzó la PR. Ejecuciones #3, #4, #7, #8, #10–#12, #14, #16, #17, #19, #21.
- **`workflow_dispatch`**: permite lanzar el workflow a mano (Actions → *Run workflow* → `main`) sin modificar el código. Ejecución #2.

![Ejecución por push y ejecución manual](docs/capturas/06-actions-push-y-manual.png)

### 4.3. Jobs implementados

Versión inicial (fase 3): un único job, **Comprobar seguridad del multiverso**, con los pasos *Descargar código → Instalar Python 3.12 → Mostrar información → Ejecutar pruebas → Misión completada*.

| Pasos del job (ejecución #1) | Log real de los pasos |
|---|---|
| ![Pasos](docs/capturas/05-log-primera-ejecucion.png) | ![Log](docs/capturas/05b-log-pasos-primera-ejecucion.png) |

Versión completa (fase 5): **tres jobs**:

| Job | Qué hace | Depende de |
|---|---|---|
| `validar-codigo` · *Validar sintaxis Python* | `python -m py_compile` sobre `multiverso.py`, `generar_informe.py` y `tests/test_multiverso.py`. | — |
| `ejecutar-pruebas` · *Ejecutar pruebas unitarias* | `python -m unittest discover -s tests -v` | — |
| `generar-informe` · *Generar informe del multiverso* | Ejecuta `generar_informe.py` y sube `informe_multiverso.txt` con `actions/upload-artifact@v4` (retención: 7 días; error si no existe el archivo). | `validar-codigo` y `ejecutar-pruebas` (`needs`) |

![Gráfico con los tres jobs y el artefacto](docs/capturas/15-artefacto-en-ejecucion.png)

> **Mejora propia:** en la versión del enunciado, `validar-codigo` solo compilaba `multiverso.py` y `generar_informe.py`. En la PR #5 un `SyntaxError` en el archivo de pruebas solo lo detectó el job de pruebas (como `ImportError`; ver §6.3). Por eso he añadido `python -m py_compile tests/test_multiverso.py` al job de validación.

**Preguntas de la fase 3**

1. **¿En qué ordenador se han ejecutado las pruebas?** En una máquina virtual Ubuntu (`ubuntu-latest`) de GitHub, creada para ese job y destruida al terminar, no en mi ordenador. El log muestra rutas como `/home/runner/work/...` y `Python 3.12.16` instalado en `/opt/hostedtoolcache`.
2. **¿Hemos necesitado tener nuestro ordenador encendido después del push?** No. Una vez el código está en GitHub, todo ocurre en sus servidores.
3. **¿Qué sucedería si Python no estuviera correctamente instalado?** El paso *Instalar Python* (o el primer `python ...`) fallaría con un código de salida distinto de 0, el job se detendría y los pasos siguientes no se ejecutarían. La ejecución quedaría en rojo.
4. **¿Qué diferencia existe entre `run` y `uses`?** `uses` reutiliza una acción ya programada y publicada (por ejemplo `actions/checkout@v6` descarga el repositorio y `actions/setup-python@v6` instala Python). `run` ejecuta comandos de terminal escritos por nosotros (`python -m unittest ...`, `echo ...`).

**Preguntas de investigación de la fase 5**

- **¿Por qué los dos primeros jobs pueden ejecutarse al mismo tiempo?** Porque no tienen `needs`: son independientes y cada uno se ejecuta en su propio runner, así que GitHub los lanza en paralelo.
- **¿Qué ocurre si `ejecutar-pruebas` falla? ¿Se genera el informe?** No. `generar-informe` queda **omitido (skipped)** y no se crea ningún artefacto. Se comprobó en la ejecución #7 (PR #2):

  ![Pruebas fallidas: informe omitido y sin artefacto](docs/capturas/17-spiderman-fallo-informe-omitido.png)
- **¿Qué función tiene `needs`?** Declara dependencias entre jobs: el job espera a que terminen los indicados y solo se ejecuta si todos terminan correctamente.
- **¿El archivo de informe se ha subido al repositorio mediante un commit?** No. Está en `.gitignore`. Se genera en el runner y se guarda como artefacto de la ejecución, aparte del historial de Git, y caduca a los 7 días.

## 5. Pruebas automatizadas

**Número de pruebas:** 19 (5 iniciales + 14 añadidas en las fases 6, 8 y 9).

| Prueba | Qué comprueba |
|---|---|
| `test_contar_heroes` | Tierra-616 tiene 3 héroes. |
| `test_obtener_heroes` | Thor está en Tierra-616. |
| `test_agregar_heroe` | Se puede añadir a Hawkeye. |
| `test_evitar_duplicados` | Añadir un héroe ya existente no lo duplica. |
| `test_universo_inexistente` | Un universo que no existe devuelve `[]`. |
| `test_universo_spiderman` | Tierra-120703 tiene 2 héroes (fase 6). |
| `test_universo_asgard` | Tierra-Asgard tiene 3 héroes, entre ellos Valquiria (misión Thor). |
| `test_universo_aracnido` | Tierra-Arácnida tiene 2 héroes, entre ellos Miles Morales (misión Spider-Man). |
| `test_universo_mistico` | Tierra-Mística tiene 3 héroes, entre ellos Clea (misión Strange). |
| `test_sin_heroes_duplicados` | Ningún universo contiene un héroe repetido (`subTest` por universo). |
| `test_transferir_heroe` | Hulk pasa de Tierra-616 a Tierra-838 y los contadores cambian (misión Vision). |
| `test_transferir_a_universo_nuevo` | Transferir a un universo que no existe lo crea. |
| `test_transferir_heroe_inexistente` | Transferir un héroe que no está devuelve `False` y no cambia nada. |
| `test_transferir_sin_duplicar` | Si el héroe ya está en el destino, no se duplica ni se pierde. |
| `test_buscar_heroe_*` (5) | Reto individual, ver §9. |

**Resultado final:** `Ran 19 tests ... OK` en local y en GitHub Actions. La última ejecución en `main` (#22) está en verde.

![Ejecución final en main](docs/capturas/34-ejecucion-final-main.png)

## 6. Error provocado

### 6.1. Ultron (fase 4, PR [#1](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/1))

- **¿Qué archivo se modificó?** `multiverso.py`, en la rama `feature/ultron`.
- **¿Qué error se introdujo?** Un error lógico en `contar_heroes()`: `return len(obtener_heroes(universo)) + 1`, que cuenta un héroe de más.
- **¿Cómo se detectó?** En local fallaron 2 pruebas. Al abrir la PR, STARK-CI (ejecución #3) falló en el paso *Ejecutar pruebas*: `test_contar_heroes` y `test_evitar_duplicados` dieron `AssertionError: 4 != 3`, con `FAILED (failures=2)` y `Process completed with exit code 1`.
- **¿Cómo se solucionó?** Se devolvió `len(obtener_heroes(universo))` en un nuevo commit en la misma rama. Como la PR seguía abierta, el push lanzó otra ejecución (#4), que pasó en verde. Solo entonces se fusionó, y el merge lanzó otra ejecución en `main` (#5).

**¿Por qué GitHub consideró incorrecta la modificación?** Porque las pruebas esperaban 3 héroes y obtuvieron 4. **¿Qué significa el código de salida 1?** Que el proceso `python -m unittest` terminó con error (0 = éxito, cualquier otro valor = fallo). El runner marca el step como fallido, y con él el job y el check de la PR.

| Fallo en local | Fallo en la PR (ejecución #3) |
|---|---|
| ![Fallo local](docs/capturas/07-ultron-fallo-local.png) | ![Resumen ejecución fallida](docs/capturas/09-ejecucion-fallida-resumen.png) |

Log real del paso fallido en GitHub:

![Log ejecución fallida](docs/capturas/10-log-ejecucion-fallida.png)

PR con el commit en rojo ❌ antes de corregir:

![PR Ultron con check fallido](docs/capturas/08-pr-ultron-checks-fallidos.png)

Corrección en local y PR fusionada con el diagnóstico (commit ❌ seguido de commit ✅):

![Corregido en local](docs/capturas/11-ultron-corregido-local.png)

![PR Ultron corregida y fusionada](docs/capturas/12-pr-ultron-corregida.png)

![Checks en verde](docs/capturas/12b-pr-ultron-checks-verde.png)

### 6.2. `setUp()` olvidado (fase 6, PR [#2](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/2))

Se añadió `Tierra-120703` a `multiverso.py` y su prueba, pero **no** a `setUp()`. Como `setUp()` vacía y reconstruye el diccionario antes de cada prueba, durante el test ese universo no existía: `AssertionError: 0 != 2`. Se corrigió añadiéndolo a `setUp()`: los datos de prueba también hay que mantenerlos.

![Log setUp olvidado](docs/capturas/18-log-spiderman-setup-olvidado.png)

![PR Spider-Man](docs/capturas/19-pr-spiderman.png)

### 6.3. Error de Doctor Strange (reto colaborativo, PR [#5](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/5))

Ciclo completo: **commit defectuoso → PR → detección automática → diagnóstico → corrección → nueva ejecución → fusión.**

1. Commit defectuoso: `"Tierra-Mística": ["Doctor Strange", "Wong", "Doctor Strange"]`, con un héroe duplicado en lugar de Clea.
2. STARK-CI (ejecución #12) falla: `AssertionError: 3 != 2 : Héroe duplicado en Tierra-Mística` y `False is not true` (no existe Clea).

   ![Log error Doctor Strange](docs/capturas/23-log-error-doctor-strange.png)
3. Para actualizar la rama traje `main` con `git merge main` (conflicto, ver §7) y corregí la lista.
4. **Fallo no planeado:** al resolver el conflicto quedó un paréntesis de más en `tests/test_multiverso.py`. La ejecución #16 falló con `SyntaxError: unmatched ')'`. Es un ejemplo real de que STARK-CI también protege de errores al resolver conflictos.

   ![SyntaxError tras resolver el conflicto](docs/capturas/26-log-syntaxerror-tras-conflicto.png)
5. Corrección del paréntesis. Las 10 pruebas pasan en local y en la ejecución #17. Después se fusionó.

   ![Strange corregido en local](docs/capturas/25-strange-corregido-local.png)

![PR Strange con el ciclo completo](docs/capturas/27-pr-strange-ciclo-completo.png)

## 7. Pull Requests

**Ramas creadas:** `feature/ultron`, `feature/universo-spiderman`, `feature/thor`, `feature/spiderman`, `feature/strange`, `feature/vision`, `feature/buscar-heroe`.

**Pull Requests realizadas** (todas hacia `main` y fusionadas solo con STARK-CI en verde):

| PR | Rama | Contenido | Ejecuciones |
|---|---|---|---|
| [#1](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/1) | `feature/ultron` | Error provocado y corregido en `contar_heroes` | ❌ #3 → ✅ #4 |
| [#2](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/2) | `feature/universo-spiderman` | Tierra-120703 (fase 6) | ❌ #7 → ✅ #8 |
| [#3](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/3) | `feature/thor` | Alumno A: Tierra-Asgard (3 héroes) | ✅ #10 |
| [#4](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/4) | `feature/spiderman` | Alumno B: Tierra-Arácnida (2 héroes) + conflicto resuelto | ✅ #11 → ✅ #14 |
| [#5](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/5) | `feature/strange` | Alumno C: Tierra-Mística (3 héroes) + error de Doctor Strange | ❌ #12 → ❌ #16 → ✅ #17 |
| [#6](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/6) | `feature/vision` | Alumno D: `transferir_heroe` | ✅ #19 |
| [#7](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/7) | `feature/buscar-heroe` | Reto individual: `buscar_heroe` | ✅ #21 |

> **Nota sobre la parte colaborativa (fase 8):** la realicé **de forma individual**, con una rama y una PR por cada papel (alumnos A, B, C y D) y con la misma cuenta. Cada PR tiene al menos un comentario de revisión. GitHub no permite aprobar las PR propias, así que las revisiones se dejaron como comentario y el ruleset exige 0 aprobaciones. Si se hace en equipo, basta con añadir a los compañeros como colaboradores y subir a 1 las aprobaciones obligatorias.

**Conflictos encontrados:** sí. `feature/thor`, `feature/spiderman` y `feature/strange` salieron del mismo commit y las tres añadían una entrada al **final del diccionario** `universos`, otra al de `setUp()` y un método de prueba en el mismo lugar. Al fusionar Thor, las otras dos ramas quedaron en conflicto y desactualizadas (el ruleset exige que la rama esté al día). Los resolví en local con `git merge main`, conservando **ambos universos** (separados por coma) y **ambas pruebas**. Repetí las pruebas en local y subí el resultado.

![Conflicto de fusión y resolución](docs/capturas/24-conflicto-fusion-resuelto.png)

Comprobaciones en las PR:

![PR Strange fallida antes de corregir](docs/capturas/22-pr-strange-fallida.png)

![PR Vision](docs/capturas/28-pr-vision.png)

![Lista de Pull Requests](docs/capturas/29-lista-pull-requests.png)

### 7.1. Protección de la rama `main` (fase 7)

Ruleset **«Proteccion universo principal (main)»** activo sobre la rama por defecto:

- Requiere Pull Request para cambiar `main`.
- Requiere que pasen los checks **Validar sintaxis Python** y **Ejecutar pruebas unitarias**, y que la rama esté actualizada con `main`.
- Bloquea los *force push* y el borrado de la rama.

![Ruleset de main](docs/capturas/21-ruleset-main.png)

Prueba de que la regla **está realmente activa**: un `git push` directo a `main` es rechazado (`GH013: Repository rule violations`):

![Push directo bloqueado](docs/capturas/20-push-directo-bloqueado.png)

## 8. Artefactos

- **Nombre del artefacto:** `informe-stark-multiverso` (ZIP que contiene `informe_multiverso.txt`, retención de 7 días).
- **Contenido:** fecha UTC de la ejecución, listado de cada universo con sus héroes y su total, y el total general (7 héroes en la fase 5; 17 en la versión final).
- **¿Para qué sirve?** Para guardar resultados generados durante la ejecución (informes, binarios, cobertura…) y descargarlos después desde GitHub sin subirlos al repositorio con un commit. Solo se genera si la validación y las pruebas han pasado, así que el informe siempre corresponde a código correcto.

| Informe descargado (fase 5, ejecución #6) | Informe final (ejecución #22) |
|---|---|
| ![Artefacto descargado](docs/capturas/16-artefacto-descargado.png) | ![Artefacto final](docs/capturas/35-artefacto-final.png) |

Generación en local, antes de automatizarla:

![Informe local](docs/capturas/13-informe-local.png)

## 9. Reto individual

**Función implementada:** misión Doctor Strange, `buscar_heroe(heroe)`. Devuelve la lista de universos en los que aparece un personaje, en el orden del diccionario. Devuelve `[]` si no aparece en ninguno y lanza `TypeError` si el dato no es un texto.

```python
def buscar_heroe(heroe):
    if not isinstance(heroe, str):
        raise TypeError("El nombre del héroe debe ser un texto")
    return [
        universo
        for universo, heroes in universos.items()
        if heroe in heroes
    ]
```

**Pruebas creadas** (5; se pedían al menos 3):

| Prueba | Tipo |
|---|---|
| `test_buscar_heroe_en_varios_universos` | Funcionamiento normal (Spider-Man → Tierra-199999 y Tierra-120703; Thor → Tierra-616 y Tierra-Asgard) |
| `test_buscar_heroe_inexistente` | Caso límite (héroe que no existe o texto vacío → `[]`) |
| `test_buscar_heroe_tras_transferencia` | Caso límite (refleja los cambios de `transferir_heroe`) |
| `test_buscar_heroe_dato_incorrecto` | Situación incorrecta (`None` o una lista → `TypeError`) |
| `test_buscar_heroe_distingue_mayusculas` | Situación incorrecta (`"thor"` mal escrito → `[]`) |

**Resultado del workflow:** ✅ ejecución #21 en la PR [#7](https://github.com/marcosgr2806-prog/stark-multiverso-actions/pull/7) (19 pruebas OK) y ✅ ejecución #22 en `main` tras la fusión.

![Reto individual en local](docs/capturas/30-reto-individual-local.png)

![Log del reto en GitHub Actions](docs/capturas/32-log-reto-individual.png)

![PR del reto individual](docs/capturas/31-pr-reto-individual.png)

## 10. Conclusiones

**¿Qué he aprendido?**
- Ejecutar un programa no es lo mismo que comprobar automáticamente que funciona. Las pruebas unitarias detectan errores lógicos, como el `+ 1` de Ultron, que no impiden que el programa arranque.
- Un workflow se activa por eventos. El evento `pull_request` es el que permite probar el código **antes** de fusionarlo. Con solo `push` a `main`, el error habría llegado al universo principal.
- Separar el trabajo en jobs (validar, probar, informar) y encadenarlos con `needs` hace que el informe solo se genere a partir de código correcto.
- Una comprobación en rojo no impide fusionar por sí sola. Es la **protección de rama (ruleset)** la que la convierte en un requisito real.
- Los logs y el código de salida explican **qué** falló y **dónde**. Así se diagnostica sin adivinar.

**¿Qué dificultades he encontrado?**
- El `setUp()` que reconstruye los datos: añadir un universo al programa no basta, también hay que añadirlo a los datos de prueba.
- Los conflictos de fusión cuando varias ramas tocan el mismo bloque del diccionario. Al resolver uno introduje sin querer un `SyntaxError`, y STARK-CI lo detectó antes de fusionar (§6.3). Esto me llevó a validar también la sintaxis de los tests.
- Con el ruleset en modo *estricto*, cada PR debe actualizarse con `main` antes de fusionarse, lo que obliga a resolver los conflictos en la rama y no en `main`.
- Aviso de GitHub: `actions/upload-artifact@v4` usa Node.js 20, que está obsoleto (se ve en las *Annotations* de la ejecución). Funciona, pero convendría pasar a una versión mayor de la acción.

**¿Cómo utilizaría GitHub Actions en un proyecto real?**
- CI en cada PR, con pruebas, *linter* y análisis de seguridad de dependencias, como check obligatorio antes de fusionar.
- Matriz de versiones de Python y de sistemas operativos (Linux y Windows) para detectar incompatibilidades.
- Construir una imagen Docker y publicarla en GitHub Container Registry al fusionar en `main`, y desplegarla automáticamente en un servidor de pruebas (CD).
- Guardar como artefactos los informes de cobertura o los binarios generados.

---

### Evidencias y lista de comprobación

- [x] He creado el repositorio y publicado el proyecto
- [x] He ejecutado correctamente las cinco pruebas iniciales
- [x] He configurado mi primer workflow YAML
- [x] He comprobado una ejecución correcta en Actions
- [x] He creado una rama e introducido un error
- [x] He visto fallar una comprobación de una Pull Request
- [x] He corregido el error y repetido las pruebas
- [x] He creado los tres jobs del workflow completo
- [x] He descargado el informe como artefacto
- [x] He completado una misión colaborativa
- [x] He realizado el reto individual
- [x] He documentado las pruebas y los resultados en README.md

Historial completo de ramas y fusiones:

![Historial de ramas](docs/capturas/36-historial-ramas.png)

Historial de ejecuciones de STARK-CI (correctas y fallidas):

![Historial de Actions](docs/capturas/33-historial-actions.png)

> **Sobre las capturas:** las de la interfaz de GitHub se tomaron del repositorio público. GitHub solo muestra el detalle de los logs con la sesión iniciada, así que los logs de cada paso son los **logs reales del runner**, descargados de la API de GitHub (`/actions/jobs/{id}/logs`) y mostrados en formato terminal. Las capturas de terminal son la salida real de los comandos en local. En una de ellas la ruta local se ha abreviado como `...\`.
