import sys
import argparse
import random

class Letras:
    aVar = ['  ████╗  ', ' ██╔═██╗ ', '██╔╝ ╚██╗', '████████║', '██╔═══██║', '╚═╝   ╚═╝']
    bVar = ['█████╗ ', '██╔═██╗', '█████╔╝', '██╔═██╗', '█████╔╝', '╚════╝ ']
    cVar = ['  ████╗ ', ' ██╔═██╗', '██╔╝ ╚═╝', '╚██╗ ██╗', ' ╚████╔╝', '  ╚═══╝ ']
    dVar = ['████╗  ', '██╔═██╗', '██║ ██║', '██║ ██║', '████╔═╝', '╚═══╝  ']
    eVar = ['██████╗', '██╔═══╝', '████╗  ', '██╔═╝  ', '██████╗', '╚═════╝']
    fVar = ['██████╗', '██╔═══╝', '████╗  ', '██╔═╝  ', '██║    ', '╚═╝    ']
    gVar = [' █████╗ ',  '██╔═══╝ ',  '██║ ██╗ ',  '██║ ╚██╗',  '╚█████╔╝',  ' ╚════╝ ']
    hVar = ['██╗   ██╗', '██║   ██║', '████████║', '██╔═══██║', '██║   ██║', '╚═╝   ╚═╝']
    iVar = ['██╗', '██║', '██║', '██║', '██║', '╚═╝']
    jVar = ['██╗    ', '██║    ', '██║    ', '██║ ██╗', '╚████╔╝', ' ╚═══╝ ']
    kVar = ['██╗ ██╗', '██║██╔╝', '████╔╝ ', '██╔██╗ ', '██║╚██╗', '╚═╝ ╚═╝']
    lVar = ['██╗    ', '██║    ', '██║    ', '██║    ', '██████╗', '╚═════╝']
    mVar = ['████    ████╗', '██╔██╗ ██╔██║', '██║██║ ██║██║', '██║╚═██╔═╝██║', '██║  ╚═╝  ██║', '╚═╝       ╚═╝']
    nVar = ['████╗ ██╗', '██╔██╗██║', '██║██║██║', '██║██║██║', '██║╚████║', '╚═╝ ╚═══╝']
    oVar = ['  ████╗  ', ' ██╔═██╗ ', '██╔╝ ╚██╗', '╚██╗ ██╔╝', ' ╚████╔╝ ', '  ╚═══╝  ']
    pVar = ['█████╗ ', '██╔═██╗', '█████╔╝', '██╔══╝ ', '██║    ', '╚═╝    ']
    rVar = ['█████╗ ', '██╔═██╗', '█████╔╝', '██╔═██╗', '██║ ██║', '╚═╝ ╚═╝']
    sVar = [' ████╗ ', '██╔══╝ ', '╚████╗ ', ' ╚══██╗', ' ████╔╝', ' ╚═══╝ ']
    tVar = ['████████╗', '╚══██╔══╝', '   ██║   ', '   ██║   ', '   ██║   ', '   ╚═╝   ']
    uVar = ['██╗   ██╗', '██║   ██║', '██║   ██║', '██║   ██║', '╚██████╔╝', ' ╚═════╝ ']
    vVar = ['██╗   ██╗', '██║   ██║', '██║   ██╗', '╚██╗ ██╔╝', ' ╚═██╔═╝ ', '   ╚═╝   ']
    wVar = ['██╗   ███╗   ██╗', '██║   ███║   ██║', '██║   ███║   ██║', '╚██╗ ██╔██╗ ██╔╝', ' ╚═██╔═╝╚═██╔═╝ ', '   ╚═╝    ╚═╝   ']
    xVar = ['██╗  ██╗', '╚██╗██╔╝', ' ╚███╔╝ ', ' ██╔██╗ ', '██╔╝╚██╗', '╚═╝  ╚═╝']
    yVar = ['██╗ ██╗', '██║ ██║', '╚═██╔═╝', '  ██║  ', '  ██║  ', '  ╚═╝  ']
    zVar = ['███████╗', '╚════██║', ' █████╔╝', '██╔═══╝ ', '███████╗', '╚══════╝']
    n0Var = ['██████╗', '██╔═██║', '██║ ██║', '██║ ██║', '██████║', '╚═════╝']
    n1Var = [' ███╗  ', ' ╚██║  ', '  ██║  ', '  ██║  ', '██████╗', '╚═════╝']
    n2Var = ['██████╗', '╚═══██║', '██████║', '██╔═══╝', '██████╗', '╚═════╝']
    n3Var = ['██████╗', '╚═══██║', '██████║', '╚═══██║', '██████║', '╚═════╝']
    n4Var = ['██╗ ██╗', '██║ ██╗', '██████║', '╚═══██║', '    ██║', '    ╚═╝']
    n5Var = ['██████╗', '██╔═══╝', '██████╗', '╚═══██║', '██████║', '╚═════╝']
    n6Var = ['██████╗', '██╔═══╝', '██████╗', '██║██║', '██████║', '╚═════╝']
    n7Var = ['██████╗', '╚═══██║', '    ██║', '    ██║', '    ██║', '    ╚═╝']
    n8Var = ['██████╗', '██╔═██║', '██████║', '██╔═██║', '██████║', '╚═════╝']
    n9Var = ['██████╗', '██╔═██║', '██████║', '╚═══██║', '██████║', '╚═════╝']


def get_color_codes(base_color=None):
    """Get color codes based on base color selection."""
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
    """Create a color code by interpolating between two colors."""
    # Extract RGB values from ANSI codes (simplified - uses closest match)
    # For more precise interpolation, we'd need full RGB parsing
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


def get_per_char_colors(text, color_scheme='rainbow'):
    """Get a list of color codes for each character in the text."""
    base_colors = get_color_codes(color_scheme)
    colors = []
    for _ in text:
        colors.append(random.choice(base_colors))
    return colors


def get_gradient_colors(num_lines, color_scheme='rainbow', custom_colors=None):
    """Get a list of colors for gradient effect across lines."""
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
    """Get colors cycling through the provided list."""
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


def p3d(text, color='rainbow', no_color=False, color_per_char=False, gradient=False, colors=None):
    comp1 = ''
    comp2 = ''
    comp3 = ''
    comp4 = ''
    comp5 = ''
    comp6 = ''
    for i in text.lower():
        try:
            num = int(i)
            comp1 += eval('Letras.n{}Var[0]'.format(num))
            comp2 += eval('Letras.n{}Var[1]'.format(num))
            comp3 += eval('Letras.n{}Var[2]'.format(num))
            comp4 += eval('Letras.n{}Var[3]'.format(num))
            comp5 += eval('Letras.n{}Var[4]'.format(num))
            comp6 += eval('Letras.n{}Var[5]'.format(num))
        except ValueError:
            if i == ' ':
                comp1 += '  '
                comp2 += '  '
                comp3 += '  '
                comp4 += '  '
                comp5 += '  '
                comp6 += '  '
            else:
                comp1 += eval('Letras.{}Var[0]'.format(i))
                comp2 += eval('Letras.{}Var[1]'.format(i))
                comp3 += eval('Letras.{}Var[2]'.format(i))
                comp4 += eval('Letras.{}Var[3]'.format(i))
                comp5 += eval('Letras.{}Var[4]'.format(i))
                comp6 += eval('Letras.{}Var[5]'.format(i))

    lines = [comp1, comp2, comp3, comp4, comp5, comp6]
    reset = '\033[0m'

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
        elif color_per_char:
            # Per-character coloring
            base_colors = get_color_codes(color)
            for line in lines:
                colored_line = ''
                for char in line:
                    if char == ' ':
                        colored_line += char
                    else:
                        colored_line += random.choice(base_colors) + char + reset
                print(colored_line)
        else:
            # Default: random color per line
            color_codes = get_color_codes(color.lower() if color else None)
            for line in lines:
                selected_color = random.choice(color_codes)
                print(selected_color + line + reset)


def main():
    parser = argparse.ArgumentParser(
        description='Display ASCII art of 3D words/letters with advanced color mixing support',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Default (random color per line)
  python ascii_3d_word.py "Hello"

  # No colors
  python ascii_3d_word.py "Hello" --no-color

  # Single color scheme
  python ascii_3d_word.py "Hello" --color blue
  python ascii_3d_word.py "Hello" -c red

  # Per-character colors (each char gets different color)
  python ascii_3d_word.py "Rainbow" --color-per-char

  # Gradient colors (smooth transition between colors)
  python ascii_3d_word.py "Gradient" --gradient --color red blue

  # Custom color cycle (cycles through specified colors)
  python ascii_3d_word.py "Mix" --colors red blue green

  # Combined: gradient with custom colors
  python ascii_3d_word.py "Color" --gradient --colors red yellow green

Color Modes:
  --color [SCHEME]     Random colors per line from scheme (default: rainbow)
  --color-per-char     Each character gets a different random color
  --gradient           Smooth color transition between lines
  --colors C1 C2 C3... Custom color cycle (e.g., --colors red blue green)

Available color schemes:
  rainbow (default), red, green, blue, yellow, cyan, magenta, orange, white, black

Note: Maximum 10 letters (spaces are ignored when counting). Supported: a-z, 0-9, spaces
        '''
    )

    parser.add_argument(
        'word',
        type=str,
        help='Text to display (max 10 letters, spaces ignored in count)'
    )

    parser.add_argument(
        '-c', '--color',
        type=str,
        default='rainbow',
        help='Color scheme to use (default: rainbow). Use --no-color to disable colors.'
    )

    parser.add_argument(
        '--no-color',
        action='store_true',
        help='Disable colored output (monochrome)'
    )

    parser.add_argument(
        '-b', '--color-base',
        type=str,
        help='Alias for --color option'
    )

    parser.add_argument(
        '--color-per-char',
        action='store_true',
        help='Color mode: Each character gets a different random color'
    )

    parser.add_argument(
        '--gradient',
        action='store_true',
        help='Color mode: Smooth color transition between lines'
    )

    parser.add_argument(
        '--colors',
        nargs='+',
        type=str,
        help='Custom colors: List of colors for --gradient or --colors mode (e.g., red blue green)'
    )

    args = parser.parse_args()

    # Validate word length
    word_no_spaces = args.word.replace(' ', '')
    if len(word_no_spaces) > 10:
        print('Error: Limited to 10 letters (ignoring spaces).')
        sys.exit(1)

    # Handle color-base as alias for color
    if args.color_base:
        args.color = args.color_base

    # Validate color modes are not conflicting
    # Gradient can use custom colors, but not with color-per-char
    mode_count = sum([args.color_per_char, args.gradient and not args.colors is not None, args.colors is not None and not args.gradient])
    if mode_count > 1:
        print('Error: Cannot use multiple color modes at once. Choose one of: --color-per-char, --gradient, or --colors')
        sys.exit(1)
    # If gradient and colors are both set, that's allowed (gradient uses custom colors)
    if args.gradient and args.colors:
        pass  # This is allowed

    p3d(args.word, args.color, args.no_color, args.color_per_char, args.gradient, args.colors)


if __name__ == '__main__':
    main()
