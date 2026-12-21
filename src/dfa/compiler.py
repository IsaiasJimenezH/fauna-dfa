"""
Módulo para compilar un DFA extendido en un DFA estándar.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera,
José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

import string
if __package__:
    from .model import DFA
else:
    from model import DFA

# Vocabulario estándar
VOCABULARY = (
    list(string.ascii_letters) +   # a-z, A-Z
    list(string.digits) +           # 0-9
    [' ', '\t', '\n', '.', '\\', '[', ']', '-', '^', '@', '$', '_', '#']
)

def _split_or(s):
    """Divide una cadena por el operador '|' respetando los corchetes.
    :param s: Expresión SRE a separar.
    :return: Lista de subexpresiones separadas por '|'.
    """
    parts = []
    current = []
    depth = 0
    for c in s:
        if c == '[':
            depth += 1
            current.append(c)
        elif c == ']':
            depth -= 1
            current.append(c)
        elif c == '|' and depth == 0:
            parts.append(''.join(current))
            current = []
        else:
            current.append(c)
    parts.append(''.join(current))
    return parts

def _parse_range_interior(interior):
    """Parsea el interior de un rango, por ejemplo 'a-z' o '0-9'.
    
    :param interior: Cadena dentro de los corchetes.
    :return: Conjunto de caracteres representados por el rango.
    """
    if len(interior) == 3 and interior[1] == '-':
        start = interior[0]
        end = interior[2]
        return [chr(c) for c in range(ord(start), ord(end) + 1)]
    return []

def parse_sre(V: list, input: str) -> list:
    """
    Parsea una expresión SRE y devuelve una lista de conjuntos de caracteres.
    
    :param V: Vocabulario del DFA, caracteres válidos.
    :param input: Expresión SRE a parsear.
    :return: Lista de conjuntos de caracteres representados por la SRE.
    """
    
    s = input.strip()
    
    # Manejar OR diviendo la expresión por '|'
    parts = _split_or(s)
    if len(parts) > 1:
        result = []
        for part in parts:
            result.extend(parse_sre(V, part))
        return list(dict.fromkeys(result))  # Eliminar duplicados manteniendo el orden
    
    # El punto '.' representa cualquier carácter del vocabulario
    if s == '.':
        return list(V)
    
    # Manejar rango negado: [^a-z], es decir, todo el vocabulario menos el rango especificado.
    
    if s.startswith('[^') and s.endswith(']'):
        interior = s[2:-1]
        range_chars = _parse_range_interior(interior)
        return [c for c in V if c not in range_chars]

    # Manejar rango normal: [a-z]
    if s.startswith('[') and s.endswith(']'):
        interior = s[1:-1]
        return _parse_range_interior(interior)
    
    # Clases y caracteres "escapados".
    # El backslash \ cambia el significado del carácter que le sigue.
    # Ejemplo: \d no es la letra d, sino "todos los dígitos del 0 al 9".
    
    if s.startswith('\\') and len(s) == 2:
        char = s[1]
        if char == 'd':
            return list(string.digits)
        elif char == 'w':
            return list(string.ascii_letters + string.digits)
        elif char == 's':
            return ['\n', '\t']
        elif char == 'n':
            return ['\n']
        elif char == 't':
            return ['\t']
        else:
            return [char] if char in V else []
        
    # Caracter simple
    
    if len(s) == 1:
        return [s] if s in V else []
    return []


def compile_dfa(dfa):
    """
    Convierte un DFA extendido a uno estándar.
    Las transiciones con expresiones SRE se expanden a caracteres individuales.

    :param dfa: Instancia de DFA extendido.
    :return: Nueva instancia de DFA estándar.
    """
    new_transitions = {}
    new_alphabet = set()

    for state, trans in dfa.transitions.items():
        new_transitions[state] = {}
        for symbol, next_state in trans.items():
            # Expandir la expresión SRE a lista de caracteres
            chars = parse_sre(VOCABULARY, symbol)
            for char in chars:
                new_transitions[state][char] = next_state
                new_alphabet.add(char)

    return DFA(
        states=dfa.states,
        alphabet=sorted(list(new_alphabet)),
        transitions=new_transitions,
        initial_state=dfa.initial_state,
        final_states=dfa.final_states
    )