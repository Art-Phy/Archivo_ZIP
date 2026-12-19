## Archivo ZIP

<p align="left">
  <img src="https://img.shields.io/badge/python-3.10+-blue.svg" />
  <img src="https://img.shields.io/badge/CLI-ZIP%20Compressor-orange" />
  <img src="https://img.shields.io/badge/Testing-pytest-green" />
  <img src="https://img.shields.io/badge/Status-v1.9.0%20Stable-success" />
  <img src="https://img.shields.io/badge/License-All%20Rights%20Reserved-lightgrey" />
</p>

Herramienta **CLI desarrollada en Python** para comprimir archivos y directorios en formato ZIP de forma sencilla, interactiva o mediante argumentos desde terminal.

Ideal como utilidad ligera para automatizar compresiones, crear archivos ZIP y trabajar con directorios completos sin depender de herramientas externas.

Incluye perfiles de compresión predefinidos para facilitar la creación de archivos ZIP de proyectos de desarrollo, excluyendo automáticamente dependencias, cachés y archivos generados.

---

### Funcionalidades

#### Core

- Compresión de uno o varios archivos en un único archivo ZIP.
- Compresión de directorios.
- Compresión recursiva mediante `--recursive`.
- Preservación de la estructura de carpetas dentro del ZIP.
- Soporte para archivos arrastrados directamente a la terminal.
- Soporte para ejecución mediante argumentos CLI.
- Exclusión personalizada de archivos mediante `--exclude`.
- Exclusiones inteligentes por defecto para archivos temporales y de sistema.
- Posibilidad de desactivar las exclusiones por defecto mediante `--no-default-excludes`.
- Exclusión de directorios completos y de sus archivos internos.
- Perfiles de compresión predefinidos mediante `--profile`.
- Compatibilidad entre perfiles y exclusiones personalizadas.
- Barra de progreso durante la compresión mediante `tqdm`.
- Validación automática de rutas.
- Ignora archivos inexistentes sin interrumpir la ejecución.
- Creación automática de carpetas de salida si no existen.
- Añade automáticamente la extensión `.zip` si falta.
- Prevención de creación de archivos ZIP cuando no existen archivos válidos para comprimir.
- Protección de archivos ZIP existentes cuando no hay archivos válidos para comprimir.
- Soporte para archivos válidos de cero bytes.

#### Modo interactivo

- Menú guiado para seleccionar:
  - Un archivo.
  - Una carpeta.
  - Múltiples archivos.
- Configuración interactiva de compresión recursiva.
- Configuración interactiva de exclusiones recomendadas.
- Selección de perfiles de compresión al comprimir directorios.
- Generación automática del nombre del archivo ZIP.
- Resumen de la operación antes de comprimir, incluyendo el perfil seleccionado.
- Confirmación antes de iniciar la compresión.
- Posibilidad de realizar varias compresiones en una misma sesión.

#### Perfiles de compresión

Archivo ZIP permite seleccionar perfiles predefinidos para adaptar las exclusiones al tipo de proyecto que se desea comprimir.

Actualmente están disponibles los siguientes perfiles:

| Perfil | Descripción |
|--------|-------------|
| `general` | Comportamiento estándar sin exclusiones adicionales. |
| `python` | Excluye entornos virtuales, cachés y archivos generados en proyectos Python. |
| `node` | Excluye dependencias y directorios generados en proyectos Node.js y JavaScript. |

Los perfiles son opcionales y compatibles tanto con las exclusiones por defecto como con las exclusiones personalizadas.

Los patrones duplicados se eliminan automáticamente.

#### Estadísticas de compresión

Después de cada compresión realizada correctamente se muestra información sobre el resultado:

- Número de archivos comprimidos.
- Tamaño original.
- Tamaño final del ZIP.
- Porcentaje de espacio ahorrado.
- Incremento de tamaño cuando el ZIP resulta mayor que los archivos originales.
- Tiempo empleado en la compresión.
- Formateo automático de tamaños en B, KB, MB, GB o TB.
- Gestión de estadísticas cuando el tamaño original es de cero bytes.

Ejemplo:

```text
Compression statistics:
Files:          10927
Original size:  205.1 MB
ZIP size:       70.5 MB
Space saved:    65.6%
Time:           8.07 s
```

Cuando el tamaño original es de cero bytes, el porcentaje de incremento no se muestra como un valor numérico:

```text
Compression statistics:
Files:          1
Original size:  0.0 B
ZIP size:       120.0 B
Size increase:  N/A (original size is zero)
Time:           0.01 s
```

Si no existen archivos válidos para comprimir, no se genera un archivo ZIP ni se muestran estadísticas de compresión.

---

### Project Structure

```text
Archivo_ZIP/
├── src/
│   └── archivo_zip/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── interactive.py
│       ├── profiles.py
│       ├── stats.py
│       └── zipper.py
├── tests/
│   ├── test_cli.py
│   ├── test_cli_integration.py
│   ├── test_interactive.py
│   ├── test_profiles.py
│   ├── test_stats.py
│   └── test_zipper.py
├── .gitignore
├── CHANGELOG.MD
├── LICENSE.md
├── README.md
├── pyproject.toml
└── requirements.txt
```

#### Separación de responsabilidades

- `cli.py` → ejecución principal, argumentos CLI y presentación de resultados.
- `interactive.py` → flujo interactivo y comunicación con el usuario.
- `profiles.py` → definición, validación y gestión de perfiles de compresión.
- `stats.py` → modelos, cálculos y utilidades para estadísticas de compresión.
- `zipper.py` → selección de archivos, gestión de exclusiones y lógica de compresión.
- `tests/` → pruebas unitarias y de integración.

---

### Instalación

Clona el repositorio:

```bash
git clone https://github.com/Art-Phy/Archivo_ZIP.git
cd Archivo_ZIP
```

Crea un entorno virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instala el proyecto y sus dependencias:

```bash
pip install -e .
```

---

### Uso

#### Modo interactivo

```bash
archivo-zip
```

El programa permite seleccionar mediante un menú:

```text
1) One file
2) One folder
3) Multiple files
4) Exit
```

Durante el proceso podrás configurar las opciones disponibles, aceptar automáticamente el nombre sugerido para el ZIP y revisar un resumen antes de confirmar la compresión.

Al seleccionar la compresión de una carpeta, también podrás elegir un perfil de compresión:

```text
Select compression profile:

1) General
2) Python
3) Node.js

Option [1]:
```

Si no se selecciona ninguna opción, se utiliza automáticamente el perfil `general`.

#### Nombre automático del ZIP

En modo interactivo, si no se especifica un destino, Archivo ZIP genera automáticamente un nombre adecuado.

```text
document.pdf       → document.zip
my_project/        → my_project.zip
varios archivos    → archive.zip
```

#### Modo CLI con argumentos

```bash
archivo-zip file1.pdf file2.txt -o backup.zip
```

Ejemplo:

```bash
archivo-zip ~/Desktop/document.pdf -o ~/Desktop/my_backup
```

Resultado:

```text
my_backup.zip
```

#### Compresión recursiva

```bash
archivo-zip my_project -o backup.zip --recursive
```

#### Exclusión de archivos

```bash
archivo-zip my_project \
  -o backup.zip \
  --recursive \
  --exclude "*.log" "*.tmp"
```

También es posible excluir directorios completos:

```bash
archivo-zip my_project \
  -o backup.zip \
  --recursive \
  --exclude "cache" "downloads"
```

Los archivos contenidos en los directorios que coincidan con los patrones de exclusión también serán excluidos.

#### Exclusiones por defecto

```text
.DS_Store
*.pyc
__pycache__
.git
.pytest_cache
```

Para desactivarlas:

```bash
archivo-zip my_project \
  -o backup.zip \
  --recursive \
  --no-default-excludes
```

#### Perfiles de compresión

Los perfiles permiten aplicar conjuntos de exclusiones predefinidos mediante el argumento `--profile`.

##### General

```bash
archivo-zip my_project \
  -o backup.zip \
  --recursive \
  --profile general
```

El perfil `general` no añade patrones de exclusión adicionales.

Las exclusiones por defecto se mantienen activadas salvo que se deshabiliten expresamente.

##### Python

```bash
archivo-zip my_python_project \
  -o backup.zip \
  --recursive \
  --profile python
```

Patrones incluidos en el perfil:

```text
.venv
venv
__pycache__
*.pyc
.pytest_cache
.mypy_cache
*.egg-info
build
dist
```

Este perfil permite comprimir proyectos Python sin incluir entornos virtuales, cachés ni archivos generados durante el desarrollo.

##### Node.js

```bash
archivo-zip my_node_project \
  -o backup.zip \
  --recursive \
  --profile node
```

Patrones incluidos en el perfil:

```text
node_modules
dist
build
coverage
.next
```

Este perfil permite comprimir proyectos Node.js y JavaScript sin incluir dependencias instaladas ni directorios generados durante la compilación o ejecución de pruebas.

> [!IMPORTANT]
> Los perfiles pueden excluir directorios como `build` o `dist`, cuyo contenido podría ser necesario para determinados proyectos o despliegues. Selecciona el perfil adecuado según los archivos que necesites conservar.

##### Combinar perfiles con exclusiones personalizadas

Los perfiles pueden combinarse con patrones de exclusión adicionales:

```bash
archivo-zip my_python_project \
  -o backup.zip \
  --recursive \
  --profile python \
  --exclude "*.log" "*.tmp"
```

En este caso se aplican:

- Las exclusiones por defecto.
- Las exclusiones del perfil Python.
- Las exclusiones personalizadas indicadas por el usuario.

##### Utilizar perfiles sin exclusiones por defecto

```bash
archivo-zip my_python_project \
  -o backup.zip \
  --recursive \
  --profile python \
  --no-default-excludes
```

El argumento `--no-default-excludes` desactiva únicamente las exclusiones por defecto.

Los patrones definidos por el perfil seleccionado y las exclusiones personalizadas permanecen activos, incluso cuando coinciden con algún patrón de las exclusiones por defecto.

#### Ayuda CLI

```bash
archivo-zip --help
```

---

### Testing

Instala las dependencias de desarrollo y testing:

```bash
pip install -e ".[test]"
```

Ejecuta los tests:

```bash
pytest
```

Para obtener información detallada:

```bash
pytest -v
```

La versión `v1.9.0` cuenta con **68 tests automatizados** entre pruebas unitarias y de integración.

Las pruebas cubren:

- Compresión de archivos individuales y múltiples.
- Compresión recursiva de directorios.
- Preservación de la estructura de carpetas.
- Exclusiones por defecto y personalizadas.
- Exclusión de archivos contenidos en directorios excluidos.
- Validación y aplicación de perfiles de compresión.
- Combinación de perfiles y exclusiones.
- Argumentos CLI.
- Menús y selección interactiva.
- Confirmación de operaciones.
- Estadísticas de compresión.
- Prevención de creación de archivos ZIP vacíos.
- Protección de archivos ZIP existentes cuando no hay archivos válidos.
- Compresión de archivos de cero bytes.

Los perfiles Python y Node.js también han sido verificados mediante pruebas manuales de compresión e inspección del contenido de los archivos ZIP generados.

---

> [!NOTE]
> Para desarrollo local también puedes ejecutar:
>
> ```bash
> python -m archivo_zip
> ```

---

### Stack Tecnológico

- Python 3.10+
- `zipfile`
- `pathlib`
- `argparse`
- `dataclasses`
- `fnmatch`
- `time.perf_counter`
- `tqdm`
- `pytest`

---

### Roadmap

- [x] Modular project structure
- [x] Automated testing
- [x] Package execution support
- [x] CLI arguments mode
- [x] Installable command
- [x] Recursive directory compression
- [x] File exclusion system
- [x] Compression progress feedback
- [x] Friendly interactive mode
- [x] Automatic output ZIP naming
- [x] Compression confirmation
- [x] Compression statistics
- [x] Compression profiles
- [ ] Logging support
- [ ] Persistent configuration
- [ ] Improved terminal UI and final summaries

---

### Licencia

Este proyecto es de **código fuente visible**, pero no es software de código abierto.

El código puede consultarse con fines educativos y de evaluación, pero su copia, modificación, redistribución o reutilización está sujeta a los términos establecidos en la licencia.

Consulta [`LICENSE.md`](LICENSE.md) para más información.

---

> [!TIP]
> Si consideras útil el repositorio, puedes apoyarlo dejando una ⭐
