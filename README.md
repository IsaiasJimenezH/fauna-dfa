# FAuna - Experimentos con Autómatas Finitos

Versión de portafolio de un proyecto académico en equipo.

Aplicación académica de consola para compilar, ejecutar, analizar y visualizar autómatas finitos deterministas (DFA), con un modelo propio en Python, pruebas automatizadas y ejemplos JSON.

**Tecnologías:** Python, Graphviz, PyGraphviz, pytest y Sphinx.

## Descripción

FAuna es una aplicación de consola desarrollada en Python para trabajar con autómatas finitos deterministas, conocidos como DFA.

En el Sprint 1, el proyecto permitió leer autómatas definidos en formato JSON y generar una visualización PNG.

En el Sprint 2, el proyecto evoluciona para usar un modelo propio de DFA. Este modelo permite representar autómatas sin depender de `automata-lib` para crearlos, ejecutarlos o analizarlos. La aplicación permite ejecutar autómatas con cadenas de entrada, mostrar tracing, analizar propiedades del DFA, visualizar autómatas y compilar autómatas extendidos a DFA estándar.

## Contexto

Proyecto grupal del curso EIF203 Estructuras Discretas, Escuela de Informática, Universidad Nacional (UNA).  
Semestre I-2026.

## Autores

- Isabel Salazar Castillo
- Isaias Jiménez Herrera
- José Daniel Morales Moreno
- José Gabriel Ismaiel Salas

## Estado actual

### Sprint 1 completado

- Estructura del proyecto configurada en Git/GitHub.
- Módulo `fauna_main.py` funcional para leer autómatas en JSON y generar PNG.
- Tres autómatas de ejemplo incluidos en `examples/`.
- Fuentes de documentación Sphinx disponibles en la carpeta `html/`.

### Sprint 2

- Modelo propio de DFA implementado en `model.py`.
- Ejecución de DFA estándar implementada en `runner.py`.
- Análisis de completitud, estados inalcanzables y estados inútiles implementado en `analysis.py`.
- Compilación de DFA extendido a DFA estándar implementada en `compiler.py`.
- Comandos `run`, `view`, `analize` y `compile` integrados en `fauna_main.py`.
- Pruebas automatizadas implementadas para `model.py`, `runner.py`, `analysis.py`, `compiler.py` y visualización.
- Documentación automática con Sphinx actualizada para los módulos principales.

## Estructura del proyecto

```text
fauna/
├── docs/
│   ├── sprint_1_spec.md
│   └── sprint_2_spec.md
│
├── examples/
│   ├── automata1.json
│   ├── automata2.json
│   ├── automata3.json
│   └── automata3_compiled.json
│
├── html/
│   ├── analysis.rst
│   ├── compiler.rst
│   ├── fauna_main.rst
│   ├── model.rst
│   ├── runner.rst
│   └── conf.py
│
├── src/
│   └── dfa/
│       ├── analysis.py
│       ├── compiler.py
│       ├── fauna_main.py
│       ├── model.py
│       └── runner.py
│
├── tests/
│   ├── test_analyser.py
│   ├── test_compiler.py
│   ├── test_model.py
│   ├── test_runner.py
│   └── test_visualization.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Requisitos del sistema

El proyecto se puede ejecutar desde la consola. Los comandos detallados utilizan CMD o PowerShell en Windows; en macOS/Linux utiliza rutas con / y activa el entorno virtual con `source .venv/bin/activate`.

Requisitos:

- Windows 10 o superior.
- Python 3.13.x.
- Git, si se va a clonar el repositorio.
- Graphviz, requerido para generar imágenes PNG.
- Dependencias de Python indicadas en `requirements.txt`.

Python puede descargarse desde:

```text
https://www.python.org/downloads/
```

Durante la instalación de Python en Windows se recomienda marcar la opción:

```text
Add Python to PATH
```

Graphviz puede descargarse desde:

```text
https://graphviz.org/download/
```

Durante la instalación de Graphviz también se recomienda marcar o configurar la opción para agregar Graphviz al `PATH`.

Como alternativa, se puede utilizar Anaconda si se desea trabajar con entornos aislados.

## Instalación desde cero en Windows

### Inicio rápido en macOS o Linux

Instala Graphviz mediante el gestor de paquetes del sistema y ejecuta desde la carpeta del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/dfa/fauna_main.py compile examples/automata3.json --o examples/automata3_compiled.json
python src/dfa/fauna_main.py run --input usuario@example.com examples/automata3_compiled.json
python -m pytest tests
```

La documentación HTML se puede generar localmente con:

```bash
python -m sphinx -b html html html/_build/html
```

### 1. Obtener el proyecto

Opción A: clonar el repositorio con Git:

```bash
git clone https://github.com/IsaiasJimenezH/fauna-dfa.git
```

Luego ingresar a la carpeta del proyecto:

```bash
cd fauna-dfa
```

Opción B: descargar el ZIP del proyecto, descomprimirlo e ingresar a la carpeta raíz del proyecto.

La carpeta raíz es donde se encuentran archivos como:

```text
README.md
requirements.txt
src/
tests/
examples/
```

### 2. Crear un entorno virtual

Desde CMD o PowerShell, estando en la raíz del proyecto, ejecutar:

```bash
python -m venv venv
```

Esto crea una carpeta llamada `venv/` con un entorno aislado de Python.

### 3. Activar el entorno virtual

En Windows con CMD:

```bash
venv\Scripts\activate
```

En Windows con PowerShell:

```bash
venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la activación por política de ejecución, se puede ejecutar temporalmente:

```bash
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
```

Luego activar nuevamente:

```bash
venv\Scripts\Activate.ps1
```

Cuando el entorno esté activo, la consola debería mostrar algo parecido a:

```text
(venv)
```

al inicio de la línea.

### 4. Instalar dependencias

Con el entorno virtual activo, instalar las dependencias:

```bash
pip install -r requirements.txt
```

Si se desea verificar que `pytest` quedó instalado:

```bash
python -m pytest --version
```

### 5. Verificar Graphviz y pygraphviz

Para que el comando `view` genere imágenes PNG, Graphviz y `pygraphviz` deben estar funcionando.

Se puede verificar `pygraphviz` con:

```bash
python -c "import pygraphviz; print('pygraphviz instalado correctamente')"
```

Si este comando falla, revisar que Graphviz esté instalado y agregado al `PATH`, y luego volver a instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Forma de uso

Todos los comandos deben ejecutarse desde la raíz del proyecto.

El archivo principal es:

```text
src/dfa/fauna_main.py
```

Los comandos principales son:

- `run`
- `view`
- `analize`
- `compile`

## Autómatas de ejemplo incluidos

Los archivos de ejemplo se encuentran en la carpeta `examples/`.

### `automata1.json` - Código de color hexadecimal

Valida un código de color hexadecimal en formato:

```text
#RRGGBB
```

Ejemplos aceptados:

```text
#FFFFFF
#000000
#1a2B3c
#A0F9C1
```

Ejemplos rechazados:

```text
FFFFFF
#FFF
#GGGGGG
#12345
#1234567
```

Este autómata es extendido porque usa expresiones como:

```text
[0-9]|[a-f]|[A-F]
```

Por eso, antes de ejecutarlo con `run`, se recomienda compilarlo.

### `automata2.json` - Placa vehicular costarricense

Valida dos formatos de placa vehicular costarricense:

```text
ABC123
123456
```

El primer formato contiene 3 letras mayúsculas seguidas de 3 dígitos.  
El segundo formato contiene 6 dígitos.

Ejemplos aceptados:

```text
ABC123
BCR456
999999
123456
```

Ejemplos rechazados:

```text
abc123
AB1234
ABC12
A1B2C3
12345
```

Este autómata es extendido porque usa expresiones como:

```text
[A-Z]
\d
```

Por eso, antes de ejecutarlo con `run`, se recomienda compilarlo.

### `automata3.json` - Correo electrónico básico

Valida un formato básico de correo electrónico.

Ejemplos aceptados:

```text
usuario@example.com
usuario@example.com
usuario@example.com
```

Ejemplos rechazados:

```text
@correo.com
usuario@
usuario@example.com
usuario@.
```

Este autómata es extendido porque usa expresiones como:

```text
[a-z]|[A-Z]|[0-9]|$|_
\.
@
```

Por eso, antes de ejecutarlo con `run`, se recomienda compilarlo.

## Comando `compile`

El comando `compile` convierte un DFA extendido en un DFA estándar.

Un DFA extendido puede tener transiciones con expresiones SRE como:

- `[a-z]`
- `[A-Z]`
- `[0-9]`
- `\d`
- `\w`
- `\s`
- `.`
- `|`
- `[^a-z]`

### Compilar el autómata hexadecimal

```bash
python src\dfa\fauna_main.py compile examples\automata1.json --o examples\automata1_compiled.json
```

Salida esperada:

```text
DFA compilado guardado en: examples\automata1_compiled.json
```

### Compilar el autómata de placas

```bash
python src\dfa\fauna_main.py compile examples\automata2.json --o examples\automata2_compiled.json
```

Salida esperada:

```text
DFA compilado guardado en: examples\automata2_compiled.json
```

### Compilar el autómata de correo

```bash
python src\dfa\fauna_main.py compile examples\automata3.json --o examples\automata3_compiled.json
```

Salida esperada:

```text
DFA compilado guardado en: examples\automata3_compiled.json
```

Los archivos generados pueden usarse con `run`, `analize` o `view`.

## Comando `run`

El comando `run` ejecuta un DFA estándar con una cadena de entrada.

Como los autómatas de ejemplo son extendidos, primero deben compilarse y luego ejecutarse sobre el archivo compilado.

### Ejecutar el autómata hexadecimal

Primero compilar:

```bash
python src\dfa\fauna_main.py compile examples\automata1.json --o examples\automata1_compiled.json
```

Luego ejecutar una cadena aceptada (se deberá agregar entre "" para no interpretar a "#" como un comentario)

```bash
python src\dfa\fauna_main.py run --input "#1a2B3c" examples\automata1_compiled.json
```

Salida esperada:

```text
Accepted
```

Ejemplo de cadena con símbolo no definido en el alfabeto:

```bash
python src\dfa\fauna_main.py run --input "#GGGGGG" examples\automata1_compiled.json
```

Salida esperada:

```text
Error de sintaxis: Símbolo 'G' no definido en el alfabeto del DFA.
```

### Ejecutar el autómata de placas

Primero compilar:

```bash
python src\dfa\fauna_main.py compile examples\automata2.json --o examples\automata2_compiled.json
```

Luego ejecutar una placa aceptada:

```bash
python src\dfa\fauna_main.py run --input ABC123 examples\automata2_compiled.json
```

Salida esperada:

```text
Accepted
```

Ejemplo de placa numérica aceptada:

```bash
python src\dfa\fauna_main.py run --input 123456 examples\automata2_compiled.json
```

Salida esperada:

```text
Accepted
```

Ejemplo de placa con símbolo no definido en el alfabeto:

```bash
python src\dfa\fauna_main.py run --input abc123 examples\automata2_compiled.json
```

Salida esperada:

```text
Error de sintaxis: Símbolo 'a' no definido en el alfabeto del DFA.
```

Ejemplo de placa incompleta:

```bash
python src\dfa\fauna_main.py run --input ABC1 examples\automata2_compiled.json
```

Salida esperada
Salida esperada

```text
Error de sintaxis: Cadena incompleta o no aceptada. Terminó en el estado qLD1.
```

### Ejecutar el autómata de correo

Primero compilar:

```bash
python src\dfa\fauna_main.py compile examples\automata3.json --o examples\automata3_compiled.json
```

Luego ejecutar un correo aceptado:

```bash
python src\dfa\fauna_main.py run --input usuario@example.com examples\automata3_compiled.json
```

Salida esperada:

```text
Accepted
```

Ejemplo de correo incompleto o no aceptado:

```bash
python src\dfa\fauna_main.py run --input usuario@ examples\automata3_compiled.json
```

Salida esperada:

```text
Error de sintaxis: Cadena incompleta o no aceptada. Terminó en el estado q3.
```

## Comando `run` con tracing

El tracing muestra el recorrido paso a paso del DFA.

Ejemplo con el autómata de correo:

```bash
python src\dfa\fauna_main.py run --input usuario@example.com --trace examples\automata3_compiled.json
```

Salida esperada aproximada:

```text
Estado inicial: q0
... (recorrido de cada símbolo)
Estado final: q4
Resultado: Accepted
Accepted
```

## Comando `analize`

El comando `analize` permite revisar propiedades de un DFA estándar.

Se recomienda usarlo sobre archivos ya compilados.

### Revisar completitud

```bash
python src\dfa\fauna_main.py analize --complete examples\automata3_compiled.json
```

Si el DFA es completo, se muestra:

```text
El DFA es completo.
```

Si el DFA no es completo, se imprimen las transiciones faltantes.

### Revisar estados inalcanzables

```bash
python src\dfa\fauna_main.py analize --unreachable examples\automata3_compiled.json
```

Si no existen estados inalcanzables, se muestra:

```text
No hay estados inalcanzables.
```

Si existen, se imprime la lista de estados.

### Revisar estados inútiles

```bash
python src\dfa\fauna_main.py analize --useless examples\automata3_compiled.json
```

Si no existen estados inútiles, se muestra:

```text
No hay estados inútiles.
```

Si existen, se imprime la lista de estados.

## Comando `view`

El comando `view` genera una imagen PNG del DFA.

Se recomienda visualizar un DFA estándar, es decir, un autómata ya compilado.

### Visualizar el autómata hexadecimal

```bash
python src\dfa\fauna_main.py view --format png examples\automata1_compiled.json
```

Salida esperada:

```text
Imagen guardada en: examples\automata1_compiled.png
```

### Visualizar el autómata de placas

```bash
python src\dfa\fauna_main.py view --format png examples\automata2_compiled.json
```

Salida esperada:

```text
Imagen guardada en: examples\automata2_compiled.png
```

### Visualizar el autómata de correo

```bash
python src\dfa\fauna_main.py view --format png examples\automata3_compiled.json
```

Salida esperada:

```text
Imagen guardada en: examples\automata3_compiled.png
```

Nota: este comando requiere que Graphviz y `pygraphviz` estén instalados correctamente.

## Pruebas automatizadas

Las pruebas son opcionales para ejecutar el programa, pero permiten verificar que los módulos funcionan correctamente.

Las pruebas se encuentran en la carpeta `tests/`.

Para ejecutar las pruebas principales:

```bash
python -m pytest tests/test_model.py tests/test_runner.py tests/test_analyser.py tests/test_compiler.py
```

Para ejecutar todas las pruebas:

```bash
python -m pytest tests
```

Nota: las pruebas de visualización pueden requerir que Graphviz y `pygraphviz` estén correctamente instalados.

## Pruebas por módulo

### Probar el modelo propio

```bash
python -m pytest tests/test_model.py
```

### Probar el runner

```bash
python -m pytest tests/test_runner.py
```

### Probar el análisis

```bash
python -m pytest tests/test_analyser.py
```

### Probar el compilador

```bash
python -m pytest tests/test_compiler.py
```

### Probar visualización

```bash
python -m pytest tests/test_visualization.py
```

## Documentación automática

La documentación automática fue generada con Sphinx y se encuentra en la carpeta `html/`.

Los módulos principales documentados son:

- `model.py`
- `runner.py`
- `analysis.py`
- `compiler.py`
- `fauna_main.py`

Para abrir la documentación generada, ingresar a la carpeta:

```text
html/_build/html/
```

y abrir `index.html` en un navegador.

En Windows, se puede regenerar la documentación desde la carpeta `html/` con:

```bash
make.bat html
```

## Notas sobre el modelo propio

El modelo propio de DFA se encuentra en:

```text
src/dfa/model.py
```

Este modelo contiene:

- Estados.
- Alfabeto.
- Transiciones.
- Estado inicial.
- Estados finales.
- Descripción del autómata.
- Carga desde JSON.
- Guardado a JSON.

La ejecución de cadenas no está en `model.py`, sino en `runner.py`, para separar responsabilidades.

## Notas sobre el compilador

El compilador se encuentra en:

```text
src/dfa/compiler.py
```

Su función principal es convertir transiciones extendidas en transiciones estándar.

Por ejemplo, una transición con:

```text
[a-z]
```

se expande a símbolos individuales:

```text
a, b, c, ..., z
```

Una transición con:

```text
\d
```

se expande a:

```text
0, 1, 2, ..., 9
```

## Solución de problemas comunes

### Error: no se encontró el archivo JSON indicado

Revisar que la ruta del archivo exista.

Ejemplo correcto:

```bash
python src\dfa\fauna_main.py run --input ABC123 examples\automata2_compiled.json
```

### Error: el archivo no contiene un JSON válido

Revisar que el archivo tenga formato JSON correcto.

### Error con `pygraphviz`

Si aparece un error relacionado con `pygraphviz`, revisar que Graphviz esté instalado y agregado al `PATH`.

Luego instalar dependencias nuevamente:

```bash
pip install -r requirements.txt
```

### El comando `view` no genera PNG

Verificar que:

- Graphviz esté instalado.
- `pygraphviz` esté instalado.
- El archivo JSON exista.
- El DFA usado con `view` sea un DFA estándar o previamente compilado.

### El comando `run` rechaza una cadena que debería aceptar

Verificar que se esté ejecutando el archivo compilado.

Por ejemplo, para el autómata de placas, usar:

```bash
python src\dfa\fauna_main.py run --input ABC123 examples\automata2_compiled.json
```

y no directamente:

```bash
python src\dfa\fauna_main.py run --input ABC123 examples\automata2.json
```

porque `automata2.json` contiene transiciones extendidas.

## Declaración Jurada de uso de IA

Se utilizó inteligencia artificial como herramienta de apoyo durante el desarrollo del proyecto. Su uso fue autorizado por el docente.

En el Sprint 1 se utilizó Claude de Anthropic como apoyo para:

- Orientación sobre la configuración de Sphinx.
- Revisión y corrección de código en `fauna_main.py`, `modules.rst` y `test_visualization.rst`.

En el Sprint 2 se utilizó ChatGPT como apoyo para:

- Comprender los requerimientos del Sprint 2.
- Revisar la estructura esperada del proyecto.
- Apoyar en la organización de `model.py`, `runner.py`, `analysis.py`, `compiler.py` y `fauna_main.py`.
- Revisar conceptos relacionados con DFA, ejecución, tracing, análisis, compilación, pruebas y documentación.
- Apoyar en la generación y revisión de pruebas para los módulos principales.
- Apoyar en la redacción y actualización del README.

Todo el código fue revisado, comprendido y validado por los miembros del grupo. Los autores declaran conocer y poder defender individualmente el contenido entregado.

## Curso

EIF203 Estructuras Discretas  
Escuela de Informática  
Universidad Nacional (UNA)  
Semestre I-2026