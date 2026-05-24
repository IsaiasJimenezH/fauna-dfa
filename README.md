# FAuna - Experimentos con Autómatas Finitos

## Descripción
FAuna es una aplicación de consola desarrollada en Python que permite leer autómatas finitos finitos deterministas, conocidos como DFA.

En el Sprint 1, el proyecto permitió leer autómatas definidos en formato JSON y generar una visualización PNG.

En el Sprint 2, el proyecto evoluciona para usar un modelo propio de DFA. Este modelo permite representar autómatas sin depender de `automata-lib` para crearlos, ejecutarlos o analizarlos. La aplicación permite ejecutar autómatas con cadenas de entrada, mostrar tracing, analizar propiedades del DFA, visualizar autómatas y compilar autómatas extendidos a DFA estándar.



## Contexto
Proyecto grupal del curso EIF203 Estructuras Discretas, Escuela de Informática, 
Universidad Nacional (UNA). Semestre I-2026.

## Autores
- Isabel Salazar Castillo
- Isaias Jiménez Herrera
- José Daniel Morales Moreno
- José Gabriel Ismaiel Salas

## Estado Actual
### Sprint 1 completado:
- Estructura del proyecto configurada en Git/GitHub.
- Módulo `fauna_main.py` funcional: lee autómatas en JSON y genera PNG.
- Tres autómatas de ejemplo incluidos en `examples/`.
- Documentación automática generada con Sphinx en carpeta `html/`.

### Sprint 2
- Modelo propio de DFA implementado en `model.py`.
- Ejecución de DFA estándar implementada en `runner.py`.
- Pruebas iniciales para `model.py` y `runner.py`.
- Módulos base creados para `analysis.py` y `compiler.py`.
- Pendiente o en desarrollo: integración completa de comandos `run`, `analize`, `view` y `compile`.

## Requisitos del sistema
- Windows 10 o superior.
- Python 3.13.x - si no se tiene instalado, puede descargarse desde su web oficial:
  https://www.python.org/downloads/, durante su instalación se debe activar la opción:
  "Add Python to PATH".
- Como una alternativa, y si no se desea instalar Python directamente, se puede utilizar anaconda:
  https://www.anaconda.com/download, el cual incluye Python y todo un entorno aíslado que no afecta el sistema.
- Graphviz - requerido por la librería pygraphviz. Se debe descargar desde:
  https://graphviz.org/download/, y durante su instalación también se debe seleccionar la opción:
  "Add Graphviz to system PATH".

## Instalación
1. Clonar el repositorio o descomprimir el ZIP en una carpeta local.
2. Abrir la consola CMD o de Powershell en la raíz del proyecto.
3. Crear un entorno virtual, esto es recomendado para no sobreponer ni comprometer alguna          instalación o configuración de Python ya incluída en el equipo, esto se realiza mediante los siguientes comandos:
    python -m venv venv
    venv\Scripts\activate
4. Instalar las dependencias: pip install -r requirements.txt
5. El siguiente paso es opcional, sólo en caso de que la carpeta principal de fauna no sea el directorio actual, se escribe: cd fauna.

## Forma de uso
1. Desde un CMD o Powershell abierto en la raíz del proyecto, se deberá ejecutar:
python src\dfa\fauna_main.py examples\"nombre-del-archivo-automata.json"
Se debe aclarar que, lo que se encuentra dentro de "" cambia al nombre del archivo del autómata que deseamos ejecutar, por ejemplo: python src\dfa\fauna_main.py examples\automata1.json

## Declaración Jurada de uso de IA
Se utilizó inteligencia artificial (Claude de Anthropic) como herramienta de apoyo durante 
el desarrollo del Sprint 1. Su uso fue autorizado por el docente. 
Las áreas donde se utilizó fueron:
- Orientación sobre la configuración de Sphinx.
- Revisión y corrección de código en `fauna_main.py`, `modules.rst`, `test_visualization.rst`.

Todo el código fue revisado, comprendido y validado por los miembros del grupo.
