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
    :raises SyntaxError: Si la cadena contiene símbolos no definidos en el alfabeto del DFA.
    """

    current_state = dfa.initial_state
    if trace:
        print(f"Estado inicial: {current_state}")
    for symbol in input_string:
        if not dfa.has_symbol(symbol):
            raise SyntaxError(f"Símbolo '{symbol}' no definido en el alfabeto del DFA.")
        if not dfa.has_transition(current_state, symbol):
            if trace:
                print(f"No existe transición desde {current_state} con {symbol}")
            return False
        next_state = dfa.next_state(current_state, symbol)
        if trace:
            print(f"{current_state} --{symbol}--> {next_state}")
        current_state = next_state
    accepted = dfa.is_final(current_state)

    if not accepted:
        raise SyntaxError(f"Cadena incompleta o no aceptada. Terminó en el estado {current_state}.")

    if trace:
        print(f"Estado final: {current_state}")
        if accepted:
            print("Resultado: Accepted")
        else:
            print("Resultado: Rejected")

    return accepted


        
def _next_string(s: str) -> str:
    """
    Retorna la siguiente cadena en orden lexicográfico.

    :param s: Cadena actual.
    :return: Cadena siguiente.
    """
    s = list(s)
    i = len(s) - 1
    while i >= 0:
        if s[i] < 'z':
            s[i] = chr(ord(s[i]) + 1)
            return ''.join(s)
        s[i] = 'a'
        i -= 1
    return 'a' * (len(s) + 1)


def generate_range(start: str, end: str):
    """
    Genera cadenas en el rango lexicográfico entre start y end de una en una.

    :param start: Cadena inicial del rango.
    :param end: Cadena final del rango.
    :return: Generador de cadenas en el rango.
    """
    current = start
    while current <= end:
        yield current
        current = _next_string(current)


def run_range(dfa, start: str, end: str, trace: bool = False, max_cadenas: int = 20):
    """
    Ejecuta el DFA con todas las cadenas en un rango lexicográfico.

    :param dfa: Instancia de la clase DFA.
    :param start: Cadena inicial del rango.
    :param end: Cadena final del rango.
    :param trace: Si es True, muestra el paso a paso de cada cadena.
    :param max_cadenas: Límite máximo de cadenas a probar. Por defecto 20.
    :raises ValueError: Si start y end tienen diferente longitud.
    """
    if len(start) != len(end):
        raise ValueError(f"Las cadenas del rango deben tener la misma longitud: '{start}' y '{end}'")

    aceptadas = []
    rechazadas = []
    total = 0

    for cadena in generate_range(start, end):
        if total >= max_cadenas:
            print(f"Advertencia: se alcanzó el límite de {max_cadenas} cadenas.")
            break
        try:
            resultado = run_dfa(dfa, cadena, trace)
            if resultado:
                aceptadas.append(cadena)
            else:
                rechazadas.append(cadena)
        except SyntaxError:
            rechazadas.append(cadena)
        total += 1

    print(f"\nRango: '{start}' - '{end}'")
    print(f"Total probadas: {total}")
    print(f"\nAceptadas ({len(aceptadas)}):")
    for c in aceptadas:
        print(f"  {c}")
    print(f"\nRechazadas ({len(rechazadas)}):")
    for c in rechazadas:
        print(f"  {c}")