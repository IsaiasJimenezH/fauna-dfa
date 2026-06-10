# SPEC Sprint 02 del Proyecto: FAUna

## Información general

**Curso:** EIF203-I-2026 Estructuras Discretas  
**Profesor:** CLoria  
**Escuela:** Escuela de Informática  
**Universidad:** Universidad Nacional (UNA)  
**Proyecto grupal:** Experimentos con Autómatas Finitos (FA): FAUna  
**Sprint:** Sprint 02  
**Fecha del SPEC:** 8 de abril de 2026  
**Versión:** Preliminar  

---

## 1. Introducción

Este documento define los alcances del segundo sprint del proyecto **FAUna**.

La descripción general inicial del proyecto y los objetivos de aprendizaje fueron publicados al inicio del curso. Además, ya se desarrolló un primer sprint de configuración inicial del proyecto.

Durante el desarrollo del sprint, algunos temas y detalles pueden ser refinados o aclarados en clase como parte de los contenidos regulares del curso.

Este sprint funciona como un **macro sprint**, debido al poco tiempo disponible en el curso. A lo interno de cada grupo, el trabajo puede organizarse en ciclos más pequeños.

El alcance del sprint puede ser recortado por el profesor si el avance del curso así lo requiere. Sin embargo, como mínimo se espera lograr:

- El modelo propio.
- El uso de comandos y opciones mediante un nuevo `main`.
- El comando `run` con tracing y con uso de rangos.
- El comando `view`.
- El comando `analize` con la opción de completitud.

Se recomienda iniciar el desarrollo por esas funcionalidades mínimas.

---

## 2. Objetivo del Sprint 2

El entregable del Sprint 2 debe cumplir con lo pedido en funcionalidad, estructura, forma de entrega y defensa, manteniendo lo solicitado desde el sprint anterior.

El modelo solicitado debe ser original y propio. No debe depender de librerías externas para crear, ejecutar o analizar un DFA, salvo las excepciones autorizadas por el profesor.

El proyecto será defendido en una sesión de clase ante el docente, con todos los miembros presentes y usando la guía de revisión indicada.

Cualquier estudiante coautor del proyecto debe ser capaz de defender el trabajo completa y correctamente de forma individual.

El entregable debe tener casos de prueba distintos para cada funcionalidad solicitada:

### Visualización

- 2 casos de prueba.

### Análisis

Un caso de prueba para cada una de las siguientes funcionalidades:

- Completitud.
- Estados inalcanzables.
- Estados inútiles.

### Compilación

- Un caso para cada tipo de expresión regular soportada.

### Main

- Deben poder probarse todos los comandos desde `fauna_main.py` usando sus opciones.

---

## 3. Definición del sprint

Este entregable evoluciona la versión anterior del proyecto, añadiendo nuevas funcionalidades y manteniendo correctamente la estructura y funcionalidad construidas en el Sprint 1.

El primer cambio importante es que ahora **no se depende de `automata-lib` ni de otra librería externa para crear o usar un DFA**. El proyecto debe tener un modelo orientado a objetos propio.

Las librerías externas solo pueden usarse en los casos autorizados.

---

## 4. Modelo propio extendido

El modelo propio es extendido con respecto a un DFA estándar, porque permite expresiones regulares simples en las transiciones. Estas expresiones se llaman transiciones extendidas.

Como mínimo, se permite usar:

- Caracter universal: `.`
- Operador `or`: `|`
- Rangos: `[]`
- Rangos negados: `[^]`
- Clases: `\d`, `\s`

La sintaxis de estas expresiones se define en el apéndice del SPEC.

Para esta funcionalidad no se pueden usar librerías externas no autorizadas.

---

## 5. Funcionalidades principales

### 5.1 Compiler

El módulo `compiler.py` se encarga de compilar un DFA extendido y convertirlo en un DFA estándar del modelo propio.

Un DFA extendido puede tener transiciones con expresiones SRE. El compilador debe expandir esas expresiones a símbolos simples del vocabulario.

### 5.2 Runner

El módulo `runner.py` se encarga de ejecutar un DFA con una cadena de entrada.

Esta funcionalidad determina si el DFA reconoce o rechaza la cadena de entrada.

También puede incluir tracing, es decir, mostrar paso a paso cómo se procesa cada símbolo y cómo cambia el estado actual.

Para esta funcionalidad no se pueden usar librerías externas no autorizadas.

### 5.3 Analyser

El módulo de análisis se encarga de validar propiedades del DFA estándar del modelo propio.

Debe permitir analizar:

- Si el DFA es completo.
- Si tiene estados inalcanzables.
- Si tiene estados inútiles.

### 5.4 Visualización

La visualización genera un archivo PNG de un DFA no extendido.

Para esta funcionalidad se permite usar una librería externa autorizada para generar la imagen del autómata.

El DFA del modelo propio puede convertirse a una representación visual para generar el PNG.

---

## 6. Módulos obligatorios

El proyecto debe organizarse en módulos que permitan entender y revisar el código.

Los módulos obligatorios son:

- `model.py`
- `runner.py`
- `analysis.py`
- `compiler.py`
- `fauna_main.py`

---

## 7. Nueva forma de uso

El proyecto debe ejecutarse desde `fauna_main.py`, indicando comandos y opciones según la operación deseada.

Los comandos principales son:

- `run`
- `view`
- `analize`
- `compile`

Las opciones se manejan con `--`.

### Ejecutar un DFA

```bash
python src\dfa\fauna_main.py run --input 0111001 some_dfa.json