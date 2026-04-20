"""
programs.py — A curated library of brainf**k programs for the Masheen.

Each entry is a dict with:
  name        — short identifier (used with --run)
  description — what it does
  code        — the brainf**k source
  input       — list of ints to pre-load into the input tape (optional)
  notes       — fun facts or attribution (optional)
"""

PROGRAMS = [
    {
        "name": "hello",
        "description": "Prints 'Hello World!'",
        "code": (
            "++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]"
            ">>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++."
        ),
        "input": [],
        "notes": "The classic. Every brainf**k journey starts here.",
    },
    {
        "name": "cat",
        "description": "Echoes input back (cat program)",
        "code": ",[.,]",
        "input": [ord(c) for c in "Masheen!\n"],
        "notes": "The simplest useful program. Reads input, writes it back.",
    },
    {
        "name": "rot13",
        "description": "ROT13 cipher on the input string",
        "code": (
            "-,+[-[>>++++[>++++++++<-]<+<-[>+>[->]<<[->]>[-<+>]>+<<+"
            "[<]<-]]>>>[->>[<+++>-]<<]<<[-[-[-[>>:[[-[<+<+>>-]<[->+<]"
            ">]]]]]]]<[-<+>]<<]>]"
        ),
        "input": [ord(c) for c in "Hello, Masheen!\n" + chr(0)],
        "notes": (
            "ROT13 is its own inverse — run it twice and you get the original back. "
            "Famously tricky to implement in brainf**k."
        ),
    },
    {
        "name": "fibonacci",
        "description": "Prints Fibonacci numbers as raw byte values (first ~12 terms)",
        "code": (
            ">++++++++++>+>+["
            "[+++++[>++++++++<-]>.<++++++[>--------<-]+<<<]>.>>[[-]<[>+<-]>>[<<+>+>-]<[>+<-[>+<-[>+<-[>+<-[>+<-[>+<-"
            "[>+<-[>+<-[>+<-[>[-]>+>+<<<-[>+<-]]]]]]]]]]]+>>>]<<<]"
        ),
        "input": [],
        "notes": "Outputs raw byte values — pipe through ord() to read them.",
    },
    {
        "name": "quine",
        "description": "A quine — prints its own source code",
        "code": (
            "->+>+++>>+>++>+>+++>>+>++>>>+>+>+>++>+>>>>+++>+>>++>+>+++>>+>++>++>+>>+++++>+>+++>>+>++>+>+++>>>+>>++>+>>>>+++"
            ">>+>>++>++>+>>++++++>+>+++>>+>++>+>>>>+++>+>>++++>+>+++>>+>++>++>>>>++>+>+++>>+>++>+>+++>>>+>>++>>>>+++++>>+>>"
            "++>++>+>>++++++>>>>+++>>+>>++>++>+>>+++++++>+>+++>>+>++>+>>>>+++>+>>+++++>+>+++>>+>++>++>+>>+++++>+>+++>>+>++"
            ">+>+++>>>>>>>+++>+>+++++>>+>+++>>>+>>>>>+++>>+>>++>++>+>>++++++>>>>+++>>+>>+++++>++>+>>+++++++>+>+++>>+>++>+>++"
            ">>+>+++>>>+>>>>>+++>>+>>++>++>>>>+++++>>+>>++>++>+>>+++++++>>>>+++>>+>>++>+>+++>>+>++>++>+>>++++++>+>>>>+++++>"
            ">+>>++>++>+>>+++++++>+>+++>>+>++>+>++>>>+>>>>>+++>>>>>+++++>>+>>++>++>+>>++++++++[<]>["
            "[-]>[-]<<<<<<[>+++>+>++>++>+>+>++[<]>-]>->+>->>+>->->-[>]<[.<<]>[>[.>]<[<<]>[>]<-[<]>]"
        ),
        "input": [],
        "notes": "A program that prints itself. One of the holy grails of esolang programming.",
    },
    {
        "name": "beer",
        "description": "99 bottles of beer on the wall",
        "code": (
            ">+++++++++[<+++++++++++>-]<[>[-]>[-]<<[>+>+<<-]>>[<<+>>-]>>>"
            "[-]<<<[>+>+>+<<<-]>>>[<<<+>>>-]<<<[[>+>+<<-]>>[<<+>>-]>-]>>"
            "+<<<<[>+++++++++++>+><<-]>[<[>++++++<-]>[<+>-]>>+<]>-<<<+++"
            "++++++++[>++++++<-]>.[>+<-]>-[-[<+++++++++++++>-]<.>>-<-<]>>"
            ">+<<<<[>>>>++++++++++<<<<-]>[-]>[-]>[-]>>[<<<<+>>>>-]>>[<<<<<"
            "+>>>>>-]<<<<<+<<[>>+>+<<<-]>>>[<<<+>>>-]+<[>[<-<->>[-]]<[->>"
            "+<]<]>[<<+<+>>>-]<<<[>>>+<<<-]>>>[>+<<<<[>+>+<<-]>>[<<+>>-]>"
            ">>-]<<[-]<[-]<<++++++++++++[>>++++++<<-]>>[>>.<<-]>>>[>+<-]<"
            "<<<[>>>>+<<<<-]>+<[>[<+<+>>-]<<[>>+<<-]>-]<[->+<]>[-<<<[>+>+"
            "<<-]>>[<<+>>-]>>>[-]<<<]<++[>+<-]>[>+<-]+<<<<+++++[>>++++++++"
            "+>+<<<-]>>>>[<<<<+>>>>-]<<<[>+++++++++++>+><<-]>[<[>++++++<-]>"
            "[<+>-]>>+<]>-<<<+++++++++++++[>++++++<-]>.<<<[-]"
        ),
        "input": [],
        "notes": "The classic drinking song, in brainf**k. Generates all 99 verses.",
    },
    {
        "name": "sierpinski",
        "description": "Draws a Sierpinski triangle using ASCII art",
        "code": (
            "++++++++[>+>++++<<-]>++>>+<[-[>>+<<-]+>>]>+[-<<<["
            "->[+[-]+>++>>>-<<]<[<]>>++++++[<<+++++>>-]+<<++.[-]>>"
            "]>[>>]>+]"
        ),
        "input": [],
        "notes": (
            "Outputs a Sierpinski triangle — a fractal built entirely from XOR-ing row numbers. "
            "Pure math meets pure chaos."
        ),
    },
]

# Index by name for fast lookup
_INDEX = {p["name"]: p for p in PROGRAMS}


def get(name: str) -> dict:
    """Return a program dict by name, or raise KeyError."""
    if name not in _INDEX:
        available = ", ".join(sorted(_INDEX.keys()))
        raise KeyError(f"Unknown program '{name}'. Available: {available}")
    return _INDEX[name]


def list_all() -> list:
    """Return all program dicts."""
    return PROGRAMS
