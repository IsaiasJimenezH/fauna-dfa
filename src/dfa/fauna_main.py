"""
Módulo principal de FAuna.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""
import argparse
import json
import sys



try:
    from src.dfa.analysis import missing_transitions, unreachable_states, useless_states
    from src.dfa.model import DFA
    from src.dfa.runner import run_dfa
except ModuleNotFoundError:
    from analysis import missing_transitions, unreachable_states, useless_states
    from model import DFA
    from runner import run_dfa


def visualizar_automata(json_path, output_format="png"):
    """
    Lee un DFA desde JSON usando el modelo propio y genera una imagen.
    :param json_path: Ruta del archivo JSON del DFA.
    :param output_format: Formato de salida de la imagen.
    :return: Ruta del archivo generado.
    """
    import pygraphviz as pgv
    dfa = DFA.from_json(json_path)
    graph = pgv.AGraph(directed=True)

    start_node = "__start__"
    graph.add_node(start_node, label="", shape="none", width="0", height="0")
    graph.add_edge(start_node, dfa.initial_state)

    for state in dfa.states:
        if state in dfa.final_states:
            graph.add_node(state, shape="doublecircle")
        else:
            graph.add_node(state, shape="circle")

    for state, transitions in dfa.transitions.items():
        for symbol, next_state in transitions.items():
            graph.add_edge(state, next_state, label=symbol)

    output_path = json_path.replace(".json", f".{output_format}")
    graph.draw(output_path, prog="dot", format=output_format)
    print(f"Imagen guardada en: {output_path}")
    return output_path

def run_command(args):
    """
    Ejecuta el comando run sobre un DFA estándar.

    :param args: Argumentos recibidos desde consola.
    :return: None.
    """
    try:
        from src.dfa.runner import run_dfa, run_range
    except ModuleNotFoundError:
        from runner import run_dfa, run_range

    dfa = DFA.from_json(args.json_path)

    if args.range:
        try:
            run_range(dfa, args.range[0], args.range[1])
        except ValueError as e:
            print(f"Error: {e}")
    else:
        try:
            accepted = run_dfa(dfa, args.input, args.trace)
            if accepted:
                print("Accepted")
            else:
                print("Rejected")
        except SyntaxError as e:
            print(f"Error de sintaxis: {e}")


        
def analize_command(args):
    """
    Ejecuta el comando analize sobre un DFA estándar.

    :param args: Argumentos recibidos desde consola.
    :return: None.
    """
    dfa = DFA.from_json(args.json_path)

    if args.complete:
        missing = missing_transitions(dfa)
        if missing:
            print("Transiciones faltantes:")
            for state, symbol in missing:
                print(f"{state} con {symbol}")
        else:
            print("El DFA es completo.")

    if args.unreachable:
        states = unreachable_states(dfa)
        if states:
            print("Estados inalcanzables:")
            for state in states:
                print(state)
        else:
            print("No hay estados inalcanzables.")

    if args.useless:
        states = useless_states(dfa)
        if states:
            print("Estados inútiles:")
            for state in states:
                print(state)
        else:
            print("No hay estados inútiles.")

    if not args.complete and not args.unreachable and not args.useless:
        print("Debe indicar una opción de análisis: --complete, --unreachable o --useless.")


def compile_command(args):
    """
    Ejecuta el comando compile: convierte un DFA extendido a uno estándar.

    :param args: Argumentos recibidos desde consola.
    :return: None.
    """
    try:
        from src.dfa.compiler import compile_dfa
    except ModuleNotFoundError:
        from compiler import compile_dfa

    dfa = DFA.from_json(args.input_json)
    compiled = compile_dfa(dfa)
    compiled.to_json(args.o)
    print(f"DFA compilado guardado en: {args.o}")


def build_parser():
    """
    Construye el parser de comandos de FAUna.

    :return: Parser configurado con los comandos del proyecto.
    """
    parser = argparse.ArgumentParser(
        description="FAUna: aplicación de consola para trabajar con DFA."
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Ejecuta un DFA con una cadena de entrada.")
    run_parser.add_argument("--range", nargs=2, metavar=("START", "END"), help="Rango lexicográfico de cadenas a probar.")
    run_parser.add_argument("--input", help="Cadena de entrada que se desea evaluar.")  
    run_parser.add_argument("--trace", action="store_true", help="Muestra el recorrido paso a paso.")
    run_parser.add_argument("json_path", help="Ruta del archivo JSON del DFA.")

    view_parser = subparsers.add_parser("view", help="Genera una imagen del DFA.")
    view_parser.add_argument("--format", default="png", help="Formato de salida. Por defecto: png.")
    view_parser.add_argument("json_path", help="Ruta del archivo JSON del DFA.")

    analize_parser = subparsers.add_parser("analize", help="Analiza propiedades de un DFA.")
    analize_parser.add_argument("--complete", action="store_true", help="Revisa transiciones faltantes.")
    analize_parser.add_argument("--unreachable", action="store_true", help="Muestra estados inalcanzables.")
    analize_parser.add_argument("--useless", action="store_true", help="Muestra estados inútiles.")
    analize_parser.add_argument("json_path", help="Ruta del archivo JSON del DFA.")

    compile_parser = subparsers.add_parser("compile", help="Compila un DFA extendido a DFA estándar.")
    compile_parser.add_argument("input_json", help="Ruta del DFA extendido.")
    compile_parser.add_argument("--o", required=True, help="Ruta del DFA estándar generado.")

    return parser


def main():
    """
    Punto de entrada principal de FAUna.

    :return: None.
    """
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "run":
            run_command(args)
        elif args.command == "view":
            visualizar_automata(args.json_path, args.format)
        elif args.command == "analize":
            analize_command(args)
        elif args.command == "compile":
            compile_command(args)
    except FileNotFoundError:
        print("Error: no se encontró el archivo JSON indicado.")
        sys.exit(1)

    except json.JSONDecodeError:
        print("Error: el archivo no contiene un JSON válido.")
        sys.exit(1)
    except KeyError as error:
        print(f"Error: falta una llave requerida en el JSON: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
