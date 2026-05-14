import argparse
import sys

import Masheen
from Masheen.stdlib import PROGRAMS, list_programs, get_program
from Masheen.debugger import MasheenDebugger

p = argparse.ArgumentParser(
    description='Masheen — a Brainfuck interpreter.',
    formatter_class=argparse.RawDescriptionHelpFormatter,
    epilog='Examples:\n'
           '  python -m Masheen --example hello\n'
           '  python -m Masheen --example hello --debug\n'
           '  python -m Masheen myprogram.bf --debug',
)

p.add_argument('file', nargs='?', default='', help='BF source file to run')
p.add_argument('--hello', action='store_true', help='Run the built-in Hello World program')
p.add_argument('--debug', action='store_true', help='Launch the interactive step-through debugger')
p.add_argument('--example', metavar='NAME', help='Run a stdlib example (see --list-examples)')
p.add_argument('--list-examples', action='store_true', help='List available stdlib example programs')

a = p.parse_args()

if a.list_examples:
    print(list_programs())
    sys.exit(0)

if a.hello:
    hello = '++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++.'
    m = Masheen.Masheen(hello, dataN=30)
    if a.debug:
        MasheenDebugger(m).run_interactive()
    else:
        m.run()
        print(''.join([chr(mi) for mi in m.outs]))
    sys.exit(0)

if a.example:
    prog = get_program(a.example)
    if prog is None:
        print(f'Unknown example: {a.example!r}')
        print(list_programs())
        sys.exit(1)
    m = Masheen.Masheen(
        prog['code'],
        dataIn=prog['input'] if prog['input'] else [0],
        dataN=prog.get('tape_size', 30),
    )
    m.maxStep = prog.get('max_steps', m.maxStep)
    if a.debug:
        MasheenDebugger(m).run_interactive()
    else:
        m.run()
        output = ''.join(chr(o) for o in m.outs)
        print(output, end='' if output.endswith('\n') else '\n')
    sys.exit(0)

if a.file:
    with open(a.file, 'r') as f:
        prog = f.read()
    data = [ord(c) for c in 'a42a \n']
    m = Masheen.Masheen(prog, debuggering=False, dataN=1000, dataIn=data)
    m.maxStep = 500000
    if a.debug:
        MasheenDebugger(m).run_interactive()
    else:
        m.run()
        print(m.dataProg)
        print(m.outs)
        print(m.iteration)
        print(''.join([chr(mi) for mi in m.outs]))
else:
    p.print_help()
