# cheapGPT

![tests](https://github.com/luismigueljofre-source/INF3220-Mision3/actions/workflows/tests.yml/badge.svg)

## 1. De la Misión 2 a la Misión 3

El objetivo de la Misión 2 fue dejar cheapGPT sin code smells, pero trabajando directo sobre
`main`, sin revisión. En la Misión 3, el objetivo es **trabajar como un equipo de verdad, usando
git flow**: cada integrante agrega una funcionalidad nueva con ayuda de IA en su propia rama, y
todo entra al proyecto a través de un **pull request revisado por un compañero**.

Este repo es un **template nuevo**: parte de cheapGPT con los refactorings de la Misión 2 ya
aplicados. No sigan trabajando sobre el repo de la Misión 2; creen uno nuevo siguiendo el
[Setup](#3-setup).

**Dudas:** cualquier duda relacionada con la misión (el setup, git, GitHub Desktop, las
ramas, los pull requests, las features, la entrega o lo que sea) pueden preguntarla en el
foro de preguntas de la tarea de la Misión 3 en Canvas.

## 2. Conceptos básicos

Antes de empezar, vean la cápsula de git flow, publicada en Canvas: ahí se explica con calma cómo
implementarlo. Lo que sigue es solo un resumen para consultar mientras trabajan.

**Lo que ya vieron en la Misión 2**

- **Commit:** una "foto" de los cambios que hicieron, guardada en el historial con un
  mensaje que explica qué cambió (`git commit -m "mensaje"`).
- **Push:** subir sus commits locales a GitHub (`git push`), para que el resto los vea.
- **Pull:** traer a su computador los commits que otros subieron a GitHub (`git pull`).
- **Conflicto de merge:** pasa cuando dos personas cambian las mismas líneas de un archivo
  y git no sabe con cuál quedarse; alguien tiene que combinarlas a mano.

**Lo nuevo de esta misión**

- **Rama (branch):** una línea de trabajo separada dentro del mismo repo. Lo que commitean
  en su rama no afecta a las demás hasta que se integra. `git checkout -b <nombre>` crea una
  rama nueva y se cambia a ella; `git checkout <nombre>` se cambia a una rama que ya existe.
- **Merge:** integrar los commits de una rama en otra. En esta misión los merges se hacen
  desde GitHub, al aprobar un pull request.
- **Pull request (PR):** una solicitud en GitHub para integrar su rama en otra (por ejemplo,
  `feature/A-...` en `develop`). Muestra los cambios, corre los tests y permite que otra
  persona los revise antes de integrarlos.
- **Code review (revisión de código):** un compañero lee los cambios del PR, comenta líneas
  concretas y decide si se pueden integrar (**Approve**) o si hay que corregir algo
  (**Request changes**).
- **Git flow:** una forma de organizar las ramas del equipo (`main`, `develop` y una rama por
  feature). Se explica en la [sección 5](#5-cómo-se-trabaja-git-flow).

## 3. Setup

**Antes de empezar**, cada integrante necesita:

- Una cuenta de GitHub.
- Git y Python 3.10 o superior instalados. Para revisar si ya los tienen, abran una
  terminal y escriban `git --version` y `python3 --version` (en Windows,
  `python --version`). Si no saben cómo abrir la terminal, o alguno de los dos comandos
  da error, sigan el [Anexo: instalar Python y Git](#12-anexo-instalar-python-y-git).
- Git conectado con su cuenta de GitHub, para poder subir sus cambios. Si en la Misión 2
  ya hicieron push desde su computador, no tienen que hacer nada. Si nunca han subido nada
  a GitHub desde su computador, sigan el
  [Anexo: conectar git con GitHub](#13-anexo-conectar-git-con-github) (toma unos minutos).
  Si van a usar **GitHub Desktop**, no necesitan este anexo: lean primero el recuadro
  [Alternativa a la terminal](#alternativa-desktop) al final del setup.
- Acceso a un LLM de su preferencia (ChatGPT, Gemini, Claude, etc.); la versión gratuita
  basta.

1. **Crear el repo del grupo** (lo hace **un solo integrante**): entren a la página del
   repo plantilla, [ssya333/INF3220-M3](https://github.com/ssya333/INF3220-M3) (es el repo
   donde están leyendo esto), y hagan clic en **Use this template** → **Create a new
   repository**, arriba a la derecha. Elijan un nombre (por ejemplo, `cheapgpt-m3`) y creen
   el repo.

   ![Botón Use this template](docs/img/01-use-template.png)

2. **Arreglar el badge del README** (el mismo integrante, apenas crea el repo). El badge
   es el ícono de tests que está al inicio de este archivo: muestra si los tests pasan o
   fallan en GitHub (ver [GitHub Actions](#10-github-actions)). Para que funcione, hay que
   cambiar un texto de relleno. Conviene hacerlo ahora, antes de agregar a los demás, para
   que cuando clonen el repo ya tengan el arreglo.

   El `README.md` es el archivo que GitHub muestra en la página principal del repo,
   debajo de la lista de archivos (este texto que están leyendo es el README del repo
   plantilla). En la página principal del repo **nuevo**:

   1. Hagan clic en el ícono del lápiz que está arriba a la derecha del README.

      ![Lápiz para editar el README](docs/img/07-editar-readme.png)

   2. Se abre un editor. En la línea 3 dice:
      ```
      ![tests](https://github.com/OWNER/REPO/actions/workflows/tests.yml/badge.svg)
      ```
      Cambien `OWNER/REPO` por su usuario y el nombre del repo (por ejemplo,
      `mi-usuario/cheapgpt-m3`).
   3. Hagan clic en **Commit changes** (botón verde arriba a la derecha) y confirmen.

   Este es el **único** commit que se hace directo en `main`.

3. **Crear la rama `develop`** (el mismo integrante, también **antes** de agregar a los
   demás). Se hace en la página de GitHub:

   1. En la pestaña **Code** del repo, hagan clic en el botón que dice `main` (arriba a la
      izquierda de la lista de archivos).

      ![Botón main](docs/img/28-boton-main.png)

   2. En el cuadro que se abre, escriban `develop` y hagan clic en
      **Create branch develop from main**.

      ![Create branch develop from main](docs/img/29-crear-develop.png)

   3. Ahora hay que dejar `develop` como rama por defecto. Entren a la pestaña **Settings**;
      se abre directamente la sección **General**.

      ![Pestaña Settings, sección General](docs/img/30-settings-general.png)

   4. En **Default branch**, hagan clic en el ícono de las dos flechas junto a `main`.

      ![Ícono de las dos flechas](docs/img/31-default-branch-flechas.png)

   5. En la ventana que se abre, hagan clic en `main` y elijan `develop` de la lista.
      Después hagan clic en **Update** y, en el aviso que aparece, confirmen con
      **I understand, update the default branch**.

      ![Elegir develop como rama por defecto](docs/img/32-default-branch-develop.png)

   Así, al clonar el repo todos quedan directamente en `develop`, y los pull requests
   apuntan a `develop` sin que tengan que acordarse.

4. **Agregar a los colaboradores** (el mismo integrante):

   1. En el repo **nuevo** del grupo, entren a **Settings** (en la barra de arriba).

      ![Pestaña Settings](docs/img/02-settings.png)

   2. En el menú de la izquierda, entren a **Collaborators**.

      ![Menú Collaborators](docs/img/03-collaborators.png)

   3. Hagan clic en **Add people** y agreguen, uno por uno, a los otros dos integrantes y
      al usuario **`ssya333`** (equipo docente), que es quien revisa el repo. Cada persona
      tiene que **aceptar la invitación** que le llega por correo antes de poder tener
      acceso al repo. **Ojo: la invitación vence a los 7 días.** Si vence, quien creó el
      repo tiene que volver a invitarlos.

      ![Botón Add people](docs/img/04-add-people.png)

5. **Copiar la URL del repo del grupo** (cada integrante): en la página del repo del grupo,
   hagan clic en el botón verde **Code**…

   ![Botón Code](docs/img/05-boton-code.png)

   …y, en la pestaña **HTTPS**, copien la URL con el ícono de copiar. En su repo va a
   aparecer su usuario y el nombre de su repo, no el de la imagen.

   ![Copiar la URL](docs/img/06-copiar-url.png)

6. **Clonar y preparar el entorno** (cada integrante). Peguen la URL que copiaron en vez
   de `<url-del-repo-del-grupo>`:
   ```bash
   git clone <url-del-repo-del-grupo>
   cd <nombre-del-repo-del-grupo>
   python3 -m venv venv       # en Windows: python -m venv venv
   source venv/bin/activate   # en Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```
   Explicación: `git clone` descarga el repo a su computador; `cd` entra a la
   carpeta; `python3 -m venv venv` crea un entorno virtual (una carpeta `venv/` con un
   Python solo para este proyecto); `source ...activate` lo activa; y `pip install` instala
   ahí las librerías que usa cheapGPT, que están listadas en `requirements.txt` (entre
   ellas Flask, para correr la app, y pytest, para los tests). No hay que instalar nada más.

   De aquí en adelante, todos los comandos se corren dentro de la carpeta del repo y con
   el entorno activado. Para saber si está activado:
   - En la mayoría de las terminales aparece `(venv)` al inicio de la línea.
   - Si la suya no lo muestra, corran `which python` (en Windows: `where python`): si
     está activado, la primera ruta que aparece termina en `venv/bin/python` (en Windows,
     `venv\Scripts\python.exe`).

   El entorno queda activado solo en la terminal donde lo activaron. **Si abren una
   terminal nueva**, revisen si está activado y, si no, actívenlo de nuevo con
   `source venv/bin/activate` (en Windows: `venv\Scripts\activate`). La terminal de
   VS Code, si tienen instalada la extensión de Python, suele activarlo sola.

   Para revisar que quedaron en `develop`, corran `git branch`: tiene que aparecer
   `* develop`. Si aparece `* main`, es porque clonaron antes del paso 3; corran
   `git checkout develop`.

   **Si algo falla:**
   - **`python3 -m venv venv` da error** (`command not found`, `No module named venv` o
     `ensurepip is not available`): les falta Python o el módulo `venv`. Sigan el
     [Anexo: instalar Python y Git](#12-anexo-instalar-python-y-git).
   - **En Windows (PowerShell), `venv\Scripts\activate` dice que la ejecución de scripts
     está deshabilitada:** corran una vez
     `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, contesten `S` (o `Y`) y
     vuelvan a activar el entorno.
   - **Al correr la app o los tests aparece `ModuleNotFoundError: No module named ...`**
     (por ejemplo, `dotenv` o `flask`): es casi seguro que el entorno **no está
     activado**. Actívenlo y vuelvan a intentar.
   - **Si su problema no está en esta lista, o nada de esto les funciona:** pregunten en
     el foro de preguntas de la tarea de la Misión 3 en Canvas, con un pantallazo del
     comando y del error, e indiquen su sistema operativo.
7. **Revisar que git sepa quiénes son** (cada integrante, dentro de la carpeta del repo):
   ```bash
   git config user.email
   ```
   GitHub asocia cada commit a una cuenta según este email, no según quién hace el push:
   así se ve quién implementó cada feature y quién resolvió cada conflicto. Si el comando
   no muestra nada, o muestra un email que no está en su cuenta de GitHub, configúrenlo.
   Hay dos opciones; elijan una:

   - **Solo para este repo** (dentro de la carpeta del repo):
     ```bash
     git config user.name "Tu Nombre"
     git config user.email "tu-email-de-github@ejemplo.com"
     ```
   - **Para todos los repos de su computador**, agregando `--global`. Así no tienen que
     volver a hacerlo en otros repos (si lo hicieron así en la Misión 2, ya está listo):
     ```bash
     git config --global user.name "Tu Nombre"
     git config --global user.email "tu-email-de-github@ejemplo.com"
     ```
8. **Configurar la estrategia de pull** (cada integrante, dentro de la carpeta del repo):
   ```bash
   git config pull.rebase false
   ```
   Cuando su rama y `develop` avanzan en paralelo, git necesita saber cómo combinar los
   cambios al hacer `git pull`; si no se lo dicen, se detiene con el error `fatal: Need to
   specify how to reconcile divergent branches`. Con esta línea, `git pull` siempre hace
   **merge**. Va sin `--global`, así que hay que repetirla en este repo aunque la hayan
   corrido en la Misión 2.
9. **Correr la app** (Flask ya quedó instalado en el paso 6):
   ```bash
   flask --app cheapgpt.app run --port 5050
   ```
   Abran `http://127.0.0.1:5050` y prueben el chat, `/planes`, `/reclamo` y `/excusas`.
   Para detener la app, presionen `Ctrl+C` en la terminal.
10. **Correr los tests** (pytest también quedó instalado en el paso 6):
    ```bash
    pytest
    ```
    Al final deberían ver `67 passed`. **Todos los tests tienen que pasar**, ahora y antes
    de cada push. Si alguno falla antes de que hayan cambiado nada, revisen que el entorno
    esté activado (ver paso 6); si sigue fallando, pregunten en el foro de preguntas de la
    tarea de la Misión 3 en Canvas.
11. **API key opcional**: si quieren que el bot use un LLM de verdad (Groq, gratis),
    sigan estos pasos. Sin key, la app funciona igual con un bot falso (`FakeLLMClient`)
    que responde con frases fijas. (No hace falta esto para entregar la misión).

    1. Creen una cuenta gratis en [console.groq.com](https://console.groq.com) (no pide
       tarjeta) y generen una API key en **API Keys → Create API Key**. Si ya tienen la de
       la Misión 2, pueden usar la misma.
    2. Copien `.env.example` a `.env`:
       ```bash
       cp .env.example .env       # en Windows: copy .env.example .env
       ```
    3. Peguen su key en `.env`:
       ```
       GROQ_API_KEY=gsk_tu_key_aca
       ```
    4. Reinicien la app (`Ctrl+C` y vuelvan a correr
       `flask --app cheapgpt.app run --port 5050`) y prueben el chat. Si la key es válida,
       las respuestas ya no van a ser siempre las mismas 3 frases del bot falso, sino texto
       generado por el modelo.
    5. **Nunca comiteen su `.env` ni su key** (ya está en `.gitignore`, pero revisen con
       `git status` antes de cada commit).

<a id="alternativa-desktop"></a>

> **Alternativa a la terminal: GitHub Desktop.** Con el entorno ya instalado, el resto de
> la misión pueden trabajarlo con **GitHub Desktop**, un programa oficial de GitHub que
> permite hacer con botones, sin escribir comandos de git: **crear y cambiar de rama**,
> **commit**, **push**, **pull**, ver qué archivos cambiaron, ver el historial y
> **resolver conflictos** abriéndolos directo en VS Code. La terminal se sigue necesitando
> para correr `pytest` y la app, y los pull requests y las revisiones se hacen igual en la
> página de GitHub. Es opcional y gratis, pero **hay que descargarlo e instalarlo** desde
> [desktop.github.com](https://desktop.github.com). Cómo instalarlo y usarlo está en el
> [Anexo: usar GitHub Desktop](#14-anexo-usar-github-desktop-en-vez-de-la-terminal).
>
> Si deciden usarlo **desde el principio**, se ahorran pasos del setup, porque GitHub
> Desktop inicia sesión con su cuenta solo:
> - No necesitan el [Anexo: conectar git con GitHub](#13-anexo-conectar-git-con-github)
>   (GitHub CLI).
> - En el paso 6, clonan con el botón **Open with GitHub Desktop** en vez de `git clone`
>   y `cd`, y en la terminal corren solo los comandos del entorno.
> - Se saltan el paso 7 (nombre y email), porque GitHub Desktop se los pide al iniciar
>   sesión.
> - Se saltan el paso 8 (`git config pull.rebase false`), porque GitHub Desktop ya hace
>   merge al hacer pull.
>
> El resto de los pasos (1 a 5 y 9 a 11) son iguales. El detalle está en la parte 3 del anexo.

## 4. Reglas

- **No modifiquen los tests existentes de `tests/`.** Siguen siendo el contrato: si su
  feature rompe un test existente, la feature está mal. Sí pueden (y deben) **agregar tests
  nuevos**: cada feature tiene que venir con al menos un test que la verifique.
- Corran `pytest` antes de cada push. Todos los tests tienen que pasar.
- **Nada de push directo a `main` ni a `develop`** (salvo el commit del badge del paso 2
  del setup): todo entra por un pull request aprobado. GitHub no se los va a bloquear, pero
  se revisa en el historial y se descuenta.
- **Ningún PR de feature se integra sin code review.** Antes de hacer merge, uno de los otros
  dos integrantes tiene que dejar su revisión en el PR: comentarios en
  **Files changed** y, al final, **Approve**. GitHub tampoco bloquea el botón
  **Merge pull request**, así que depende de ustedes esperar la revisión.
- No usen `git push --force`, `git rebase` ni squash, y no borren ramas ni commits ajenos.

## 5. Cómo se trabaja: git flow

En la Misión 2 vieron lo que pasa al pushear directo a `main`: cualquier error lo rompe
para todos y nadie revisa el código antes de que llegue. Para evitarlo, van a trabajar con
una versión simplificada de **git flow**:

```
main      ●───────────────────────────────────────────●   (versión entregada)
           \                                         /
develop     ●─────────●─────────●─────────●─────────●     (integración)
             \       /  \      /  \      /
feature/A     ●──●──●    \    /    \    /
feature/B                 ●──●      \  /
feature/C                            ●●
```

Cada `●` es un commit y cada línea es una rama. Las líneas diagonales que salen de
`develop` son ramas nuevas; las que vuelven son merges (pull requests aprobados).

- **`main`**: la versión "en producción". Solo recibe cambios desde `develop`, al final.
- **`develop`**: donde se integran las features a medida que se aprueban.
- **`feature/...`**: una rama por feature, creada desde `develop`. Cuando la feature está
  lista y revisada, vuelve a `develop` con un PR.

El git flow completo también tiene ramas `release` y `hotfix`; en esta misión no las usamos.

Si usan GitHub Desktop, los botones equivalentes a cada comando de esta sección están en
el [Anexo: usar GitHub Desktop](#14-anexo-usar-github-desktop-en-vez-de-la-terminal).

### 5.1. Desarrollar una feature

1. Partan desde un `develop` actualizado y creen su rama:
   ```bash
   git checkout develop
   git pull
   git checkout -b feature/<rol>-<nombre-corto>     # ej: feature/A-prioridad-critica
   ```
   La primera línea los deja en `develop`, la segunda trae lo último que haya en GitHub y
   la tercera crea su rama a partir de ahí.
2. Implementen la feature (con ayuda de IA, ver [sección 7](#7-uso-de-ia)). Commiteen
   seguido, con mensajes que expliquen qué hicieron.
3. Corran `pytest`. Todos los tests tienen que pasar.
4. Suban su rama:
   ```bash
   git push -u origin feature/<rol>-<nombre-corto>
   ```
   El `-u origin ...` solo hace falta en el primer push de la rama; después basta con
   `git push`.

### 5.2. Abrir el pull request

1. En GitHub aparecerá un aviso amarillo con el botón **Compare & pull request** (o vayan a
   la pestaña **Pull requests → New pull request**).
2. Revisen que diga **base: `develop`** ← **compare: `feature/...`**. Si dice `main`, cámbienlo.
3. Completen la descripción (la plantilla ya viene con las secciones que hay que llenar:
   feature, prompt usado, qué cambiaron de la respuesta de la IA y cómo probarlo).
4. En **Reviewers**, a la derecha, asignen como revisor a uno de sus dos compañeros (ver
   [sección 6](#6-roles-y-revisiones)).
5. Esperen a que el check de **Actions** esté en verde (ver
   [GitHub Actions](#10-github-actions)).

### 5.3. Revisar el PR de un compañero

1. Abran el PR y vayan a la pestaña **Files changed**.
2. Para comentar una línea, pasen el mouse sobre ella y hagan clic en el **+** azul. Escriban
   el comentario y elijan **Start a review**.
3. Cuando terminen, hagan clic en **Review changes** (arriba a la derecha) y elijan:
   - **Request changes** si hay algo que se debe corregir antes de integrar.
   - **Approve** si está listo.
4. Qué revisar (no hace falta saber programar para esto):
   - Prueben la feature en su computador con los casos de la sección "Cómo revisar cada
     feature" de la issue de su grupo. En su terminal, dentro de la carpeta del repo (da lo
     mismo en qué rama estén), corran `git fetch` y `git checkout feature/...` (la rama de su
     compañero), y corran la app. Detengan la app y corran `pytest`: todos los tests tienen
     que pasar. Al terminar, vuelvan a su rama con `git checkout feature/<rol>-<nombre-corto>`.
   - Revisen que haya un test nuevo en **Files changed**.
   - Si hay algo del código que no entienden, dejen una pregunta en esa línea: el autor
     tiene que poder explicarlo.

En el comentario de **Review changes**, cuenten qué casos probaron y qué resultado
obtuvieron. Un "se ve bien" no basta. Si algún caso falla, elijan **Request changes** y digan
cuál.

Si reciben cambios solicitados, corríjanlos en su misma rama (si estaban en otra, vuelvan con
`git checkout feature/<rol>-<nombre-corto>`), hagan commit y `git push`: el PR se actualiza
solo, no hay que abrir otro. Respondan los comentarios en el PR y vuelvan a pedir revisión
(ícono 🔄 junto al nombre del revisor, en **Reviewers**).

Quien revisó vuelve a probar antes de aprobar. Como ya tiene la rama de su compañero en su
computador, tiene que traer los arreglos:

```bash
git checkout feature/<rama-del-companero>
git pull
```

### 5.4. Integrar a `develop`

Con el PR aprobado y el check en verde, **el autor** hace clic en **Merge pull request**
usando la opción **Create a merge commit** (no "Squash" ni "Rebase").

Si GitHub dice que la rama tiene conflictos con `develop`, resuélvanlos en su rama:
```bash
git checkout feature/<rol>-<nombre-corto>
git pull --no-edit origin develop    # trae develop y deja los conflictos marcados
# resuelvan los conflictos y corran pytest
git add .
git commit -m "Resuelve conflicto con develop"
git push
```
`--no-edit` evita que git abra un editor para escribir el mensaje del merge. Si
`git pull --no-edit origin develop` no muestra ningún `CONFLICT`, es porque cambiaron
partes distintas del código y git juntó todo solo: corran `pytest` y, si pasa, hagan
`git push`.

Para resolver un conflicto, **hablen con el compañero cuya feature chocó con la suya**:
pregúntenle qué cambió y revisen juntos el código de los dos en sus PR. Igual que en la
Misión 2, resolver un conflicto **no es elegir un lado**: el resultado tiene que conservar
**todas** las features involucradas, combinadas. Si al resolver se descarta la feature de un
compañero, esa feature se considera no implementada. Antes de commitear el merge: no puede
quedar ningún marcador (`<<<<<<<`, `=======`, `>>>>>>>`) y `pytest` tiene que pasar. Si se
pierden a mitad de camino, `git merge --abort` los deja como estaban antes del pull.

Después de cada merge, todos actualizan su `develop` local con `git checkout develop` y
`git pull`.

### 5.5. Integrar a `main`

Cuando las 3 features estén en `develop` y el check esté en verde, un integrante abre un PR
con **base: `main`** ← **compare: `develop`**, otro integrante lo revisa y lo aprueba, y se
integra con **Create a merge commit**.

### 5.6. ¿Terminal, VS Code o GitHub Desktop?

Todo lo de git (crear ramas, commitear, pushear) se puede hacer desde la terminal, desde el
panel **Source Control** de VS Code o desde [GitHub Desktop](https://desktop.github.com)
(ver el [Anexo: usar GitHub Desktop](#14-anexo-usar-github-desktop-en-vez-de-la-terminal)).
Usen el que les acomode. Los PRs y las revisiones se hacen en la página de GitHub.

## 6. Roles y revisiones

Cada grupo de 3 se asigna los roles **A**, **B** y **C**. Cada integrante implementa **la
feature de su rol** (ver [sección 8](#8-features)).

Cada PR lo revisa **cualquiera de los otros dos integrantes**: pónganse de acuerdo según
quién esté disponible. Lo que no puede faltar es que cada PR tenga, antes del merge, una
revisión de alguien que no sea el autor, que diga qué probó, y su **Approve**. Si pueden,
repártanse las revisiones para que todos revisen al menos una vez.

## 7. Uso de IA

Cada feature se implementa con ayuda de IA, usando **el LLM de su preferencia** (ChatGPT,
Gemini, Claude, etc.; la versión gratuita basta). Le van a copiar el contexto y los archivos a
mano: **peguen el contenido de los archivos como texto** en el chat, en vez de adjuntarlos (las
versiones gratuitas suelen limitar la cantidad de archivos adjuntos).

La IA no conoce su proyecto: si le piden "agrega un cupón de descuento" sin más, va a
inventar código que no calza. Denle siempre:

1. El **contexto del proyecto** (sección [Contexto del proyecto](#9-contexto-del-proyecto-para-pegarle-a-la-ia)
   de este README).
2. El **contenido de los archivos** que hay que modificar, incluido el archivo de tests.
   Cuáles son está en la issue de su grupo, en la columna "Archivos a modificar" de su
   feature: péguenle esos y no otros.
3. **Lo que tiene que hacer su feature**: copien de la issue el texto de la columna "Para qué y
   qué hace".
4. **Qué esperan de vuelta**: que les diga dónde modificar y qué cambiar, sin reescribir todo.

Las versiones gratuitas tienen un límite de uso, así que cuiden el largo de la conversación:

- **Peguen los archivos una sola vez, al inicio.** Si necesitan corregir algo, sigan en la misma
  conversación ("el test falla con este error: ...") en vez de volver a pegar todo.
- **Si su LLM dice que el mensaje es muy largo**, peguen del archivo de tests solo los imports,
  los helpers y un test de ejemplo, en vez del archivo completo.

### Prompt de ejemplo

````
Estoy trabajando en cheapGPT, una app web en Python con Flask. Te dejo el contexto del
proyecto, los archivos relevantes y la funcionalidad que tengo que agregar.

## Contexto del proyecto
<peguen aquí la sección "Contexto del proyecto" del README>

## Archivos
### cheapgpt/support/ticket_service.py
```python
<peguen aquí el contenido completo del archivo>
```
### tests/test_ticket_service.py
```python
<peguen aquí el contenido completo del archivo>
```

## Funcionalidad
<peguen aquí el texto "Para qué y qué hace" de su feature, de la issue>

## Lo que necesito
- Indícame archivo por archivo qué modificar: en qué función o después de qué línea, y el
  código exacto que debo agregar o cambiar. No me devuelvas archivos completos.
- Sigue el estilo del código existente y mantén la solución lo más simple posible.
- No modifiques los tests existentes. Agrega al menos un test nuevo en el archivo de
  tests que corresponda.
- Explícame brevemente cada cambio.
````

Lean lo que les responde antes de copiarlo: **ustedes son responsables del código que
suben**, no la IA. Si algo no lo entienden, pregúntenle a la IA o a su grupo antes de
commitearlo. En la descripción del PR tienen que pegar el prompt que usaron y contar qué
cambiaron de la respuesta.

## 8. Features

A cada grupo se le asignará un paquete de 3 features, una por rol. Cuando agreguen a
`ssya333` como colaborador, el equipo docente va a publicar el paquete de su grupo en una
**issue** de su repo (pestaña **Issues**). La issue parte explicando qué parte de la app van a
mejorar, cómo funciona hoy y qué queremos agregarle; después vienen las 3 features en una
tabla con el siguiente formato. La tabla de abajo es solo un ejemplo del formato: no está
vacía por error ni la tienen que llenar ustedes.

| Rol | Feature | Archivos a modificar | Para qué y qué hace |
|---|---|---|---|
| A | Nombre de la feature | `cheapgpt/.../archivo.py`, `tests/test_....py` | Para qué le sirve a la app, qué tiene que hacer y cómo se comporta en los casos borde. |
| B | ... | ... | ... |
| C | ... | ... | ... |

![Pestaña Issues](docs/img/09-issue.png)

Cada feature se resuelve modificando a lo más 3 archivos de código, más un test nuevo.
Todas se pueden probar en la app. A diferencia de la Misión 2, la issue **no trae el código**:
cada uno lo escribe con ayuda de IA ([sección 7](#7-uso-de-ia)). El foco de esta misión es
**trabajar en equipo con git flow**: cada uno en su rama, todo entra por un pull request
revisado por un compañero, los conflictos se resuelven combinando el trabajo de todos y los
tests se mantienen en verde.

> **Importante:** las 3 features de su paquete modifican la misma parte del código. Esto es
> intencional: así se generan los conflictos de merge que tendrán que resolver al integrar a
> `develop`. El que integra después es quien los resuelve, en su rama
> ([sección 5.4](#54-integrar-a-develop)).

## 9. Contexto del proyecto (para pegarle a la IA)

cheapGPT es una app web en **Python 3** con **Flask** y plantillas **Jinja2**. Los tests usan
**pytest**. No hay base de datos: todo se guarda en memoria mientras corre la app.

```
cheapgpt/
├── app.py                    # Crea la app Flask y define las rutas (/, /planes, /reclamo, /excusas)
├── billing/pricing.py        # calculate_plan_price(plan, months): precio con descuento e IVA
├── chat/
│   ├── bot.py                # CheapGPTBot: arma el prompt, llama al LLM y formatea la respuesta
│   ├── conversation.py       # Conversation: historial de mensajes (máximo 20)
│   ├── persona.py            # MOODS, system prompt por humor y format_reply (emoji, firma)
│   └── quota.py              # MessageQuota: cupo diario de mensajes según plan
├── llm/client.py             # LLMClient: GroqClient (real) y FakeLLMClient (respuestas fijas)
├── support/
│   ├── excuses.py            # ExcuseService: genera excusas por caídas del servicio
│   └── ticket_service.py     # TicketService: registra reclamos y calcula su prioridad
├── templates/                # HTML (Jinja2): base, chat, plans, complaint, excuses
└── static/                   # CSS y JS de la intro animada
tests/                        # Un archivo test_<módulo>.py por módulo; fixtures en conftest.py
```

- **Planes**: `gratis`, `barato`, `premium_economico`.
- **Humores del bot**: `chistoso`, `sarcastico`, `dramatico`.
- Los errores de validación se lanzan como `ValueError` y las rutas los muestran en la página.
- Los tests de las rutas usan el fixture `client` (de `conftest.py`) con un `FakeLLMClient`.

## 10. GitHub Actions

GitHub Actions es un servicio de GitHub que corre los tests automáticamente. Este repo
ya viene configurado: **cada vez que alguien hace push y en cada pull request**, GitHub
corre `pytest` en sus servidores (tarda uno o dos minutos) y muestra el resultado:

- Un **check verde** (✓) significa que todos los tests pasan.
- Uno **rojo** (✗) significa que algo se rompió; típicamente, una feature que rompió un
  test existente o un conflicto mal resuelto.

Dónde verlo:
- En cada PR, abajo, junto al botón de merge.
- En la página principal del repo, al lado del último commit (arriba de la lista de
  archivos), aparece el ✓ o la ✗.
- En la pestaña **Actions** del repo (en la barra de arriba, junto a Issues y Settings)
  está la lista de todas las ejecuciones; hagan clic en una para ver el detalle y qué
  test falló.
- El badge del README también muestra si el último resultado fue verde o rojo.

![Pestaña Actions](docs/img/08-actions.png)

**Revísenlo después de cada push. No integren un PR con el check en rojo.**

## 11. Entregable

Se evalúa **el repo del grupo** a la fecha de entrega: el código, el historial, los pull
requests y sus revisiones. No hay informe.

1. **Link del repo:** un integrante sube el link del repo del grupo en Canvas, en la tarea de
   la Misión 3.
2. **Acceso:** el usuario `ssya333` tiene que estar agregado como colaborador desde el
   inicio (paso 4 del setup), sea el repo público o privado.
3. **Estado final:** las 3 features están en `develop` y en `main`, y el último check de
   Actions está en verde.
4. **Pull requests:** cada integrante tiene un PR propio de `feature/...` a `develop`, con la
   descripción completa, revisado y aprobado por otro integrante. Además hay
   un PR de `develop` a `main`.
5. **Revisiones:** cada PR de feature tiene una revisión de otro integrante que probó la
   feature en su computador y cuenta en su comentario qué casos probó y qué resultado obtuvo.
6. **Nada después de la fecha:** se evalúa lo que esté integrado antes de la fecha de entrega
   (o de atraso, si corresponde).

## 12. Anexo: instalar Python y Git

**1. Abrir una terminal.** La terminal es la ventana donde se escriben los comandos de
este enunciado.

- **macOS:** presionen `Cmd + Espacio`, escriban **Terminal** y presionen Enter.
- **Windows:** abran el menú Inicio, escriban **PowerShell** y ábranlo. Una vez que
  instalen Git, también pueden usar **Git Bash**.
- **Linux:** presionen `Ctrl + Alt + T`.
- **VS Code** (o el editor que usen) también trae una terminal. En VS Code, con el
  proyecto abierto, usen el menú **Terminal → New Terminal** (en Mac, el menú está en la
  barra de arriba de la pantalla; en Windows y Linux, arriba de la ventana de VS Code).
  Si no lo encuentran, sirve **View → Terminal** o el atajo ``Ctrl + ` `` (puede cambiar
  según el teclado).

**2. Revisar si ya tienen Git y Python.** En la terminal, escriban cada línea y presionen
Enter:

```bash
git --version
python3 --version     # en Windows: python --version
```

Si los tienen, van a ver algo como esto (los números pueden ser otros):

```
git version 2.39.5
Python 3.12.4
```

Si ambos muestran una versión, y la de Python es 3.10 o superior, no tienen que
instalar nada. Si alguno dice `command not found`, `no se reconoce como un comando` o
muestra una versión de Python más antigua, sigan los pasos de su sistema operativo:

**macOS**

1. Git: corran `xcode-select --install` en la terminal y acepten la instalación.
2. Python: descarguen el instalador de [python.org/downloads](https://www.python.org/downloads/)
   y ábranlo. Viene con `venv` incluido (`venv` es la herramienta de Python para crear el
   entorno virtual del paso 6 del setup).

**Windows**

1. Git: descarguen e instalen [Git for Windows](https://git-scm.com/download/win) con las
   opciones por defecto. Trae **Git Bash**, una terminal para Windows que acepta los
   mismos comandos que la de macOS y Linux. Pueden usarla en vez de PowerShell.
2. Python: descarguen el instalador de [python.org/downloads](https://www.python.org/downloads/).
   En la primera pantalla del instalador, **marquen la casilla "Add python.exe to PATH"**
   antes de hacer click en *Install Now*.
3. En Windows el comando es `python` en vez de `python3`.

**Linux (Ubuntu/Debian)**

```bash
sudo apt update
sudo apt install git python3 python3-venv
```
En Ubuntu, `venv` viene en un paquete aparte (`python3-venv`): si `python3 -m venv venv`
da error, es porque falta ese paquete.

Después de instalar, **cierren y vuelvan a abrir la terminal** y revisen de nuevo las
versiones. Si sigue dando error, pregunten en el foro de preguntas de la tarea de la
Misión 3 en Canvas, con un pantallazo del comando y del error, indicando su sistema
operativo.

## 13. Anexo: conectar git con GitHub

GitHub no deja subir cambios (`git push`) con la contraseña de su cuenta: si lo intentan,
falla con `Password authentication is not supported`. O sea, sin este paso **no van a
poder hacer push** (y si el repo es privado, tampoco `git clone`). La forma más simple de
conectar git con su cuenta es con **GitHub CLI**, un programa oficial de GitHub. Se hace
una sola vez por computador.

Si ya han hecho push a GitHub desde su computador (por ejemplo, en la Misión 2), ya está
conectado y pueden saltarse este anexo. Si van a usar GitHub Desktop, tampoco lo
necesitan: GitHub Desktop inicia sesión solo (ver
[Anexo: usar GitHub Desktop](#14-anexo-usar-github-desktop-en-vez-de-la-terminal)). En
Windows, Git for Windows a veces abre el navegador para iniciar sesión la primera vez que
hacen push; si eso les funciona, tampoco necesitan este anexo.

**1. Instalar GitHub CLI.**

- **macOS y Windows:** descarguen el instalador desde [cli.github.com](https://cli.github.com)
  (botón *Download*) y ábranlo.
- **Linux:** sigan las instrucciones de
  [instalación para Linux](https://github.com/cli/cli/blob/trunk/docs/install_linux.md).

Cierren y vuelvan a abrir la terminal, y revisen que quedó instalado con `gh --version`.

**2. Iniciar sesión.** En la terminal, corran:

```bash
gh auth login
```

Les va a hacer unas preguntas. Muévanse con las flechas y elijan con Enter:

| Pregunta | Respuesta |
|---|---|
| Where do you use GitHub? | **GitHub.com** |
| What is your preferred protocol for Git operations? | **HTTPS** |
| Authenticate Git with your GitHub credentials? | **Yes** |
| How would you like to authenticate GitHub CLI? | **Login with a web browser** |

Después les muestra un código (algo como `ABCD-1234`). Cópienlo, presionen Enter, y en el
navegador que se abre peguen el código y autoricen.

**3. Revisar que funcionó.** Corran:

```bash
gh auth status
```

Si dice `Logged in to github.com account <su-usuario>`, ya pueden hacer `git clone` y
`git push` sin que les pida contraseña.

## 14. Anexo: usar GitHub Desktop en vez de la terminal

**GitHub Desktop** es un programa oficial de GitHub que permite clonar, crear ramas, hacer
commit, push y pull con botones, sin escribir comandos de git. Es **opcional**: hace
exactamente lo mismo que los comandos de este enunciado, y en un mismo grupo unos pueden
usar la terminal y otros GitHub Desktop.

**Ojo:** GitHub Desktop solo reemplaza los comandos de **git**. El entorno virtual, la app
(`flask ...`) y los tests (`pytest`) se siguen corriendo en la terminal, y los pull
requests y las revisiones se siguen haciendo en la página de GitHub.

### 1. Descargar e iniciar sesión

Si ya lo usaron en la Misión 2, sáltense esta parte.

1. Descarguen GitHub Desktop desde [desktop.github.com](https://desktop.github.com),
   instálenlo y ábranlo.
2. En la pantalla de bienvenida, hagan clic en **Sign in to GitHub.com**. Se abre el
   navegador: autoricen con su cuenta de GitHub y acepten volver a GitHub Desktop.

   ![Sign in to GitHub.com](docs/img/10-desktop-sign-in.png)

3. En **Configure Git**, dejen marcado **Use my GitHub account name and email address** y
   hagan clic en **Finish**. Esto reemplaza el paso 7 del setup.

   ![Configure Git](docs/img/11-desktop-configure-git.png)

Con esto, GitHub Desktop ya queda conectado a su cuenta y **no necesitan el
[Anexo: conectar git con GitHub](#13-anexo-conectar-git-con-github)**.

### 2. Qué botón hace lo mismo que cada comando

| En la terminal | En GitHub Desktop |
|---|---|
| `git clone <url>` | En la página del repo, botón verde **Code** → **Open with GitHub Desktop** → **Clone**. |
| Abrir el proyecto en VS Code | Botón **Open in Visual Studio Code** (o menú **Repository → Open in Visual Studio Code**). |
| Abrir una terminal en la carpeta del repo (`cd ...`) | Menú **Repository → Open in Terminal**. |
| `git branch` (en qué rama estoy) | Botón **Current branch** (arriba, al centro): muestra el nombre de la rama actual. |
| `git checkout <rama>` | **Current branch** → elijan la rama de la lista. |
| `git checkout -b <rama>` | **Current branch** → **New branch**, escriban el nombre y elijan crearla a partir de `develop`. |
| `git status` | Pestaña **Changes** (a la izquierda): los archivos modificados y las líneas que cambiaron. |
| `git add` + `git commit -m "mensaje"` | En **Changes**, escriban el mensaje en **Summary** y hagan clic en **Commit to &lt;rama&gt;**. |
| `git push -u origin <rama>` (primer push de una rama) | Botón **Publish branch**. |
| `git push` | Botón **Push origin**. |
| `git pull` | Botón **Fetch origin** (revisa si hay cambios en GitHub) y después **Pull origin** (los trae). |
| `git pull --no-edit origin develop` | **Fetch origin** y después menú **Branch → Update from develop**. |
| `git merge --abort` | Botón **Abort Merge** de la ventana de conflictos. |
| `git log` | Pestaña **History**. |

### 3. El setup con GitHub Desktop

Si ya hicieron el setup con la terminal, no tienen que repetir nada: en GitHub Desktop
vayan a **File → Add local repository**, elijan la carpeta del repo y sigan con la
parte 4. Si todavía no lo hacen, los pasos 1 a 5 del setup son iguales, y el paso 6 cambia
así:

1. En la página del repo del grupo, hagan clic en el botón verde **Code** y después en
   **Open with GitHub Desktop**. El navegador les pregunta si quieren abrir GitHub
   Desktop: acepten.

   ![Open with GitHub Desktop](docs/img/12-desktop-open-with.png)

2. En GitHub Desktop se abre la ventana **Clone a Repository**. En **Local Path** está la
   carpeta donde se va a guardar el repo (pueden cambiarla con **Choose...**). Hagan clic
   en **Clone**.

   ![Clonar el repo](docs/img/13-desktop-clone.png)

3. Revisen que el botón **Current branch** diga `develop`. Si dice `main`, es porque
   clonaron antes del paso 3 del setup: hagan clic en **Current branch** y elijan
   `develop`.
4. Abran una terminal en la carpeta del repo con **Repository → Open in Terminal** (o la
   terminal de VS Code, ver el punto siguiente) y corran solo los comandos del entorno, sin
   `git clone` ni `cd`:

   ```bash
   python3 -m venv venv       # en Windows: python -m venv venv
   source venv/bin/activate   # en Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

5. Para abrir el proyecto en VS Code, usen el botón **Open in Visual Studio Code**. Si no
   aparece, elijan VS Code en **Settings → Integrations** (en Windows,
   **File → Options → Integrations**).

   ![Abrir en VS Code](docs/img/14-desktop-abrir-vscode.png)

El paso 7 ya lo hicieron al iniciar sesión, y **el paso 8 no lo necesitan**: GitHub
Desktop ya combina los cambios con merge al hacer pull. Los pasos 9, 10 y 11 son iguales.

### 4. Una feature con GitHub Desktop

Las reglas y el orden de la [sección 5](#5-cómo-se-trabaja-git-flow) no cambian; solo
cambian los botones.

**Crear su rama (5.1):**

1. Hagan clic en **Fetch origin** (trae lo nuevo de GitHub, por ejemplo la rama `develop`).
   Después revisen que **Current branch** diga `develop`; si no, hagan clic ahí y elíjanla
   de la lista. Si aparece **Pull origin**, hagan clic para tener `develop` al día.

   ![Current branch en develop](docs/img/33-desktop-develop.png)

2. Hagan clic en **Current branch** y, en el menú que se abre, en **New Branch**.

   ![Botón New Branch](docs/img/34-desktop-new-branch.png)

3. Escriban el nombre de su rama (por ejemplo, `feature/A-prioridad-critica`) y revisen
   que la ventana diga que se crea a partir de `develop`. Hagan clic en **Create Branch**.
   Desde ahora, **Current branch** dice el nombre de su rama.

   ![Ventana Create a Branch](docs/img/35-desktop-create-branch.png)

**Implementar la feature y hacer commit:**

4. Abran en VS Code los archivos que les toca modificar (con **Open in Visual Studio
   Code**), hagan los cambios y guarden.

   ![Archivo abierto en VS Code](docs/img/15-desktop-abrir-archivo.png)

5. Corran `pytest` en la terminal. Todos los tests tienen que pasar.
6. Vuelvan a GitHub Desktop. En la pestaña **Changes** van a ver los archivos que
   cambiaron y, a la derecha, las líneas que cambiaron (en rojo lo que se borró, en verde
   lo que se agregó). Escriban un mensaje que explique el cambio en **Summary** y hagan
   clic en **Commit to feature/...**. El botón tiene que decir el nombre de su rama: si dice
   `develop` o `main`, **no hagan commit**; cámbiense primero a su rama.

   ![Pestaña Changes y botón de commit](docs/img/36-desktop-commit-rama.png)

**Subir la rama y abrir el PR (5.1 y 5.2):**

7. Después del commit, el centro de la ventana muestra **Publish branch**. La primera vez,
   hagan clic ahí (equivale a `git push -u origin feature/...`). Las veces siguientes, el
   botón de arriba dice **Push origin**.

   ![Botón Publish branch](docs/img/37-desktop-publish-branch.png)

8. Una vez publicada la rama, el recuadro del centro cambia a **Preview Pull Request**.
   Hagan clic en la flecha junto a ese botón y elijan **Create Pull Request**. Se abre la
   página de GitHub para crear el PR: sigan desde el paso 2 de la
   [sección 5.2](#52-abrir-el-pull-request) (revisar que la base sea `develop`).

   ![Create Pull Request](docs/img/38-desktop-create-pr.png)

**Probar el PR de un compañero (5.3):**

9. Hagan clic en **Fetch origin**, después en **Current branch** y elijan la rama de su
   compañero (aparece en **Other branches** con el nombre `origin/feature/...`). Corran la
   app en la terminal y prueben la feature con los casos de la issue. Al terminar, vuelvan a
   su rama con **Current branch**. Si después su compañero sube arreglos, elijan otra vez su
   rama en **Current branch** y hagan clic en **Fetch origin** y después en **Pull origin**
   para traerlos.

**Si su PR tiene conflictos con `develop` (5.4):**

10. Revisen que **Current branch** diga el nombre de su rama. Hagan clic en
   **Fetch origin** y después en el menú **Branch → Update from develop** (en Mac, el menú
   está en la barra de arriba de la pantalla; en Windows, arriba de la ventana de GitHub
   Desktop).

11. Si hay conflicto, GitHub Desktop muestra la ventana **Resolve conflicts before Merge**
    con los archivos en conflicto. Para cada uno, hagan clic en **Open in Visual Studio
    Code**. No usen **Resolve with Copilot**: el conflicto lo tienen que resolver ustedes.

    ![Ventana de conflictos](docs/img/22-desktop-conflicto.png)

12. En VS Code van a ver los marcadores `<<<<<<<`, `=======` y `>>>>>>>`. Combinen ambos
    cambios (los dos tienen que quedar) y borren los marcadores. Guarden el archivo.

    ![Conflicto en VS Code](docs/img/23-desktop-conflicto-vscode.png)

    ![Conflicto resuelto](docs/img/24-desktop-resuelto-vscode.png)

13. Corran `pytest` en la terminal. Si falla, sigan editando hasta que pase.
14. Vuelvan a GitHub Desktop. La ventana tiene que decir **All conflicted files have been
    resolved**. Hagan clic en **Continue Merge** (equivale a `git add` + `git commit`).

    ![Continue Merge](docs/img/25-desktop-continue-merge.png)

15. Hagan clic en **Push origin**. El PR se actualiza solo; esperen a que el check de
    **Actions** quede en verde.

Si se pierden a mitad de camino, el botón **Abort Merge** de la ventana de conflictos
equivale a `git merge --abort`: los deja como estaban antes.

**Después de cada merge en GitHub:** hagan clic en **Current branch**, elijan `develop`, y
después **Fetch origin** y **Pull origin**.
