"""
Módulo principal de FAuna.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""
import sys
import json
import pygraphviz as pgv

def visualizar_automata(json_path):
    """Lee un autómata en JSON y genera una imagen PNG."""
    with open(json_path, 'r') as archivo:
        automata = json.load(archivo)

    G = pgv.AGraph(directed=True)

    for state in automata['states']:
        if state in automata['final_states']:
            G.add_node(state, shape='doublecircle')
        else:
            G.add_node(state, shape='circle')