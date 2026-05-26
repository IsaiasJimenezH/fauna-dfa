"""
Módulo de pruebas para verificar el análisis de DFA en analysis.py.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

from src.dfa.model import DFA

from src.dfa.analysis import (
    missing_transitions,
    is_complete,
    unreachable_states,
    useless_states
)

def create_complete_dfa():
    """
    Crea un DFA completo de prueba.
    :return: Instancia de DFA completo.
    """
    return DFA(
        description="DFA completo de prueba.",
        states=["q0", "q1"],
        alphabet=["0", "1"],
        transitions={
            "q0": {"0": "q0", "1": "q1"},
            "q1": {"0": "q1", "1": "q0"}
        },
        initial_state="q0",
        final_states=["q0"]
    )

def create_incomplete_dfa():
    """
    Crea un DFA incompleto de prueba.
    :return: Instancia de DFA incompleto.
    """
    return DFA(
        description="DFA incompleto de prueba.",
        states=["q0", "q1"],
        alphabet=["0", "1"],
        transitions={
            "q0": {"0": "q0", "1": "q1"},
            "q1": {"1": "q0"}
        },
        initial_state="q0",
        final_states=["q0"]
    )

def create_dfa_with_unreachable_state():
    """
    Crea un DFA con un estado inalcanzable.
    :return: Instancia de DFA con estado inalcanzable.
    """
    return DFA(
        description="DFA con estado inalcanzable.",
        states=["q0", "q1", "q2"],
        alphabet=["0", "1"],
        transitions={
            "q0": {"0": "q0", "1": "q1"},
            "q1": {"0": "q1", "1": "q0"},
            "q2": {"0": "q2", "1": "q2"}
        },
        initial_state="q0",
        final_states=["q1"]
    )

def create_dfa_with_useless_state():
    """
    Crea un DFA con un estado inútil.
    :return: Instancia de DFA con estado inútil.
    """
    return DFA(
        description="DFA con estado inútil.",
        states=["q0", "q1", "q2"],
        alphabet=["0", "1"],
        transitions={
            "q0": {"0": "q1", "1": "q2"},
            "q1": {"0": "q1", "1": "q1"},
            "q2": {"0": "q2", "1": "q2"}
        },
        initial_state="q0",
        final_states=["q1"]
    )

def test_missing_transitions_returns_empty_list_for_complete_dfa():
    """
    Verifica que un DFA completo no tenga transiciones faltantes.
    """
    dfa = create_complete_dfa()

    assert missing_transitions(dfa) == []
    assert is_complete(dfa) is True

def test_missing_transitions_detects_incomplete_dfa():
    """
    Verifica que se detecten transiciones faltantes en un DFA incompleto.
    """
    dfa = create_incomplete_dfa()

    assert missing_transitions(dfa) == [("q1", "0")]
    assert is_complete(dfa) is False

def test_unreachable_states_detects_unreachable_state():
    """
    Verifica que se detecten estados inalcanzables.
    """
    dfa = create_dfa_with_unreachable_state()
    assert unreachable_states(dfa) == ["q2"]

def test_unreachable_states_returns_empty_list_when_all_states_are_reachable():
    """
    Verifica que no se reporten estados inalcanzables cuando todos son alcanzables.
    """
    dfa = create_complete_dfa()
    assert unreachable_states(dfa) == []

def test_useless_states_detects_useless_state():
    """
    Verifica que se detecten estados inútiles.
    """
    dfa = create_dfa_with_useless_state()
    assert useless_states(dfa) == ["q2"]

def test_useless_states_returns_empty_list_when_all_states_are_useful():
    """
    Verifica que no se reporten estados inútiles cuando todos pueden llegar a un estado final.
    """
    dfa = create_complete_dfa()
    assert useless_states(dfa) == []