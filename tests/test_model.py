"""
Módulo de pruebas para verificar el modelo propio DFA de FAUna.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

from src.dfa.model import DFA


def create_test_dfa():
    """
    Crea un DFA estándar de prueba usando el modelo propio.
    El DFA reconoce cadenas sobre {0, 1} cuya cantidad de unos es múltiplo de tres.
    :return: Instancia de DFA para pruebas del modelo.
    """
    return DFA(
        description="DFA de prueba para cadenas con cantidad de unos múltiplo de tres.",
        states=["q0", "q1", "q2"],
        alphabet=["0", "1"],
        transitions={
            "q0": {"0": "q0", "1": "q1"},
            "q1": {"0": "q1", "1": "q2"},
            "q2": {"0": "q2", "1": "q0"}
        },
        initial_state="q0",
        final_states=["q0"]
    )


def test_model_stores_dfa_data_correctly():
    """
    Verifica que el modelo propio almacene correctamente los datos del DFA.
    """
    dfa = create_test_dfa()

    assert dfa.description == "DFA de prueba para cadenas con cantidad de unos múltiplo de tres."
    assert dfa.states == ["q0", "q1", "q2"]
    assert dfa.alphabet == ["0", "1"]
    assert dfa.initial_state == "q0"
    assert dfa.final_states == ["q0"]
    assert dfa.transitions["q0"]["1"] == "q1"


def test_model_checks_symbols_correctly():
    """
    Verifica que el modelo propio identifique símbolos válidos e inválidos.
    """
    dfa = create_test_dfa()

    assert dfa.has_symbol("0") is True
    assert dfa.has_symbol("1") is True
    assert dfa.has_symbol("2") is False


def test_model_checks_transitions_correctly():
    """
    Verifica que el modelo propio identifique transiciones existentes y faltantes.
    """
    dfa = create_test_dfa()

    assert dfa.has_transition("q0", "0") is True
    assert dfa.has_transition("q0", "1") is True
    assert dfa.has_transition("q0", "2") is False
    assert dfa.has_transition("q3", "0") is False


def test_model_returns_next_state_correctly():
    """
    Verifica que el modelo propio retorne correctamente el siguiente estado.
    """
    dfa = create_test_dfa()

    assert dfa.next_state("q0", "1") == "q1"
    assert dfa.next_state("q1", "1") == "q2"
    assert dfa.next_state("q2", "1") == "q0"
    assert dfa.next_state("q1", "0") == "q1"


def test_model_checks_final_states_correctly():
    """
    Verifica que el modelo propio reconozca estados finales y no finales.
    """
    dfa = create_test_dfa()

    assert dfa.is_final("q0") is True
    assert dfa.is_final("q1") is False
    assert dfa.is_final("q2") is False


def test_model_accepts_valid_strings():
    """
    Verifica que el modelo propio acepte cadenas válidas.
    """
    dfa = create_test_dfa()

    assert dfa.accepts("") is True
    assert dfa.accepts("0") is True
    assert dfa.accepts("111") is True
    assert dfa.accepts("10101") is True


def test_model_rejects_invalid_strings():
    """
    Verifica que el modelo propio rechace cadenas inválidas.
    """
    dfa = create_test_dfa()

    assert dfa.accepts("1") is False
    assert dfa.accepts("11") is False
    assert dfa.accepts("1111") is False
    assert dfa.accepts("112") is False