"""
Módulo que define el modelo propio de un Autómata Finito Determinista (DFA).
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

import json


class DFA:
    """
    Representa un Autómata Finito Determinista usando un modelo propio.
    """

    def __init__(self, states, alphabet, transitions, initial_state, final_states, description=""):
        """
        Inicializa una instancia de DFA.

        :param states: Conjunto de estados del DFA.
        :type states: list
        :param alphabet: Conjunto de símbolos del alfabeto.
        :type alphabet: list
        :param transitions: Diccionario de transiciones del DFA.
        :type transitions: dict
        :param initial_state: Estado inicial del DFA.
        :type initial_state: str
        :param final_states: Conjunto de estados finales del DFA.
        :type final_states: list
        :param description: Descripción opcional del autómata.
        :type description: str
        """
        self.description = description
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.final_states = final_states

    @classmethod
    def from_json(cls, path):
        """
        Crea una instancia de DFA a partir de un archivo JSON.

        :param path: Ruta del archivo JSON que describe el DFA.
        :type path: str
        :return: Instancia de DFA construida desde el archivo.
        :rtype: DFA
        """
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return cls(
            states=data["states"],
            alphabet=data["alphabet"],
            transitions=data["transitions"],
            initial_state=data["initial_state"],
            final_states=data["final_states"],
            description=data.get("description", "")
        )

    def to_json(self, path):
        """
        Guarda la instancia de DFA en un archivo JSON.

        :param path: Ruta del archivo JSON donde se guardará el DFA.
        :type path: str
        """
        data = {
            "description": self.description,
            "states": self.states,
            "alphabet": self.alphabet,
            "transitions": self.transitions,
            "initial_state": self.initial_state,
            "final_states": self.final_states
        }

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def has_symbol(self, symbol):
        """
        Verifica si un símbolo pertenece al alfabeto del DFA.

        :param symbol: Símbolo a verificar.
        :type symbol: str
        :return: True si el símbolo está en el alfabeto, False en caso contrario.
        :rtype: bool
        """
        return symbol in self.alphabet

    def has_transition(self, state, symbol):
        """
        Verifica si existe una transición definida para un estado y símbolo dados.

        :param state: Estado actual.
        :type state: str
        :param symbol: Símbolo de entrada.
        :type symbol: str
        :return: True si la transición existe, False en caso contrario.
        :rtype: bool
        """
        return state in self.transitions and symbol in self.transitions[state]

    def next_state(self, state, symbol):
        """
        Retorna el estado destino dado un estado actual y un símbolo de entrada.

        :param state: Estado actual.
        :type state: str
        :param symbol: Símbolo de entrada.
        :type symbol: str
        :return: Estado resultante después de la transición.
        :rtype: str
        """
        return self.transitions[state][symbol]

    def is_final(self, state):
        """
        Verifica si un estado es un estado de aceptación.

        :param state: Estado a verificar.
        :type state: str
        :return: True si el estado es de aceptación, False en caso contrario.
        :rtype: bool
        """
        return state in self.final_states

    def accepts(self, input_string):
        """
        Verifica si el DFA acepta una cadena de entrada dada.

        Procesa cada símbolo de la cadena aplicando la función de transición.
        Retorna False si encuentra un símbolo fuera del alfabeto o una
        transición no definida.

        :param input_string: Cadena de entrada a verificar.
        :type input_string: str
        :return: True si el DFA acepta la cadena, False en caso contrario.
        :rtype: bool
        """
        current_state = self.initial_state

        for symbol in input_string:
            if not self.has_symbol(symbol):
                return False

            if not self.has_transition(current_state, symbol):
                return False

            current_state = self.next_state(current_state, symbol)

        return self.is_final(current_state)

    def __str__(self):
        """
        Devuelve una representación en cadena del DFA.

        :return: Cadena que representa los componentes principales del DFA.
        :rtype: str
        """
        return (
            f"DFA:\n"
            f"  Descripción: {self.description}\n"
            f"  Estados: {self.states}\n"
            f"  Alfabeto: {self.alphabet}\n"
            f"  Estado inicial: {self.initial_state}\n"
            f"  Estados de aceptación: {self.final_states}\n"
            f"  Transiciones: {self.transitions}"
        )