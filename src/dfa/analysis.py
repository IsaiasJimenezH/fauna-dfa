"""
Módulo para analizar completitud, estados inalcanzables y estados inútiles de un DFA.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

def missing_transitions(dfa):
    """
    Retorna las transiciones faltantes de un DFA.
    Un DFA estándar completo debe tener una transición definida
    para cada estado y para cada símbolo del alfabeto.
    :param dfa: Instancia de la clase DFA que se desea analizar.
    :return: Lista de tuplas ``(estado, simbolo)`` que representan transiciones faltantes.
    """
    missing = []

    for state in dfa.states:
        for symbol in dfa.alphabet:
            if not dfa.has_transition(state, symbol):
                missing.append((state, symbol))
    return missing

def is_complete(dfa):
    """
    Indica si un DFA es completo.
    Un DFA es completo si no le falta ninguna transición para ningún
    estado con respecto a los símbolos de su alfabeto.
    :param dfa: Instancia de la clase DFA que se desea analizar.
    :return: True si el DFA es completo, False en caso contrario.
    """

    return len(missing_transitions(dfa)) == 0

def unreachable_states(dfa):
    """
    Retorna los estados inalcanzables de un DFA.
    Un estado es inalcanzable si no existe ningún camino desde el estado inicial
    hasta ese estado. Para calcularlo, se realiza un recorrido
    desde el estado inicial siguiendo las transiciones disponibles.
    :param dfa: Instancia de la clase DFA que se desea analizar.
    :return: Lista de estados inalcanzables.
    """
    reachable = set()
    pending = [dfa.initial_state]

    while pending:
        current_state = pending.pop()

        if current_state not in reachable:
            reachable.add(current_state)

            for symbol in dfa.alphabet:
                if dfa.has_transition(current_state, symbol):
                    next_state = dfa.next_state(current_state, symbol)

                    if next_state not in reachable:
                        pending.append(next_state)
    unreachable = []

    for state in dfa.states:
        if state not in reachable:
            unreachable.append(state)

    return unreachable


def useless_states(dfa):
    """
    Retorna los estados inútiles de un DFA.
    Un estado es inútil si desde él no se puede llegar a ningún estado final.
    Para calcularlos, se empieza desde los estados finales y se buscan todos los
    estados que pueden llegar a ellos.
    :param dfa: Instancia de la clase DFA que se desea analizar.
    :return: Lista de estados inútiles.
    """
    useful = set(dfa.final_states)
    changed = True

    while changed:
        changed = False
        for state in dfa.states:
            for symbol in dfa.alphabet:
                if dfa.has_transition(state, symbol):
                    next_state = dfa.next_state(state, symbol)

                    if next_state in useful and state not in useful:
                        useful.add(state)
                        changed = True

    useless = []

    for state in dfa.states:
        if state not in useful:
            useless.append(state)

    return useless