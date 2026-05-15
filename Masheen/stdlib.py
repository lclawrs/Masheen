"""Classic Brainfuck programs bundled with Masheen."""

PROGRAMS = {
    'hello': {
        'description': 'Print "Hello, World!"',
        'code': '++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++.',
        'input': [],
        'tape_size': 30,
        'max_steps': 5000,
    },
    'echo': {
        'description': 'Echo input characters until null byte',
        'code': ',[.,]',
        'input': list(b'Masheen!\x00'),
        'tape_size': 10,
        'max_steps': 1000,
    },
    'count': {
        'description': 'Print ten asterisks',
        # '*' = 42 = 6×7; cell[1]=42 via mult loop, cell[2]=counter
        'code': '++++++[>+++++++<-]>>++++++++++[<.>-]',
        'input': [],
        'tape_size': 10,
        'max_steps': 500,
    },
    'alphabet': {
        'description': 'Print the alphabet A–Z',
        # cell[0]=65('A'), cell[1]=26(count), then print+increment until done
        'code': '+' * 65 + '>' + '+' * 26 + '[<.+>-]',
        'input': [],
        'tape_size': 10,
        'max_steps': 500,
    },
    'fibonacci': {
        'description': 'Print first 8 Fibonacci numbers as raw byte values (1,1,2,3,5,8,13,21)',
        # Cells: [counter, a, b, copy_of_a, scratch]
        # Each step: print a; copy a→cell[3]; move b→cell[1] while adding b to cell[3]; move cell[3]→cell[2]
        'code': '++++++++>+>+<<[>.[->>+>+<<<]>>>[-]<<<>[-<+>>+<]>[-<+>]<<<-]',
        'input': [],
        'tape_size': 10,
        'max_steps': 5000,
    },
}


def list_programs():
    """Return a formatted string listing all stdlib programs."""
    lines = ['Available example programs:', '']
    for name, info in PROGRAMS.items():
        lines.append(f'  {name:<12}  {info["description"]}')
    return '\n'.join(lines)


def get_program(name):
    """Return the program dict for the given name, or None if not found."""
    return PROGRAMS.get(name)
