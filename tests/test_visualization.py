"""
Pruebas de visualización de FAuna.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

import subprocess
import sys
from pathlib import Path


def test_genera_png(tmp_path):
    """Compila un autómata extendido y verifica que la CLI genere una imagen."""
    root = Path(__file__).resolve().parents[1]
    compiled = tmp_path / "automata1_compiled.json"
    command = [sys.executable, "-m", "src.dfa.fauna_main"]

    subprocess.run(
        [*command, "compile", str(root / "examples" / "automata1.json"), "--o", str(compiled)],
        cwd=root,
        check=True,
    )
    subprocess.run(
        [*command, "view", "--format", "png", str(compiled)],
        cwd=root,
        check=True,
    )

    image = compiled.with_suffix(".png")
    assert image.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"), "El PNG no fue generado correctamente"
