import os
import sys
sys.path.insert(0, os.path.abspath('../src/dfa'))
sys.path.insert(0, os.path.abspath('../tests'))

project = 'FAuna'
copyright = '2026, Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas'
author = 'Isabel Salazar Castillo, Isaias Jiménez Herrera, José Daniel Morales Moreno y José Gabriel Ismaiel Salas'
release = '1.0'

extensions = ['sphinx.ext.autodoc']

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
language = 'es'

html_theme = 'alabaster'
html_static_path = ['_static']