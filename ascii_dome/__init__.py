"""
ASCII Dome - A Python package for displaying ASCII art of a dome structure with advanced color mixing.

This package provides both a command-line interface and a Python API for generating
and displaying beautiful ASCII art dome structures with various color effects.
"""

from .core import (
    DOME,
    get_color_codes,
    interpolate_color,
    get_gradient_colors,
    get_color_cycle,
    display_dome,
)

__version__ = "1.0.0"
__author__ = "Satya Prakash"

__all__ = [
    "DOME",
    "get_color_codes",
    "interpolate_color",
    "get_gradient_colors",
    "get_color_cycle",
    "display_dome",
]
