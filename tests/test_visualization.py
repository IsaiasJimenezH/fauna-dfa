"""
Pruebas de visualización de FAuna.
Curso: EIF203 Estructuras Discretas
Universidad Nacional (UNA)
Autores: Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas
Semestre: I-2026
"""

import os #la herramienta os nos permite ejecutar comandos del sistema y verificar si existen archivos.
 
def test_genera_png():
    """Prueba que se genera correctamente el archivo PNG."""
    os.system('python src\\dfa\\fauna_main.py examples\\automata1.json')
    assert os.path.exists('examples\\automata1.png'), "El PNG no fue generado"
    print("Prueba exitosa: PNG generado correctamente")

if __name__ == 'main':
    test_genera_png()
    print("Prueba exitosa: PNG generado correctamente")