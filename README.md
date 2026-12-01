*This project has been created as part of the 42 curriculum by patperez, francysa.*

<h1 align="center"> ✨  A-MAZE-ING ✨  </h1>

## **Descripcion**

**A-Maze-ing** es un generador y solucionador de laberintos desarrollado en Python. El proyecto nace con el objetivo de combinar la algoritmia clásica de grafos y generación procedural con una experiencia visual fluida directamente en la terminal, sin depender de librerías gráficas externas.

A partir de un archivo de configuración personalizable y validado, el sistema es capaz de construir laberintos únicos o reproducibles mediante semillas (SEED), adaptándose tanto a estructuras perfectas (donde existe un único camino posible entre dos puntos) como imperfectas (con múltiples rutas y bucles). Además, integra de forma nativa el emblema visual **"42"** esculpido en el interior del tablero como bloque infranqueable.

Para garantizar la eficiencia y exactitud en la resolución, A-Maze-ing implementa el algoritmo de Búsqueda en Anchura (**BFS**), encontrando siempre la ruta más corta desde la entrada (**ENTRY**) hasta la salida (**EXIT**). Todo el ecosistema se completa con una interfaz de terminal dinámica basada en secuencias de escape ANSI — que permite alternar paletas de colores, personalizar el emblema "**42**" y animar el recorrido paso a paso en tiempo real — junto con un módulo reutilizable empaquetado (mazegen) y exportación estándar en formato hexadecimal.

---

## **Instrucciones**

### Requisitos previos:
* Phyton 3.10 o superior.
* Herramientas de verificación de calidad (incluidas en las reglas del `Makefile`): `flake8` y `mypy`.

### Instalación y ejecución
1. Clonar el repositorio y acceder al directorio del proyecto:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd name_clone
   ```
2. Instalar dependencias (si procede) y ejecutar el programa pasando el archivo de configuración:
   ```bash
   # directamente desde Python:
   python3 a_maze_ing.py config.txt
   ```
#### Comandos Útiles:

El proyecto incluye un `Makefile` que compila y ejecuta el proyecto:

- Ejecucion del programa:
    ```bash
    make run
    ```

- Ejecuta el programa principal (a_maze_ing.py) paso a paso utilizando el depurador interactivo integrado de Python (pdb).
   ```bash
   make debug
   ```

- Elimina los archivos y carpetas temporales:
   ```bash
   make clean
   ```

- Comprobar estilo PEP 8 y tipado estático:
   ```bash
   make lint
   # Para mas estricto
   make lint-strict
   ```
- Crea el entorno virtual (venv), instala las dependencias de desarrollo (build, flake8, mypy) y compila el paquete mazegen-*.whl en la raíz del proyecto.
   ```bash
   make install
   ```

### Controles del menú interactivo
Una vez renderizado el laberinto en la terminal, el usuario puede interactuar mediante las siguientes opciones:
* **`1`**: Regenerar un nuevo laberinto aleatorio y actualizar el archivo de salida.
* **`2`**: Mostrar u ocultar el camino más corto en pantalla.
* **`3`**: Animar paso a paso el recorrido de la solución.
* **`4`**: Rotar la paleta de colores general del laberinto.
* **`5`**: Cambiar de forma independiente el color del patrón `"42"`.
* **`6`**: Salir del programa.

![imagen del Laberinto](resources/image.png)

---

## **Estructura y formato del archivo de configuración**

El archivo de configuración utiliza el formato `CLAVE=VALOR` (una pareja por línea).  
> Las líneas en blanco y las líneas que comienzan con `#` se consideran comentarios y son ignoradas.

| Key | Mandatory | Type | Description and validation rules |
| :--- | :---: | :--- | :--- |
| **`WIDTH`** | Yes | `int` | Total width of the maze in cells. Must be `>= 2` or `<= 50`. |
| **`HEIGHT`** | Yes | `int` | Total height of the maze in cells. Must be `>= 1` or `<= 20`. |
| **`ENTRY`** | Yes | `x,y` | Entry coordinates within the maze limits. Can't coincide with `EXIT`. |
| **`EXIT`** | Yes | `x,y` | Exit coordinates within maze limits. Can't coincide with `ENTRY`. |
| **`OUTPUT_FILE`** | Yes | `str` | Path or file name where the maze will be saved in hexadecimal notation. Cannot be empty. |
| **`PERFECT`** | Yes | `bool` | Generation mode (`True`: single path without loops; `False`: playable Pac-man style board with multiple routes). Only admits `True` or `False`. |
| **`SEED`** | No | `int` | Seed to reproduce the same patterns within random generations. Optional. If ommitted, it generates randomly. |

El programa verifica que estén todas las claves obligatorias, rechaza claves duplicadas o desconocidas y valida que todos los valores estén dentro de los rangos permitidos.

### Ejemplo de configuración (`config.txt`)
```ini
# Configuración por defecto para A-Maze-ing
WIDTH=20
HEIGHT=15
ENTRY=0,0
EXIT=19,14
OUTPUT_FILE=maze.txt
PERFECT=True
# SEED=42
```

## **Formato del archivo de salida** (`OUTPUT_FILE`)

El archivo exportado contiene:
1. **`HEIGHT` filas de `WIDTH` dígitos hexadecimales (`0`-`F`)**, donde cada celda codifica sus paredes cerradas mediante una máscara de 4 bits:
   * `1` (`0x1`): Norte cerrado.
   * `2` (`0x2`): Este cerrado.
   * `4` (`0x4`): Sur cerrado.
   * `8` (`0x8`): Oeste cerrado.
2. **Una línea en blanco** como separador.
3. **Coordenadas de `ENTRY`** en formato `x,y`.
4. **Coordenadas de `EXIT`** en formato `x,y`.
5. **Ruta más corta** codificada como secuencia de pasos cardinales (`N`, `E`, `S`, `W`).

---

## **Algoritmos elegidos y justificación**

### 1. Algoritmo de generación de laberintos
* **Algoritmo utilizado:** Busqueda en Profundidad (**DFS** - *Depth-First Search*).
* **Justificación:** Al buscar por profundidad, este algoritmo asegura que todas las posibilidades para la creacion de caminos por el laberinto son exploradas. El retrocceso sobre un stack que almacena el camino visitado permite abrir todos los pasos necesarios incluso aunque encuentre un callejon sin salida, ya que el algoritmo vuelve sobre sus pasos para encontrar nuevos caminos a abrir.

### 2. Algoritmo de resolución (Pathfinding)
* **Algoritmo utilizado:** Búsqueda en Anchura (**BFS** - *Breadth-First Search*).
* **Justificación:** Explorar el laberinto por niveles de distancia desde `ENTRY` garantiza encontrar siempre el **camino más corto** hacia `EXIT` (tanto en laberintos perfectos como en laberintos con ciclos), reconstruyendo de forma exacta la secuencia mínima de direcciones (`N`, `E`, `S`, `W`).

---

## **Módulo reutilizable (`mazegen`)** 

### Description

The **Maze Generator** module contains the necessary tools to instantiate a maze object and solve it. It builds the grid and constructs the maze in it, so that the object is ready for rendering at a later point.

## **Instructions**

The `MazeGenerator()` Class constructor takes a dictionary of key-value pairs, in which keys are `str` and values are `Any`. This dictionary contains the details of the maze to be built (such as height, width, entry point, etc). The formatting of this configuration must be previously parsed for correct construction of the object (See example of configuration file above).

### Class methods:
The methods contained within the `MazeGenerator()` class can be called separately, but they must be in order for the correct construction of the maze. For this purpose, one of the class methods (`maze_maker()`) calls all others in the order required:
```
generator.maze_maker()
```
`maze_maker()` takes into account whether the PERFECT flag exists or not.

The MazeGenerator() class methods are as follows:

* `create_grid()`: creates the initial grid.
* `forty_two()`: blocks the '42' pattern inside the grid.
* `carve_maze()`: throws grid walls to create the maze corridors by using DFS.
* `carve_pacman()`: opens walls to create the Pac-man board by using auxiliary methods (following) to verify available walls.
* `preserve_corners()`: ensures open corners for the Pac-man board.
* `throw_walls()`: eliminates verified and accepted walls.
* `fortytwo_deadend()`: prevents walls belonging to the '42' pattern from being thrown down.
* `three_by_three()`: checks for potential forbidden 3x3 corridors.
* `verify_boundaries()`: ensures walls examined are within boundaries and are not part of the external boundaries.

### Maze solution:
The file `solve_maze.py`contains the function `solve_maze()`, which takes as arguments the grid and the entry and exit points. This function finds and saves the solution to the maze.

La lógica de generación y resolución está encapsulada en un paquete reutilizable e instalable (`mazegen-*.whl` en la raíz del repositorio).

### Construcción e instalación
```bash
python3 -m build
pip install mazegen-1.0.0-py3-none-any.whl
```

### Ejemplo de uso en Python
```python
from maze_generator.maze_generator import MazeGenerator
from maze_generator.solve_maze import solve_maze

config = {
    "WIDTH": 20,
    "HEIGHT": 15,
    "ENTRY": (0, 0),
    "EXIT": (19, 14),
    "PERFECT": True,
    "SEED": 42,
}

generator = MazeGenerator(config)
generator.maze_maker()
grid = generator.grid  # Matriz list[list[int]] con valores de pared (0-15)
solve_maze(grid, config["ENTRY"], config["EXIT"])  # Cadena 'N', 'E', 'S', 'W'
```

---

## **Gestión del proyecto y trabajo en equipo**

### Reparto de responsabilidades
* **`patperez`:** Diseño e implementación del generador de laberintos (`MazeGenerator`), codificación por máscaras de bits, inserción del patrón `"42"` y modos `PERFECT` e `IMPERFECT`.

* **`francysa`:** Lectura y validación estricta de `config.txt`, resolución del camino más corto por BFS, renderizado ASCII con temas ANSI y animación, exportación hexadecimal y menú interactivo.

* **Trabajo conjunto:** Definición del contrato de datos entre módulos, empaquetado de `mazegen`, pruebas de casos límite, verificación con `flake8` y `mypy`, y redacción de la documentación.

### Planificación y evolución

1. **Fase 1 (Contrato y parsing):** Definición de la representación de celdas (0–15) y coordenadas `(x, y)`, junto con la validación completa de entradas.

2. **Fase 2 (Generación y resolución):** Implementación de `MazeGenerator` y del algoritmo de búsqueda en anchura (`solve_maze`).

3. **Fase 3 (Visualización y exportación):** Renderizado en terminal con secuencias de escape ANSI, paletas de color y generación del archivo de salida.

4. **Fase 4 (Calidad y empaquetado):** Pruebas de casos borde, cumplimiento de PEP 8 (`flake8`) y tipado estático (`mypy`), y creación del paquete `.whl`.


### Qué funcionó bien y qué se puede mejorar

- **Funcionó bien:** Definir desde el principio el formato exacto de la matriz `grid` y las coordenadas `(x, y)` permitió desarrollar y probar la generación, el solver y el renderizado en paralelo sin conflictos.

- **A mejorar:** 

    - Se podia haber diseñado desde el principio un Módulo de paletas y temass de color, habría evitado trabajo extra posteriormente. 
    - En lugar de desarrollar por separado en repositorios individuales e integrar los avances manualmente, Tabajar sobre un repositorio compartido utilizando ramas por funcionalidad habria agilizado la integración.
    - Habría sido útil implementar un conjunto de test automatizados (por ejemplo, para validar múltiples archivos `config.txt` erroneos, verificar la conectividad de los laverintos generados y comprobar el archivo de salida) habría facilitado detectar regresiones rapidamente.

---

## **Recursos**

* Documentación oficial de Python 3 (`typing`, `random`, `sys`, `time`).

* [Manual Oficial de GNU Make](https://www.gnu.org/software/make/manual/make.html)

* Renderizado:
    - [Estilo de Terminal](https://xterm.codes/?utm_source=chatgpt.com&syntax=octal&lang=python&target=bg)
    - [Para la Animacion](https://hostman.com/es/tutorials/como-usar-time-sleep-en-python/)

* Guía de estilo PEP 8 y documentación oficial de `flake8` y `mypy`.

* Referencias sobre algoritmos de generación de laberintos (*Think Labyrinth: Maze Algorithms*) y búsqueda en anchura (BFS).

* Maze generation
   - [Graph theory based methods](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
   - [Recursive Backtracking](https://weblog.jamisbuck.org/2010/12/27/maze-generation-recursive-backtracking)
   - [Kruskal's Algorithm](https://weblog.jamisbuck.org/2011/1/3/maze-generation-kruskal-s-algorithm)
   - [Prim's Algorithm](https://weblog.jamisbuck.org/2011/1/10/maze-generation-prim-s-algorithm.html)

* Depth-First Search algorithms
   - [DFC](https://www.geeksforgeeks.org/python/python-program-for-depth-first-search-or-dfs-for-a-graph/)
   - [Traversing Graphs and Trees](https://www.datacamp.com/tutorial/depth-first-search-in-python)
   - [DFC](https://realpython.com/ref/computer-science-glossary/depth-first-search/)
* Docstrings
   - [Python Docstrings](https://www.geeksforgeeks.org/python/python-docstrings/)
   - [Introducción al uso de docstrings en Python](https://realpython.com/how-to-write-docstrings-in-python/)
   - [Documentar Código](https://www.luisllamas.es/python-documentar-codigo-docstrings/)
* [Packaging]
    -[Packaging](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
    -[Packaging](https://labex.io/pythoncheatsheet/es/cheatsheet/packaging)
    -[pyproject.toml](https://robot-educatif.info/es/python-packaging-pyproject/)

* **Uso de IA:** Se utilizó asistencia de IA como apoyo conceptual para comprender operaciones bit a bit y estructuracion de la creacion de algoritmos, secuencias de escape ANSI para control de cursor y color en terminal y revisión de *docstrings* y normas de estilo.

## **Licencia**

Este proyecto cuenta con licencia conforme a los terminos de la licencia --MIT--.Consulte el archivo LICENSE para conocer los derechos y limitaciones de la licencia.
