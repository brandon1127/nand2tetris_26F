'''
N2T VM Translator, Project 8, Parser
stough F26

Parser class and the CommandType constants
follow the API specified in N2T Ch 7 and 8.
'''

from enum import Enum

class CommandType(Enum):
    C_ARITHMETIC = 0
    C_PUSH      = 1
    C_POP       = 2
    C_LABEL     = 3
    C_GOTO      = 4
    C_IF        = 5
    C_FUNCTION  = 6
    C_RETURN    = 7
    C_CALL      = 8
    C_NONE      = 9

arithmetic_all = [ 'add', 'sub', 'neg', 'eq', 'gt', 'lt', 'and', 'or', 'not' ]
arithmetic_comp = [ 'eq', 'gt', 'lt' ]
arithmetic_unary = [ 'neg', 'not' ]
arithmetic_binary = [ 'add', 'sub', 'and', 'or' ]

class Parser(object):
    def __init__(self, inputfile):
        self._inputfile = inputfile
        self._lines = []
        self._preprocessFile()
        self._cur = -1
        self._ctype = CommandType.C_NONE
        self._carg1 = None
        self._carg2 = None

    def hasMoreLines(self):
        return self._cur + 1 < len(self._lines)

    def advance(self) -> None:
        # if there are more lines, then advance and interpret
        if self.hasMoreLines():
            self._cur += 1
            self._interpretLine()

    def curLine(self):
        assert self._cur >= 0, 'Parser error curLine: no current line.\n'
        return self._lines[self._cur]

    def commandType(self):
        assert self._ctype != CommandType.C_NONE, \
            f'Parser Error: no current line at #{self._cur}.\n'
        return self._ctype

    def arg1(self):
        assert self._ctype != CommandType.C_RETURN, \
            f'Parser Error: no arg1 for {self._lines[self._cur]}.\n'
        return self._carg1

    def arg2(self):
        assert self._ctype in [CommandType.C_PUSH, CommandType.C_POP, \
                               CommandType.C_FUNCTION, CommandType.C_CALL], \
                                f'Parser Error: no arg2 for {self._lines[self._cur]}.\n'
        return self._carg2

    def _interpretLine(self) -> None:
        tokens = self._lines[self._cur].split()
        command = tokens[0]
        self._carg1 = None
        self._carg2 = None

        if command in arithmetic_all and len(tokens) == 1:
            self._ctype = CommandType.C_ARITHMETIC
            self._carg1 = command
        elif command in ('push', 'pop') and len(tokens) == 3:
            self._ctype = (CommandType.C_PUSH if command == 'push'
                           else CommandType.C_POP)
            self._carg1 = tokens[1]
            self._carg2 = int(tokens[2])
        elif command in ('label', 'goto', 'if-goto') and len(tokens) == 2:
            types = {'label': CommandType.C_LABEL,
                     'goto': CommandType.C_GOTO,
                     'if-goto': CommandType.C_IF}
            self._ctype = types[command]
            self._carg1 = tokens[1]
        elif command in ('function', 'call') and len(tokens) == 3:
            self._ctype = (CommandType.C_FUNCTION if command == 'function'
                           else CommandType.C_CALL)
            self._carg1 = tokens[1]
            self._carg2 = int(tokens[2])
        elif command == 'return' and len(tokens) == 1:
            self._ctype = CommandType.C_RETURN
        else:
            raise ValueError(f'Unknown or malformed VM command: {self._lines[self._cur]}')

    def _preprocessFile(self) -> None:
        '''
        Preprocess the input file, removing comments and whitespace, and storing
        the lines in self.lines.
        '''
        with open(self._inputfile, 'r') as f:
            for line in f:
                line = line.split('//', 1)[0].strip()
                if line:
                    self._lines.append(line)
