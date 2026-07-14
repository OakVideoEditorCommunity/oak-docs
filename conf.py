# Configuration file for the Sphinx documentation builder.

project = 'Oak Video Editor Manual'
copyright = '2025, Oak Video Editor Community'
author = 'Oak Video Editor Community'
release = '0.4'

extensions = []

templates_path = ['_templates']
exclude_patterns = [
    '_build',
    'Thumbs.db',
    '.DS_Store',
    '.venv',
    'venv',
    'README.md',
    'Makefile',
    'make.bat',
]

html_theme = 'alabaster'
html_static_path = ['images']
html_title = 'Oak Video Editor Manual'

# Hide the Next/Previous relation links so the global language setting does not
# produce mixed-language navigation labels on the English pages.
html_sidebars = {
    '**': ['about.html', 'navigation.html', 'searchbox.html'],
}

# The default language of the root documentation is English.
# Chinese pages live under zh/ and use a patched copy of this file.
language = 'en'
