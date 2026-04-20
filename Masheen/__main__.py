import argparse

import Masheen
from Masheen import programs


p = argparse.ArgumentParser(
    description="Masheen — a brainf**k interpreter",
    formatter_class=argparse.RawDescriptionHelpFormatter,
    epilog="Example:\n  python -m Masheen --run hello\n  python -m Masheen --list\n  python -m Masheen myprogram.bf",
)

p.add_argument('file', type=str, nargs='?', default='', help='Path to a .bf file to run')
p.add_argument('--hello', action='store_true', help='Run the classic Hello World program')
p.add_argument('--list', action='store_true', help='List all built-in example programs')
p.add_argument('--run', type=str, metavar='NAME', help='Run a named built-in program (see --list)')

a = p.parse_args()

if a.list:
    print("\n🦾 Masheen built-in programs:\n")
    for prog in programs.list_all():
        print(f"  {prog['name']:<14} {prog['description']}")
        if prog.get('notes'):
            print(f"  {'':14} 💡 {prog['notes']}")
        print()
    print("Run with: python -m Masheen --run <name>\n")
    exit()

if a.run:
    try:
        prog = programs.get(a.run)
    except KeyError as e:
        print(f"Error: {e}")
        exit(1)
    print(f"\n▶ Running '{prog['name']}': {prog['description']}\n")
    m = Masheen.Masheen(prog['code'], dataIn=prog['input'] if prog['input'] else [0], dataN=10000)
    m.maxStep = 1000000
    m.run()
    output = ''.join([chr(mi) for mi in m.outs])
    print(output)
    if prog.get('notes'):
        print(f"\n💡 {prog['notes']}")
    exit()

if a.hello:
    hello = '++++++++[>++++[>++>+++>+++>+<<<<-]>+>+>->>+[<]<-]>>.>---.+++++++..+++.>>.<-.<.+++.------.--------.>>+.>++.'
    m = Masheen.Masheen(hello)
    m.run()
    print(''.join([chr(mi) for mi in m.outs]))
    exit()

if a.file:
    with open(a.file, 'r') as f:
        prog = f.read()
    data = [ord(c) for c in 'a42a \n']
    m = Masheen.Masheen(prog, debuggering=False, dataN=1000, dataIn=data)
    m.maxStep = 500000
    m.run()
    print(m.dataProg)
    print(m.outs)
    print(m.iteration)
    print(''.join([chr(mi) for mi in m.outs]))
else:
    print('Provide filename to run, or try: --list  --run <name>  --hello')
