"""
Command-line interface for the ASCII dome package.
"""

import argparse
from .core import display_dome


def main():
    """Main entry point for the command-line interface."""
    parser = argparse.ArgumentParser(
        description='Display ASCII art of a dome structure with advanced color mixing support',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  # Default (random color per line)
  ascii-dome

  # No colors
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

Color Modes:
  --color [SCHEME]     Random colors per line from scheme (default: rainbow)
  --gradient           Smooth color transition between lines
  --colors C1 C2 C3... Custom color cycle (e.g., --colors red blue green)

Available color schemes:
  rainbow (default), red, green, blue, yellow, cyan, magenta, orange, white, black
        '''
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
        '--gradient',
        action='store_true',
        help='Color mode: Smooth color transition between lines'
    )

    parser.add_argument(
        '--colors',
        nargs='+',
        type=str,
        help='Custom color cycle mode: List of colors to cycle through (e.g., red blue green)'
    )

    args = parser.parse_args()

    # Handle color-base as alias for color
    if args.color_base:
        args.color = args.color_base

    # Validate color modes are not conflicting
    # Gradient can use custom colors together (--gradient --colors red blue)
    if args.gradient and args.colors and not args.colors is None:
        pass  # This is allowed - gradient uses custom colors
    elif args.colors and not args.gradient:
        pass  # Just custom colors, no gradient
    elif args.gradient and not args.colors:
        pass  # Just gradient with default colors
    else:
        # Both gradient and colors are None, which is fine (uses default rainbow)
        pass

    display_dome(
        color=args.color,
        no_color=args.no_color,
        gradient=args.gradient,
        colors=args.colors
    )


if __name__ == "__main__":
    main()
