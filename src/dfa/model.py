"""
Módulo que define el modelo de un Autómata Finito Determinista (DFA).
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
        self.description = description
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.final_states = final_states

    @classmethod
    def from_json(cls, path):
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
        return symbol in self.alphabet

    def has_transition(self, state, symbol):
        return state in self.transitions and symbol in self.transitions[state]

    def next_state(self, state, symbol):
        return self.transitions[state][symbol]

    def is_final(self, state):
        return state in self.final_states

    def accepts(self, input_string):
        current_state = self.initial_state

        for symbol in input_string:
            if not self.has_symbol(symbol):
                return False

            if not self.has_transition(current_state, symbol):
                return False

            current_state = self.next_state(current_state, symbol)

        return self.is_final(current_state)

    def __str__(self):
        return (
            f"DFA:\n"
            f"  Descripción: {self.description}\n"
            f"  Estados: {self.states}\n"
            f"  Alfabeto: {self.alphabet}\n"
            f"  Estado inicial: {self.initial_state}\n"
            f"  Estados de aceptación: {self.final_states}\n"
            f"  Transiciones: {self.transitions}"
        )