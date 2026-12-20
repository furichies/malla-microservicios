# Guía concreta para `tecducatio` — prueba completa del escenario de Pull Request

**Para quién:** usuario de GitHub **`tecducatio`**, con su VM **`lab-contenedores`** (Debian, `192.168.56.20`) y el navegador en el host Windows.

**Objetivo:** ejecutar de principio a fin el escenario del repositorio de pruebas `furichies/malla-microservicios` y comprobar que funciona: fork → rama → microservicio → push → Pull Request → check automático `validar-servicio` → protección de `main` → merge → ejecución de la malla en tu VM.

**Datos concretos de esta prueba:**

| Dato | Valor |
|---|---|
| Repositorio de pruebas (original) | `https://github.com/furichies/malla-microservicios` |
| Tu cuenta de GitHub | `tecducatio` |
| Tu slug / carpeta / rama / contenedor | `tecducatio` / `servicios/tecducatio/` / `servicio/tecducatio` / `ms-tecducatio` |
| Tu microservicio | `api-tecducatio` |
| Tu fork | `https://github.com/tecducatio/malla-microservicios` |
| Check obligatorio | `validar-servicio` |
| URL de la central desde Windows | `http://192.168.56.20:8088` |

> **Importante:** `tecducatio` es un **alumno de prueba** incluido solo en el repositorio de `furichies`. No existirá en el repositorio definitivo `ricardoinstructor/malla-microservicios`. Para que puedas completar el ciclo entero (aprobar el workflow y fusionar tu PR), `furichies` te ha enviado una **invitación como colaborador con permiso Write** sobre `furichies/malla-microservicios`. Acéptala en el paso 0. En el escenario real los alumnos no son colaboradores: solo abren el PR y el instructor aprueba y fusiona.

---

## 0. Antes de empezar: acepta la invitación de colaborador

1. Entra en GitHub con la cuenta **`tecducatio`**.
2. Abre `https://github.com/furichies/malla-microservicios/invitations` (o mira la campana de notificaciones / el correo de GitHub) y pulsa **Accept invitation**.
3. Comprueba que en el repositorio ves los permisos de escritura (puedes crear ramas y aparece el botón para fusionar PRs cuando el check esté en verde). Si no ves la invitación, avisa al instructor.

También puedes comprobar en la web que en `https://github.com/furichies/malla-microservicios` existe el archivo `alumnos.json` con tu entrada:

```json
{"slug": "tecducatio", "nombre": "Tecducatio", "github": "tecducatio"}
```

Y que en `README.md`, en la tabla de alumnos, aparece `Tecducatio | tecducatio` marcado como alumno de prueba.

---

## 1. Prepara `lab-contenedores` y tu identidad

Entra en tu VM `lab-contenedores` (consola de VirtualBox o `ssh devops@192.168.56.20` desde Windows) y comprueba las herramientas:

```bash
git --version
ssh -V
python3 --version
docker --version && docker compose version && docker info >/dev/null && echo "Docker OK"
```

Si falta algo (`git`, `make`, `openssh-client`, `python3-venv`):

```bash
sudo apt-get update
sudo apt-get install -y git make openssh-client curl python3 python3-venv python3.13-venv
```

> En Debian 13 (`lab-contenedores`) el paquete del entorno virtual es **`python3.13-venv`**. Si al llegar al paso 6 `python3 -m venv` falla con un error de `ensurepip` o «no module named venv», instálalo con `sudo apt-get install -y python3.13-venv`.

Configura tu identidad de Git con el correo de tu cuenta `tecducatio` (debe ser el correo verificado en GitHub, o el correo `noreply` de GitHub):

```bash
git config --global user.name "Tecducatio"
git config --global user.email "TU-CORREO-DE-GITHUB@ejemplo.com"
git config --list --show-origin | grep user
```

---

## 2. Clave SSH de `lab-contenedores` en tu cuenta `tecducatio`

Si ya tienes una clave SSH registrada en GitHub para esta VM, salta a la comprobación `ssh -T git@github.com`. Si no:

```bash
ssh-keygen -t ed25519 -C "TU-CORREO-DE-GITHUB@ejemplo.com"
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
cat ~/.ssh/id_ed25519.pub
```

Copia la línea `ssh-ed25519 ...` (solo la **pública**, nunca `id_ed25519` sin `.pub`) y en el navegador, con la cuenta **`tecducatio`**:

1. Avatar → **Settings → SSH and GPG keys → New SSH key**.
2. **Title**: `lab-contenedores-tecducatio`.
3. **Key type**: Authentication Key; pega la clave pública y pulsa **Add SSH key**.

Comprueba en la VM:

```bash
ssh -T git@github.com
# Debe responder: Hi tecducatio! You've successfully authenticated, but GitHub does not provide shell access.
```

Si el puerto 22 está bloqueado, configura `~/.ssh/config` con `HostName ssh.github.com` y `Port 443` (como en la guía general) y repite la prueba.

---

## 3. Haz el fork del repositorio de pruebas

En el navegador de Windows, con la cuenta `tecducatio`:

1. Abre `https://github.com/furichies/malla-microservicios`.
2. Pulsa **Fork**.
3. Comprueba que **Owner** es `tecducatio`, el nombre es `malla-microservicios` y pulsa **Create fork**.
4. Resultado: `https://github.com/tecducatio/malla-microservicios` («forked from furichies/malla-microservicios»).

> Si ya tenías un fork antiguo de este repositorio, entra en tu fork y pulsa **Sync fork → Update branch** para traer el `alumnos.json` con `tecducatio` y el README actualizado.

---

## 4. Clona tu fork, configura los remotos y crea tu rama

En `lab-contenedores`:

```bash
cd ~
rm -rf malla-microservicios          # solo si tienes un clon viejo de pruebas; asegúrate antes
git clone git@github.com:tecducatio/malla-microservicios.git
cd malla-microservicios

git remote -v
git remote add upstream git@github.com:furichies/malla-microservicios.git
git remote -v

git fetch upstream
git switch main
git merge --ff-only upstream/main
git switch -c servicio/tecducatio
git branch --show-current
```

Debes ver:

| Remoto | URL | Uso |
|---|---|---|
| `origin` | `git@github.com:tecducatio/malla-microservicios.git` | Tu fork (aquí haces `git push`) |
| `upstream` | `git@github.com:furichies/malla-microservicios.git` | Repositorio de pruebas (aquí haces `git fetch`) |

Y la última orden debe imprimir `servicio/tecducatio`.

Comprueba que tu fork está al día y que `alumnos.json` ya incluye tu entrada:

```bash
grep -n 'tecducatio' alumnos.json
```

Debe mostrar la línea con `"slug": "tecducatio"`. Si no aparece, tu `main` es antiguo: repite `git fetch upstream && git switch main && git merge --ff-only upstream/main && git switch -c servicio/tecducatio` (o borra la rama y vuelve a crearla desde el `main` actualizado).

---

## 5. Crea tu microservicio de prueba

```bash
python3 scripts/crear_servicio.py tecducatio --github tecducatio
```

Salida esperada (resumida):

```text
Creado servicios/tecducatio/ para Tecducatio (@tecducatio).
```

El fichero `servicios/tecducatio/servicio.json` debe quedar exactamente así:

```json
{
  "alumno": "tecducatio",
  "nombre": "Tecducatio",
  "github": "tecducatio",
  "servicio": "api-tecducatio",
  "version": "1.0",
  "puerto": 8000
}
```

Personaliza `servicios/tecducatio/app.py` (cambia `MENSAJE` y `EXTRA`; no dejes los textos de la plantilla):

```python
MENSAJE = "¡Hola! Soy Tecducatio y éste es mi microservicio de prueba en la malla"
EXTRA = {
    "ciudad": "Madrid",
    "lenguaje_favorito": "Python",
    "hobby": "ajedrez",
}
```

Añade una prueba propia al final de `servicios/tecducatio/tests/test_servicio.py`:

```python
def test_personalizacion_tecducatio(cliente):
    datos = cliente.get("/saludo").get_json()
    assert datos["ciudad"] == "Madrid"
    assert "hobby" in datos
```

Actualiza también `servicios/tecducatio/README.md` con una línea descriptiva.

**No toques nada fuera de `servicios/tecducatio/`.** No modifiques `central/`, `compose.yaml`, `Makefile`, `alumnos.json`, `scripts/`, `plantillas/` ni `.github/`. El PR solo puede añadir tu carpeta.

---

## 6. Prueba en local antes de subir

En `lab-contenedores` (Debian 13), instala primero el paquete del entorno virtual si aún no lo tienes:

```bash
sudo apt-get update
sudo apt-get install -y python3.13-venv
```

Crea y activa el entorno virtual, instala dependencias y ejecuta las pruebas:

```bash
python3 -m venv ~/venv-malla
source ~/venv-malla/bin/activate
pip install -r servicios/tecducatio/requirements.txt pytest

python3 scripts/validar.py tecducatio
python -m pytest servicios/tecducatio/tests -q
```

Debes obtener:

- `✓ servicios/tecducatio: metadatos y estructura correctos`
- `5 passed` (4 pruebas de la plantilla + tu prueba propia; si añades más, el número sube).

> **Si falla `test_saludo_esta_personalizado`** con `assert 41 > 41` (o similar), no has cambiado o no has guardado `MENSAJE` en `servicios/tecducatio/app.py`: sigue teniendo el texto por defecto de la plantilla, que mide 41 caracteres. Comprueba con `grep -n MENSAJE servicios/tecducatio/app.py` y pon un mensaje propio **más largo** que `Hola desde el microservicio de Tecducatio`, por ejemplo el del paso 5. La prueba está diseñada para fallar hasta que personalices `MENSAJE` y `ciudad`; no la borres ni la cambies para saltarla. Vuelve a ejecutar `python -m pytest servicios/tecducatio/tests -q` y debe dar `5 passed`.

Prueba opcional de la API a mano:

```bash
python3 servicios/tecducatio/app.py
# En otra terminal de la VM:
curl -s http://127.0.0.1:8000/health
curl -s http://127.0.0.1:8000/saludo
# Ctrl+C en la primera terminal para parar
```

Deben responder JSON con `"alumno": "tecducatio"`, tu mensaje, `"ciudad": "Madrid"` y `"hobby": "ajedrez"`.

---

## 7. Revisa, haz commit y empuja la rama a tu fork

```bash
cd ~/malla-microservicios
git status
git diff --stat
```

Solo deben aparecer ficheros dentro de `servicios/tecducatio/`.

```bash
git add servicios/tecducatio
git commit -m "feat(tecducatio): añade microservicio de prueba de Tecducatio"
git log --oneline -1
git log -1 --format='Autor: %an <%ae>'
git push -u origin servicio/tecducatio
```

La rama `servicio/tecducatio` debe subir a **tu fork** (`origin`), no a `furichies`.

---

## 8. Abre el Pull Request desde la interfaz web

1. En el navegador de Windows, entra en tu fork: `https://github.com/tecducatio/malla-microservicios`.
2. Pulsa la franja **Compare & pull request** de la rama `servicio/tecducatio` (si no aparece: ve al repositorio `furichies/malla-microservicios` → **Pull requests** → **New pull request** → **compare across forks**).
3. Comprueba los cuatro campos:
   - **base repository**: `furichies/malla-microservicios`
   - **base**: `main`
   - **head repository**: `tecducatio/malla-microservicios`
   - **compare**: `servicio/tecducatio`
4. Título: `feat(tecducatio): microservicio de prueba de Tecducatio`.
5. Completa la plantilla del PR (nombre, slug `tecducatio`, cuenta `tecducatio`, checklist y evidencias de `pytest` y `curl`).
6. En **Files changed** comprueba que solo aparecen `servicios/tecducatio/...`.
7. Pulsa **Create pull request**.

Anota el número de PR (por ejemplo `#2`; el `#1` fue una prueba técnica ya cerrada).

---

## 9. Comprueba el check `validar-servicio`

1. En el PR, pestaña **Checks** (o el icono amarillo junto al nombre del PR).
2. **Aprobación del workflow:** como es un PR desde un fork, GitHub puede mostrar *«This workflow requires approval from a maintainer»*. Como `tecducatio` es colaborador con permiso Write (tras aceptar la invitación), intenta pulsar **Approve and run workflows**. Si GitHub no te deja aprobar tu propio PR, avisa al instructor para que lo apruebe con la cuenta `furichies`.
3. Cuando arranque, verás el job **`validar-servicio`** con estos pasos:
   - `Checkout del pull request`
   - `Preparar Python 3.12`
   - `Obtener la rama base`
   - `Validar alcance, autoría y metadatos` — debe mostrar `El PR añade el microservicio servicios/tecducatio/` (sin aviso de autoría: `alumnos.json` ya asocia `tecducatio` con tu cuenta)
   - `Instalar dependencias y ejecutar pytest` — `5 passed` (o las tuyas)
   - `Construir la imagen Docker`
   - `Arrancar el contenedor y validar /health y /saludo`
   - `Limpiar el contenedor`
   - `Resumen del resultado` — debe decir **OK**
4. Si el check queda **verde**, pasa al paso 10. Si queda **rojo**, abre el resumen y el log del paso que falla, corrige en tu rama y sube un nuevo commit (el PR se actualiza solo, no crees otro):

```bash
cd ~/malla-microservicios
# corrige lo necesario en servicios/tecducatio/
git add servicios/tecducatio
git commit -m "fix(tecducatio): corrige la validación del PR"
git push
```

| Error del check | Causa | Solución |
|---|---|---|
| `fichero fuera de servicios/<slug>/` | Tocaste algo fuera de tu carpeta | Revierte lo ajeno y deja solo `servicios/tecducatio/` |
| `servicio.json declara github '...'` | `github` no es `tecducatio` | Debe ser `tecducatio`; corrige y empuja |
| `faltan campos` / `servicio.json debe declarar servicio 'api-tecducatio'` | Metadato incorrecto | Restaura el `servicio.json` del paso 5 |
| Falla `pytest` | Prueba en rojo o falta personalizar | Ejecuta `python -m pytest servicios/tecducatio/tests -q` en local |
| Falla la imagen o el smoke test | La app no responde en `/health` o `/saludo` | Prueba en local `docker build`/`docker run` y `validar_http.py` |
| No hay check / espera aprobación | PR desde fork pendiente de aprobación | Pulsa **Approve and run workflows** si puedes o avisa al instructor |

---

## 10. Comprueba la protección de `main` y fusiona

1. **Antes de que el check esté en verde**, en el PR el botón de merge aparece bloqueado o con el aviso de que falta el check obligatorio `validar-servicio` (y el ruleset `proteger-main` impide además borrar `main` o hacer force push). Esa es la comprobación de que la protección funciona.
2. Con el check **verde**, el estado del PR debe pasar a **Mergeable** / *Ready to merge*. Como `tecducatio` es colaborador temporal con permiso Write y el ruleset no exige aprobaciones, puedes fusionarlo tú:
   - Pulsa **Squash and merge** (recomendado) → confirma el mensaje → **Confirm squash and merge**.
   - Pulsa **Delete branch** si aparece.
3. Comprueba en `https://github.com/furichies/malla-microservicios` que:
   - `servicios/tecducatio/` aparece en `main` (junto a `servicios/ejemplo/`);
   - tu commit/PR figura como fusionado;
   - la pestaña **Actions** muestra la ejecución en verde.

> Si no puedes fusionar (porque GitHub no te reconoce permisos de escritura o no aparece la opción), avisa al instructor: `furichies` hará el merge y te confirmará. El objetivo de la prueba es que el PR quede fusionado.
>
> **Mientras el PR no esté fusionado, la central seguirá mostrando tu tarjeta en gris (pendiente)**, aunque el check esté en verde. La central solo descubre las carpetas presentes en `main` de `furichies/malla-microservicios`; un PR abierto o cerrado sin fusionar no añade `servicios/tecducatio/` a `main`. Comprueba en GitHub que el PR figura como **Merged** y que en `main` existe `servicios/tecducatio/` antes de pasar al paso 11.

---

## 11. Ejecuta la malla completa en tu `lab-contenedores` y comprueba tu tarjeta

En la VM:

```bash
cd ~
rm -rf malla-ejecucion                  # solo si existe de una prueba anterior
git clone git@github.com:furichies/malla-microservicios.git malla-ejecucion
cd malla-ejecucion
bash scripts/preparar-lab-contenedores.sh
make up
```

La primera vez construye las imágenes (puede tardar unos minutos). `make up` se ejecuta **una sola vez** en tu VM: un único `Makefile` genera `compose.generado.yaml` con la central y un contenedor `ms-<slug>` por cada servicio fusionado en `main` (`ejemplo`, `tecducatio`, ...); no hay que ejecutar un `make up` por alumno ni tocar `Makefile`/`compose.yaml`. Si después se fusiona otro PR, bastará `git pull && make up` en `malla-ejecucion`.

Cuando termine, abre en el **navegador del host Windows**:

**http://192.168.56.20:8088**

Debes ver:

- la tarjeta **Servicio de ejemplo** en verde;
- la tarjeta **Tecducatio** en **verde**, con tu mensaje personalizado, `ciudad: Madrid`, `lenguaje_favorito: Python` y `hobby: ajedrez`, latencia y HTTP 200;
- el resto de alumnos en gris (pendientes de fusionar; es lo normal en la prueba).

Comprueba también por API desde la VM:

```bash
curl -s http://localhost:8088/api/estado/tecducatio | python3 -m json.tool
```

Debe mostrar `"estado": "conectado"`, `"slug": "tecducatio"`, tu `"mensaje"` y los campos extra. Para parar:

```bash
make down
```

---

## 12. Comprobación final de la prueba

Marca cada punto y comunica el resultado al instructor:

- [ ] Invitación de colaborador aceptada en `furichies/malla-microservicios`.
- [ ] Clave SSH de `lab-contenedores` registrada en la cuenta `tecducatio`; `ssh -T git@github.com` saluda como `tecducatio`.
- [ ] Fork creado en `tecducatio/malla-microservicios`; remotos `origin` (fork) y `upstream` (`furichies`).
- [ ] Rama `servicio/tecducatio` creada desde `main` actualizado.
- [ ] `crear_servicio.py tecducatio --github tecducatio` generó `servicios/tecducatio/` con `servicio.json` correcto.
- [ ] Microservicio personalizado y prueba propia añadida; `validar.py` y `pytest` en verde en local (`5 passed`).
- [ ] Commit y push a `origin/servicio/tecducatio`.
- [ ] PR abierto contra `furichies/malla-microservicios:main` con base/head correctos y solo `servicios/tecducatio/` en **Files changed**.
- [ ] Check `validar-servicio` en verde (o corregido y vuelto a verde).
- [ ] Merge bloqueado mientras el check no estaba verde y permitido después.
- [ ] PR fusionado en `main` (Squash and merge).
- [ ] `make up` en `lab-contenedores` y tarjeta **Tecducatio** verde en `http://192.168.56.20:8088`.
- [ ] `make down` ejecutado al terminar.

Cuando termines, el instructor limpiará el servicio de prueba y la cuenta `tecducatio` del repositorio de pruebas; **`tecducatio` no estará en el repositorio definitivo `ricardoinstructor/malla-microservicios`**.

---

## 13. Problemas frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| No veo la invitación de colaborador | No se ha aceptado | Abre `https://github.com/furichies/malla-microservicios/invitations` con la cuenta `tecducatio` y acepta |
| `crear_servicio.py`: `'tecducatio' no está en alumnos.json` | Tu fork o tu rama son anteriores a la inclusión de `tecducatio` | `git fetch upstream && git switch main && git merge --ff-only upstream/main` y vuelve a crear la rama `servicio/tecducatio` |
| `Permission denied (publickey)` al hacer push | Clave SSH no registrada o agente sin clave | `ssh -T git@github.com`, añade la clave pública a `tecducatio`, `ssh-add ~/.ssh/id_ed25519`, revisa que `origin` sea `git@github.com:tecducatio/...` |
| El PR no deja fusionar aunque el check esté verde | Invitación de colaborador sin aceptar o permisos insuficientes | Acepta la invitación; si sigue igual, pide a `furichies` que fusione |
| El workflow está en espera | PR desde fork pendiente de aprobación | Pulsa **Approve and run workflows** si tienes permiso o avisa al instructor |
| `test_saludo_esta_personalizado` falla con `assert 41 > 41` | `MENSAJE` sigue siendo el de la plantilla (41 caracteres) o no guardaste `app.py` | Cambia `MENSAJE` por uno propio más largo en `servicios/tecducatio/app.py`, guarda y repite `pytest`; no modifiques la prueba para saltarla |
| `python3 -m venv` falla (ensurepip / venv) | Falta el paquete del entorno virtual en Debian 13 | `sudo apt-get install -y python3.13-venv` y repite |
| Falla `pytest` en CI pero en local no | No subiste todos los cambios o falta tu prueba | Revisa `git status`, sube el commit corregido a la misma rama |
| `docker: permission denied` en la VM | Usuario `devops` sin grupo docker activo en la sesión | `newgrp docker` o cierra sesión y vuelve a entrar |
| La web no abre desde Windows en `:8088` | Abriste `localhost` en Windows en lugar de la VM | Usa `http://192.168.56.20:8088`; comprueba `make ps` en la VM |
| Puerto 8088 ocupado | Otra pila `malla` arrancada | `make down` en la carpeta donde esté corriendo o `ss -ltnp \| grep 8088` |
| La tarjeta de Tecducatio sale gris | El PR aún no está fusionado en `main` | Fusiona el PR y ejecuta `git pull && make up` en `malla-ejecucion` |
| La tarjeta sale roja | El contenedor no arrancó o la respuesta no cumple el contrato | `make logs`, `docker ps -a`, y revisa `/health` y `/saludo` del servicio |
