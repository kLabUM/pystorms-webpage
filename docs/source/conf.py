# Configuration file for the Sphinx documentation builder.
#
# For a full list of options see
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------

project = "pystorms"
copyright = "2022-2026, Open-Storm"
author = "Abhiram Mullapudi, Sara P. Rimer, Sara C. Troutman"

# The full version, including alpha/beta/rc tags
release = "2.0.0"
version = "2.0"


# -- General configuration ---------------------------------------------------

extensions = [
    "sphinx.ext.napoleon",
    "sphinx.ext.autodoc",
    "sphinx.ext.mathjax",
]

language = "en"

templates_path = ["_templates"]

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store", "**.ipynb_checkpoints"]

# -- Options for HTML output -------------------------------------------------

html_theme = "pydata_sphinx_theme"
html_title = "pystorms"

html_context = {
    "default_mode": "auto",
}

html_theme_options = {
    "github_url": "https://github.com/kLabUM/pystorms",
    "icon_links": [
        {
            "name": "PyPI",
            "url": "https://pypi.org/project/pystorms/",
            "icon": "fas fa-box",
            "type": "fontawesome",
        },
    ],
    "external_links": [
        {"name": "Website", "url": "https://pystorms.netlify.app"},
        {
            "name": "Changelog",
            "url": "https://github.com/kLabUM/pystorms/blob/master/CHANGELOG.md",
        },
    ],
    "show_nav_level": 2,
    "show_toc_level": 2,
}
