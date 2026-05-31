"""
Módulo de pruebas para verificar el compilador de DFA extendido de FAUna.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""
from src.dfa.compiler import parse_sre, compile_dfa, VOCABULARY
from src.dfa.model import DFA


def create_extended_dfa():
    """
    Crea un DFA extendido de prueba.
    Reconoce cadenas que empiezan con una letra minúscula seguida de dígitos.
    :return: Instancia de DFA extendido para pruebas del compilador.
    """
    return DFA(
        description="DFA extendido de prueba: letra minúscula seguida de dígitos.",
        states=["q0", "q1", "q2"],
        alphabet=["[a-z]", "\\d"],
        transitions={
            "q0": {"[a-z]": "q1"},
            "q1": {"\\d": "q2"},
            "q2": {"\\d": "q2"}
        },
        initial_state="q0",
        final_states=["q2"]
    )


def test_parse_sre_dot_returns_full_vocabulary():
    """
    Verifica que el punto '.' retorne todo el vocabulario.
    """
    result = parse_sre(VOCABULARY, ".")
    assert result == list(VOCABULARY)


def test_parse_sre_range_returns_correct_chars():
    """
    Verifica que un rango [a-z] retorne las letras correctas.
    """
    result = parse_sre(VOCABULARY, "[a-z]")
    assert "a" in result
    assert "z" in result
    assert "m" in result
    assert "A" not in result
    assert len(result) == 26


def test_parse_sre_norange_excludes_correct_chars():
    """
    Verifica que un rango negado [^a-z] excluya las letras correctas.
    """
    result = parse_sre(VOCABULARY, "[^a-z]")
    assert "a" not in result
    assert "z" not in result
    assert "0" in result


def test_parse_sre_digit_class_returns_digits():
    """
    Verifica que la clase \\d retorne solo dígitos.
    """
    result = parse_sre(VOCABULARY, "\\d")
    assert result == ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]


def test_parse_sre_or_combines_results():
    """
    Verifica que el operador | combine correctamente dos expresiones.
    """
    result = parse_sre(VOCABULARY, "[a-z]|\\d")
    assert "a" in result
    assert "z" in result
    assert "0" in result
    assert "9" in result
    assert len(result) == 36


def test_parse_sre_single_char_returns_that_char():
    """
    Verifica que un carácter simple retorne ese mismo carácter.
    """
    result = parse_sre(VOCABULARY, "a")
    assert result == ["a"]


def test_compile_dfa_expands_transitions():
    """
    Verifica que compile_dfa expanda las transiciones SRE a caracteres individuales.
    """
    dfa = create_extended_dfa()
    compiled = compile_dfa(dfa)
    assert "a" in compiled.transitions["q0"]
    assert "z" in compiled.transitions["q0"]
    assert "0" in compiled.transitions["q1"]
    assert "9" in compiled.transitions["q1"]


def test_compile_dfa_preserves_states():
    """
    Verifica que compile_dfa preserve los estados del DFA original.
    """
    dfa = create_extended_dfa()
    compiled = compile_dfa(dfa)
    assert compiled.states == dfa.states
    assert compiled.initial_state == dfa.initial_state
    assert compiled.final_states == dfa.final_states


def test_compile_dfa_result_accepts_valid_string():
    """
    Verifica que el DFA compilado acepte cadenas válidas.
    """
    from src.dfa.runner import run_dfa
    dfa = create_extended_dfa()
    compiled = compile_dfa(dfa)
    assert run_dfa(compiled, "a1") is True
    assert run_dfa(compiled, "z99") is True


def test_compile_dfa_result_rejects_invalid_string():
    """
    Verifica que el DFA compilado rechace cadenas inválidas.
    """
    from src.dfa.runner import run_dfa
    dfa = create_extended_dfa()
    compiled = compile_dfa(dfa)
    assert run_dfa(compiled, "1a") is False
    assert run_dfa(compiled, "aa") is False