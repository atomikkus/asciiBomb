# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python package that displays beautiful ASCII art of a dome structure with advanced color mixing support. The package can be installed via pip and used both as a CLI tool and as a Python library.

## Installation

Install the package in development mode:

```bash
pip install -e .
```

## Running the Code

### As a CLI Tool

After installation, use the `ascii-dome` command:

```bash
# Default (random colors per line)
ascii-dome

# No colors (monochrome)
ascii-dome --no-color

# Single color scheme
ascii-dome --color blue
ascii-dome -c red

# Gradient colors (smooth transition between colors)
ascii-dome --gradient --color red blue

# Custom color cycle (cycles through specified colors)
ascii-dome --colors red blue green

# Combined: gradient with custom colors
ascii-dome --gradient --colors red yellow green
```

### As a Python Library

```python
from ascii_dome import DOME, display_dome, get_color_codes

# Get the raw ASCII art string
print(DOME)

# Display dome with default settings
display_dome()

# Display with specific color scheme
display_dome(color='blue')

# Display with gradient
display_dome(gradient=True, color=['red', 'blue'])

# Display with custom color cycle
display_dome(colors=['red', 'blue', 'green'])
```

## File Structure

```
ascii-dome/
├── ascii_dome/
│   ├── __init__.py      # Package initialization and exports
│   ├── cli.py           # Command-line interface
│   └── core.py          # Core functionality (DOME string, color functions)
├── pyproject.toml       # Package configuration (PEP 621)
├── README.md            # Package documentation
├── LICENSE              # MIT License
└── CLAUDE.md            # This file
```

## Package Modules

### `ascii_dome.core`
Contains the core functionality:
- `DOME` - The ASCII art string
- `get_color_codes()` - Get color codes for a scheme
- `interpolate_color()` - Interpolate between two colors
- `get_gradient_colors()` - Get gradient color list
- `get_color_cycle()` - Get cycling color list
- `display_dome()` - Display the dome with options

### `ascii_dome.cli`
Contains the command-line interface:
- `main()` - CLI entry point (registered as `ascii-dome` command)

## Building the Package

Build source distribution and wheel:

```bash
python -m build
```

The package can then be installed from the built distribution:

```bash
pip install dist/ascii_dome-*.whl
```

## Publishing to PyPI

```bash
# Install twine if not already installed
pip install twine

# Upload to Test PyPI first (optional)
twine upload --repository testpypi dist/*

# Upload to PyPI
twine upload dist/*
```

## Development Notes

- The package uses modern Python packaging (PEP 621) with `pyproject.toml`
- No external dependencies required
- Python 3.7+ compatible
- Entry point registered as `ascii-dome` command
- All ANSI color codes are defined in `core.py`
- The package exports a clean API in `__init__.py`
