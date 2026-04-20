# FAuna - Experimentos con Autómatas Finitos

## Descripción
FAuna es una aplicación de consola desarrollada en Python que permite leer autómatas finitos 
definidos en formato JSON y visualizarlos como imágenes PNG usando pygraphviz.

## Contexto
Proyecto grupal del curso EIF203 Estructuras Discretas, Escuela de Informática, 
Universidad Nacional (UNA). Semestre I-2026.

## Autores
- Isabel Salazar Castillo
- Isaias Jiménez Herrera
- José Daniel Morales Moreno
- José Gabriel Ismaiel Salas

## Estado Actual
Sprint 1:
- Estructura del proyecto configurada en Git/GitHub.
- Módulo `fauna_main.py` funcional: lee autómatas en JSON y genera PNG.
- Tres autómatas de ejemplo incluidos en `examples/`.
- Documentación automática generada con Sphinx en carpeta `html/`.

## Forma de Uso
1. Instalar dependencias: pip install -r requirements.txt
2. Ejecutar desde la raíz del proyecto: python src\dfa\fauna_main.py examples\automata1.json
3. El PNG se genera en la misma carpeta del JSON.

## Declaración Jurada de uso de IA
Se utilizó inteligencia artificial (Claude de Anthropic) como herramienta de apoyo durante 
el desarrollo del Sprint 1. Su uso fue autorizado por el docente. 
Las áreas donde se utilizó fueron:
- Orientación sobre la configuración de Sphinx.
- Revisión y corrección de código en `fauna_main.py`, `modules.rst`, `test_visualization.rst`.

Todo el código fue revisado, comprendido y validado por los miembros del grupo.