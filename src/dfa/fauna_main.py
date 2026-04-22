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
    
    for state, transitions in automata['transitions'].items():
        for symbol, next_state in transitions.items():
            G.add_edge(state, next_state, label=symbol)
    
    output_path = json_path.replace('.json', '.png')
    G.draw(output_path, prog='dot', format='png')
    print(f"Imagen guardada en: {output_path}")

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Uso: python src\\dfa\\fauna_main.py examples\\automata1.json")
        sys.exit(1)
    try:
        visualizar_automata(sys.argv[1])
    except FileNotFoundError:
        print("Error: no se encontró el archivo JSON indicado.")
        sys.exit(1)
    except json.JSONDecodeError:
        print("Error: el archivo no contiene un JSON válido.")
        sys.exit(1)
