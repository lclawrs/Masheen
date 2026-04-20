# Masheen 🦾

A brainf**k interpreting masheen.

## Usage

Run a file:
```bash
python -m Masheen myprogram.bf
```

Run the classic Hello World:
```bash
python -m Masheen --hello
```

## Built-in Programs

List all built-in example programs:
```bash
python -m Masheen --list
```

Run a named built-in:
```bash
python -m Masheen --run hello
python -m Masheen --run sierpinski
python -m Masheen --run beer
```

### Available programs

| Name | Description |
|------|-------------|
| `hello` | Prints 'Hello World!' — the classic entry point |
| `cat` | Echoes input back |
| `rot13` | ROT13 cipher (its own inverse!) |
| `fibonacci` | Fibonacci numbers as raw byte values |
| `quine` | Prints its own source code |
| `beer` | 99 bottles of beer on the wall |
| `sierpinski` | ASCII Sierpinski triangle fractal |

## Install

```bash
pip install .
```

## About brainf**k

brainf**k is an esoteric programming language with only 8 commands:

| Command | Action |
|---------|--------|
| `+` | Increment current cell |
| `-` | Decrement current cell |
| `>` | Move pointer right |
| `<` | Move pointer left |
| `[` | Jump past matching `]` if cell is 0 |
| `]` | Jump back to matching `[` if cell is non-zero |
| `.` | Output current cell as ASCII |
| `,` | Read input into current cell |

The `#` command is a Masheen extension that records the current position for debugging.

## License

MIT
