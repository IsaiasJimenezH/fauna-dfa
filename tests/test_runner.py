"""
Módulo de pruebas para verificar la ejecución de DFA con runner.py.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

import pytest

from src.dfa.model import DFA
from src.dfa.runner import run_dfa


def create_test_dfa():
    """
    Crea un DFA estándar de prueba para runner.py.
    El DFA reconoce cadenas sobre {0, 1} cuya cantidad de unos es múltiplo de tres.
    :return: Instancia de DFA para pruebas del runner.
    """

    return DFA(
        description="DFA de prueba para runner.py.",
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


def test_runner_accepts_empty_string_when_initial_state_is_final():
    """
    Verifica que el runner acepte la cadena vacía si el estado inicial es final.
    """
    dfa = create_test_dfa()

    assert run_dfa(dfa, "") is True


def test_runner_accepts_valid_strings():
    """
    Verifica que el runner acepte cadenas válidas.
    """
    dfa = create_test_dfa()

    assert run_dfa(dfa, "0") is True
    assert run_dfa(dfa, "111") is True
    assert run_dfa(dfa, "10101") is True


def test_runner_rejects_invalid_strings():
    """
    Verifica que el runner rechace cadenas que no terminan en estado final.
    """
    dfa = create_test_dfa()

    with pytest.raises(SyntaxError, match="Cadena incompleta o no aceptada"):
        run_dfa(dfa, "1")
    with pytest.raises(SyntaxError, match="Cadena incompleta o no aceptada"):
        run_dfa(dfa, "11")
    with pytest.raises(SyntaxError, match="Cadena incompleta o no aceptada"):
        run_dfa(dfa, "1111")


def test_runner_rejects_symbols_outside_alphabet():
    """
    Verifica que el runner rechace entradas con símbolos fuera del alfabeto.
    """
    dfa = create_test_dfa()

    with pytest.raises(SyntaxError, match="no definido en el alfabeto"):
        run_dfa(dfa, "112")
    with pytest.raises(SyntaxError, match="no definido en el alfabeto"):
        run_dfa(dfa, "10A")


def test_runner_rejects_missing_transition():
    """
    Verifica que el runner rechace si falta una transición en el DFA.
    """
    dfa = DFA(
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

    assert run_dfa(dfa, "10") is False


def test_runner_trace_prints_execution_steps(capsys):
    """
    Verifica que el runner imprima el recorrido cuando trace es True.

    :param capsys: Fixture de pytest para capturar la salida en consola.
    """
    dfa = create_test_dfa()

    result = run_dfa(dfa, "111", trace=True)
    captured = capsys.readouterr()

    assert result is True
    assert "Estado inicial: q0" in captured.out
    assert "q0 --1--> q1" in captured.out
    assert "q1 --1--> q2" in captured.out
    assert "q2 --1--> q0" in captured.out
    assert "Estado final: q0" in captured.out
    assert "Resultado: Accepted" in captured.out