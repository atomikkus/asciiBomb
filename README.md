# ASCII Dome

A Python package that displays beautiful ASCII art of a dome structure with advanced color mixing support.

![ASCII Dome Preview](https://via.placeholder.com/800x400.png?text=ASCII+Dome+Preview)

## Features

- Beautiful ASCII art dome structure
- Multiple color schemes (rainbow, red, green, blue, yellow, cyan, magenta, orange, white, black)
- Smooth gradient color transitions
- Custom color cycling
- Command-line interface with various options
- Pure Python - no dependencies required

## Installation

### From PyPI (Recommended)

```bash
pip install ascii-dome
```

### From Source

```bash
pip install git+https://github.com/satyaprakash/ascii-dome.git
```

Or clone and install locally:

```bash
git clone https://github.com/satyaprakash/ascii-dome.git
cd ascii-dome
pip install .
```

## Usage

### Command Line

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

### As a Library

You can also use ascii-dome as a library in your Python code:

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

# Get color codes
colors = get_color_codes('rainbow')
print(colors)
```

## Color Schemes

Available color schemes:

- `rainbow` (default) - Multiple colors per line
- `red` - Red shades
- `green` - Green shades
- `blue` - Blue shades
- `yellow` - Yellow shades
- `cyan` - Cyan shades
- `magenta` - Magenta shades
- `orange` - Orange shades
- `white` - White/gray shades
- `black` - Black/gray shades

## Color Modes

### Random Colors (Default)
Each line gets a random color from the selected scheme.

```bash
ascii-dome --color blue
```

### Gradient
Smooth color transition between lines.

```bash
ascii-dome --gradient --color red blue
```

### Custom Color Cycle
Cycles through a list of specified colors.

```bash
ascii-dome --colors red blue green yellow
```

## Python API

### Core Constants and Functions

```python
from ascii_dome import (
    DOME,                          # The ASCII art string
    get_color_codes,              # Get color codes for a scheme
    interpolate_color,            # Interpolate between two colors
    get_gradient_colors,          # Get gradient color list
    get_color_cycle,              # Get cycling color list
    display_dome,                 # Display the dome with options
)
```

#### `DOME`
A string containing the ASCII art dome structure.

#### `get_color_codes(base_color=None)`
Returns a list of ANSI color codes for the specified color scheme.

```python
colors = get_color_codes('blue')  # Returns blue color codes
```

#### `interpolate_color(color1, color2, ratio)`
Creates a color code by interpolating between two colors.

```python
color = interpolate_color('\033[31m', '\033[34m', 0.5)  # Halfway between red and blue
```

#### `get_gradient_colors(num_lines, color_scheme='rainbow', custom_colors=None)`
Gets a list of colors for gradient effect across lines.

```python
colors = get_gradient_colors(30, 'blue')
```

#### `get_color_cycle(colors_list, num_lines)`
Gets colors cycling through the provided list.

```python
colors = get_color_cycle(['red', 'blue', 'green'], 30)
```

#### `display_dome(**kwargs)`
Display the ASCII dome with various options.

**Parameters:**
- `color` (str): Color scheme name (default: 'rainbow')
- `no_color` (bool): Disable colors (default: False)
- `gradient` (bool): Enable gradient mode (default: False)
- `colors` (list): Custom color cycle (default: None)

```python
from ascii_dome import display_dome

# Default
display_dome()

# With custom settings
display_dome(color='blue', gradient=True)
```

## Development

### Clone the Repository

```bash
git clone https://github.com/satyaprakash/ascii-dome.git
cd ascii-dome
```

### Install in Development Mode

```bash
pip install -e .
```

### Run Tests

```bash
# (Tests will be added in the future)
```

### Package Structure

```
ascii-dome/
├── ascii_dome/
│   ├── __init__.py      # Package initialization and exports
│   ├── cli.py           # Command-line interface
│   └── core.py          # Core functionality (DOME string, color functions)
├── pyproject.toml       # Package configuration
├── README.md            # This file
└── LICENSE              # License file
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Satya Prakash

## Acknowledgments

- Built with pure Python - no external dependencies
- ANSI color codes for terminal coloring
