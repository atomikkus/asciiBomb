"""
Core functionality for ASCII dome generation and color manipulation.
"""

import random


# The ASCII art dome structure
DOME = """
                    _____
              _____/     \\_____
            /     \\           /     \\
          /         \\_______/         \\
         |    ___     \\   /     ___    |
         |   /   \\     \\_/     /   \\   |
         |  |  O  |           |  O  |  |
         |   \\___/   _______   \\___/   |
          \\         /       \\         /
           \\_______/         \\_______/
          /        \\_________/        \\
         /__________\\       /__________\\
        /            \\_____/            \\
       |                                |
       |     __    __    __    __      |
       |    |  |  |  |  |  |  |  |     |
       |    |__|  |__|  |__|  |__|     |
       |                                |
        \\      __    __    __         /
         \\    |  |  |  |  |  |        /
          \\___|__|__|__|__|__|_______/

"""


def get_color_codes(base_color=None):
    """Get color codes based on base color selection.

    Args:
        base_color (str, optional): Name of the color scheme. Defaults to None (rainbow).

    Returns:
        list: List of ANSI color codes for the selected scheme.
    """
    if base_color == 'red':
        return ['\033[31m', '\033[91m', '\033[41m']
    elif base_color == 'green':
        return ['\033[32m', '\033[92m', '\033[42m']
    elif base_color == 'blue':
        return ['\033[34m', '\033[94m', '\033[44m']
    elif base_color == 'yellow':
        return ['\033[33m', '\033[93m', '\033[43m']
    elif base_color == 'cyan':
        return ['\033[36m', '\033[96m', '\033[46m']
    elif base_color == 'magenta':
        return ['\033[35m', '\033[95m', '\033[45m']
    elif base_color == 'orange':
        return ['\033[38;5;208m', '\033[38;5;214m', '\033[38;5;220m']
    elif base_color == 'white':
        return ['\033[37m', '\033[97m', '\033[100m']
    elif base_color == 'black':
        return ['\033[30m', '\033[90m', '\033[40m']
    else:
        # Default rainbow colors
        return ['\033[31m', '\033[32m', '\033[33m', '\033[34m', '\033[38;5;208m']


def interpolate_color(color1, color2, ratio):
    """Create a color code by interpolating between two colors.

    Args:
        color1 (str): First ANSI color code.
        color2 (str): Second ANSI color code.
        ratio (float): Interpolation ratio (0.0 to 1.0).

    Returns:
        str: Interpolated ANSI color code.
    """
    # Extract RGB values from ANSI codes (simplified - uses closest match)
    colors = {
        '\033[31m': (255, 0, 0),    # Red
        '\033[32m': (0, 255, 0),    # Green
        '\033[34m': (0, 0, 255),    # Blue
        '\033[33m': (255, 255, 0),  # Yellow
        '\033[36m': (0, 255, 255),  # Cyan
        '\033[35m': (255, 0, 255),  # Magenta
        '\033[38;5;208m': (255, 140, 0),  # Orange
    }
    if color1 in colors and color2 in colors:
        r1, g1, b1 = colors[color1]
        r2, g2, b2 = colors[color2]
        r = int(r1 + (r2 - r1) * ratio)
        g = int(g1 + (g2 - g1) * ratio)
        b = int(b1 + (b2 - b1) * ratio)
        return f'\033[38;2;{r};{g};{b}m'
    return color1


def get_gradient_colors(num_lines, color_scheme='rainbow', custom_colors=None):
    """Get a list of colors for gradient effect across lines.

    Args:
        num_lines (int): Number of lines to generate colors for.
        color_scheme (str, optional): Base color scheme. Defaults to 'rainbow'.
        custom_colors (list, optional): Custom colors for gradient. Defaults to None.

    Returns:
        list: List of ANSI color codes for gradient effect.
    """
    # Map color names to their primary ANSI code
    color_name_to_primary = {
        'red': '\033[31m',
        'green': '\033[32m',
        'blue': '\033[34m',
        'yellow': '\033[33m',
        'cyan': '\033[36m',
        'magenta': '\033[35m',
        'orange': '\033[38;5;208m',
        'white': '\033[37m',
        'black': '\033[30m',
    }

    if custom_colors:
        # Use custom colors for gradient - interpolate between them
        color_codes = [color_name_to_primary.get(name.lower(), '\033[37m') for name in custom_colors]
    else:
        # Use the first two colors from the color scheme
        color_codes = get_color_codes(color_scheme)[:2]

    if len(color_codes) < 2:
        return color_codes * num_lines

    colors = []
    # Create smooth gradient across all lines
    for i in range(num_lines):
        if num_lines == 1:
            ratio = 0
        else:
            ratio = i / (num_lines - 1)

        # Find which color segment we're in
        segment_size = 1.0 / (len(color_codes) - 1)
        segment_idx = min(int(ratio / segment_size), len(color_codes) - 2)
        segment_ratio = (ratio - segment_idx * segment_size) / segment_size

        colors.append(interpolate_color(color_codes[segment_idx], color_codes[segment_idx + 1], segment_ratio))
    return colors


def get_color_cycle(colors_list, num_lines):
    """Get colors cycling through the provided list.

    Args:
        colors_list (list): List of color names to cycle through.
        num_lines (int): Number of lines to generate colors for.

    Returns:
        list: List of ANSI color codes that cycle through the provided colors.
    """
    if not colors_list:
        return []
    colors = []
    # Map color names to ANSI codes
    color_name_to_code = {
        'red': '\033[31m',
        'green': '\033[32m',
        'blue': '\033[34m',
        'yellow': '\033[33m',
        'cyan': '\033[36m',
        'magenta': '\033[35m',
        'orange': '\033[38;5;208m',
        'white': '\033[37m',
        'black': '\033[30m',
    }
    for i in range(num_lines):
        color_name = colors_list[i % len(colors_list)].lower()
        colors.append(color_name_to_code.get(color_name, '\033[37m'))
    return colors


def display_dome(color='rainbow', no_color=False, gradient=False, colors=None):
    """Display the ASCII dome with various color options.

    Args:
        color (str, optional): Color scheme name. Defaults to 'rainbow'.
        no_color (bool, optional): Disable colors. Defaults to False.
        gradient (bool, optional): Enable gradient mode. Defaults to False.
        colors (list, optional): Custom color cycle. Defaults to None.
    """
    reset = '\033[0m'
    lines = DOME.splitlines()

    if no_color:
        for line in lines:
            print(line)
    else:
        if gradient:
            # Gradient mode - can use custom colors if provided
            color_codes = get_gradient_colors(len(lines), color, colors)
            for i, line in enumerate(lines):
                print(color_codes[i] + line + reset)
        elif colors:
            # Custom color cycle mode
            color_codes = get_color_cycle(colors, len(lines))
            for i, line in enumerate(lines):
                print(color_codes[i] + line + reset)
        else:
            # Default: random color per line
            color_codes = get_color_codes(color.lower() if color else None)
            for line in lines:
                selected_color = random.choice(color_codes)
                print(selected_color + line + reset)
