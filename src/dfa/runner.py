"""
Módulo para ejecutar un DFA con una cadena de entrada y mostrar tracing
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

def run_dfa(dfa, input_string, trace=False):
    """
    Ejecuta un DFA con una cadena de entrada.

    Procesa cada símbolo de la cadena aplicando la función de transición δ.
    Si ``trace`` es True, imprime el recorrido completo de estados durante
    la ejecución, útil para depuración y visualización del proceso.
    
    :param dfa: Instancia de la clase DFA.
    :param input_string: Cadena que se desea evaluar.
    :param trace: Si es True, muestra el paso a paso de la ejecución.
    :return: True si la cadena es aceptada, False en caso contrario.
    """

    current_state = dfa.initial_state
    if trace:
        print(f"Estado inicial: {current_state}")
    for symbol in input_string: #Este for valida que el símbolo pertenezca al alfabeto, revisa transición, calcula siguiente estado y actualiza estado
        if not dfa.has_symbol(symbol):
            if trace:
                print(f"Símbolo inválido: {symbol}")
            return False
        if not dfa.has_transition(current_state, symbol):
            if trace:
                print(f"No existe transición desde {current_state} con {symbol}")
            return False
        next_state = dfa.next_state(current_state, symbol)
        if trace:
            print(f"{current_state} --{symbol}--> {next_state}")
        current_state = next_state
    accepted = dfa.is_final(current_state)
    if trace:
        print(f"Estado final: {current_state}")
        if accepted:
            print("Resultado: Accepted")
        else:
            print("Resultado: Rejected")
            
    return accepted

