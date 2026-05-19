"""
Módulo que define el modelo de un Autómata Finito Determinista (DFA).
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

import json

class DFA:
    def __init__(self, description, states, alphabet, transitions, initial_state, final_states):
        """
        Inicializa una instancia de DFA.
        :param states: Conjunto de estados del DFA.
        :param alphabet: Conjunto de símbolos del alfabeto.
        :param transitions: Diccionario de transiciones del DFA.
        :param initial_state: Estado inicial del DFA.
        :param final_states: Conjunto de estados finales del DFA.

        """
        self.description = description
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions
        self.initial_state = initial_state
        self.final_states = final_states
    
    @staticmethod
    def from_json(path):
        """
        Crea una instancia de DFA a partir de un archivo JSON.
        :param path: Ruta del archivo JSON que describe el DFA.
        :return: Instancia de DFA.
        """
        with open(path, 'r') as f:
            data = json.load(f)
        
        return DFA(
            description=data['description'],
            states=data['states'],
            alphabet=data['alphabet'],
            transitions=data['transitions'],
            initial_state=data['initial_state'],
            final_states=data['final_states']
        )
        
    def to_json(self, path):
        """
        Guarda la instancia de DFA en un archivo JSON.
        :param path: Ruta del archivo JSON donde se guardará el DFA.
        """
        data = {
            'description': self.description,
            'states': self.states,
            'alphabet': self.alphabet,
            'transitions': self.transitions,
            'initial_state': self.initial_state,
            'final_states': self.final_states
        }
        with open(path, 'w') as f:
            json.dump(data, f, indent=4)
            
    def __str__(self):
        """
        Devuelve una representación en cadena del DFA.
        :return: Cadena que representa el DFA.
        """
        return(
            f"DFA:\n"
            f"  Estados: {self.states}\n"
            f"  Alfabeto: {self.alphabet}\n"
            f"  Estado inicial: {self.initial_state}\n"
            f"  Estados de aceptación: {self.final_states}\n"
            f"  Transiciones: {self.transitions}"
            ) 
    def transition(self, state, symbol):
        """
        Realiza una transición desde un estado dado con un símbolo específico.
        :param state: Estado actual.
        :param symbol: Símbolo de entrada.
        :return: Estado resultante después de la transición, o None si no hay transición definida.
        """
        return self.transitions.get(state, {}).get(symbol)
    def accepts(self, input_string):
        """
        Verifica si el DFA acepta una cadena de entrada dada.
        :param input_string: Cadena de entrada a verificar.
        :return: True si el DFA acepta la cadena, False en caso contrario.
        """
        current_state = self.initial_state
        for symbol in input_string:
            next_state = self.transition(current_state, symbol)
            if next_state is None:
                return False
            current_state = next_state
        return current_state in self.final_states