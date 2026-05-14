"""Interactive step-through debugger for Masheen with colorized tape and code display."""

import os
import sys

# ANSI escape codes
_R  = '\033[0m'
_B  = '\033[1m'
_D  = '\033[2m'
_CY = '\033[36m'
_GN = '\033[32m'
_YL = '\033[33m'
_RD = '\033[31m'
_BL = '\033[34m'
_MG = '\033[35m'
_BCY = '\033[96m'
_BGN = '\033[92m'
_BYL = '\033[93m'
_BG_BL  = '\033[44m'
_BG_CY  = '\033[46m'
_BG_GN  = '\033[42m'
_BG_DK  = '\033[40m'
_W  = '\033[37m'

_INSTR_COLOR = {
    '+': _BGN, '-': _RD, '>': _BCY, '<': _CY,
    '[': _BYL, ']': _BYL, '.': _GN, ',': _BL, '#': _MG,
}


def _colorize(ch, highlight=False):
    color = _INSTR_COLOR.get(ch, _W)
    if highlight:
        return f'{_B}{_BG_BL}{color}{ch}{_R}'
    return f'{color}{ch}{_R}'


def _term_width():
    try:
        return os.get_terminal_size().columns
    except OSError:
        return 80


class MasheenDebugger:
    """
    Interactive step-through debugger for a Masheen instance.

    Controls (at the prompt):
      Enter / s   — execute one instruction
      n <N>       — execute N instructions
      r           — run to the next # breakpoint (or end)
      g           — run to completion
      q           — quit
    """

    def __init__(self, masheen_instance):
        self.m = masheen_instance

    # ------------------------------------------------------------------ display

    def _code_window(self, window=50):
        code = self.m.dataCode
        pc   = self.m.pointCode
        n    = len(code)
        if n == 0:
            return '(empty)'

        half  = window // 2
        start = max(0, pc - half)
        end   = min(n, start + window)
        start = max(0, end - window)

        parts = [_colorize(code[i], highlight=(i == pc)) for i in range(start, end)]
        prefix = f'{_D}[+{start}]{_R} ' if start > 0 else '       '
        suffix = f' {_D}[{n - end} more]{_R}' if end < n else ''
        return prefix + ''.join(parts) + suffix

    def _tape_view(self, cells=14):
        tape = self.m.dataProg
        pd   = self.m.pointData
        n    = len(tape)

        half  = cells // 2
        start = max(0, pd - half)
        end   = min(n, start + cells)
        start = max(0, end - cells)

        parts = []
        for i in range(start, end):
            v = tape[i]
            vs = f'{v:3d}'
            if i == pd:
                parts.append(f'{_B}{_BG_CY}{_W}[{vs}]{_R}')
            elif v == 0:
                parts.append(f'{_D}[{vs}]{_R}')
            elif 32 <= v <= 126:
                parts.append(f'{_BGN}[{vs}]{_R}')
            else:
                parts.append(f'{_BYL}[{vs}]{_R}')

        prefix = f'{_D}..{start}..{_R}' if start > 0 else '      '
        suffix = f'{_D}..{n - end}..{_R}' if end < n else ''
        return prefix + ''.join(parts) + suffix

    def _output_str(self, max_len=50):
        if not self.m.outs:
            return f'{_D}(none){_R}'
        chars = []
        for o in self.m.outs:
            if o == ord('\n'):
                chars.append('\\n')
            elif o == ord('\t'):
                chars.append('\\t')
            elif 32 <= o <= 126:
                chars.append(chr(o))
            else:
                chars.append(f'\\x{o:02x}')
        s = ''.join(chars)
        if len(s) > max_len:
            s = '…' + s[-max_len:]
        return f'{_BGN}"{s}"{_R}'

    def display(self):
        m  = self.m
        w  = min(_term_width(), 76)
        div = f'{_B}{_CY}{"─" * w}{_R}'

        done = m.pointCode >= len(m.dataCode)
        if done:
            cur_instr = 'EOF'
            cur_val   = m.dataProg[m.pointData]
        else:
            cur_instr = m.dataCode[m.pointCode]
            cur_val   = m.dataProg[m.pointData]

        cur_char = (chr(cur_val) if 32 <= cur_val <= 126 else f'\\x{cur_val:02x}')
        status   = f'{_BGN}DONE{_R}' if done else f'{_BYL}{_colorize(cur_instr)}{_R}'

        print(div)
        print(
            f'  {_B}Masheen Debugger{_R}'
            f'   step {_BYL}{m.iteration}{_R}'
            f'   PC {_BCY}{m.pointCode}{_R}'
            f'   cell[{_BCY}{m.pointData}{_R}]={_BGN}{cur_val}{_R}'
            f' ({_BGN}\'{cur_char}\'{_R})'
            f'   instr {status}'
        )
        print(div)
        print(f'  code  {self._code_window()}')
        print(f'  tape  {self._tape_view()}')
        print(f'  out   {self._output_str()}')
        print(div)
        if done:
            print(f'  {_BGN}Program complete.{_R}  Press {_B}[q]{_R} or Enter to exit.')
        else:
            print(
                f'  {_B}[Enter]{_R}/s step  '
                f'{_B}n <N>{_R} run N  '
                f'{_B}r{_R} run to #  '
                f'{_B}g{_R} run to end  '
                f'{_B}q{_R} quit'
            )

    # ------------------------------------------------------------------ REPL

    def run_interactive(self):
        try:
            while True:
                print('\033[2J\033[H', end='')   # clear screen
                self.display()

                done = self.m.pointCode >= len(self.m.dataCode)
                try:
                    raw = input('  > ').strip()
                except EOFError:
                    break

                cmd = raw.lower()

                if cmd in ('q', 'quit'):
                    break
                elif done:
                    break
                elif cmd in ('', 's', 'step'):
                    self.m.step()
                elif cmd.startswith('n '):
                    try:
                        n = int(cmd[2:].strip())
                        if n > 0:
                            self.m.run(steps=n)
                    except ValueError:
                        pass
                elif cmd == 'r':
                    # advance to the next # breakpoint, consuming it
                    while self.m.pointCode < len(self.m.dataCode):
                        cur = self.m.dataCode[self.m.pointCode]
                        self.m.step()
                        if cur == '#':
                            break
                elif cmd == 'g':
                    original_max = self.m.maxStep
                    self.m.maxStep = max(self.m.maxStep, self.m.iteration + 10_000_000)
                    self.m.run()
                    self.m.maxStep = original_max
        except KeyboardInterrupt:
            print(f'\n{_YL}Interrupted.{_R}')

        # Final display after quit / completion
        print('\033[2J\033[H', end='')
        self.display()
        print()


def debug(prog, **kwargs):
    """Convenience wrapper: create a Masheen, attach a debugger, run interactively."""
    from .Masheen import Masheen
    m = Masheen(prog, **kwargs)
    d = MasheenDebugger(m)
    d.run_interactive()
    return m
