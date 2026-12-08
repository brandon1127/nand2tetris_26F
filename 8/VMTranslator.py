'''
N2T Project 8 Virtual Machine 2, VM Translator
Based on the stough F26 Project 7 starter structure.

The VM Translator takes .vm code and translates it into Hack assembly.
Project 8 adds branching, functions, calls, returns, and multiple files.
'''

from vm_codewriter import CodeWriter
from vm_parser import (CommandType,
                       Parser)
from pathlib import Path
import argparse


def vm_translate(inputfile, bootstrap=None):
    path = Path(inputfile).resolve()
    if path.is_dir():
        inputfiles = sorted(path.glob('*.vm'))
        outputfile = path / (path.name + '.asm')
    elif path.is_file() and path.suffix == '.vm':
        inputfiles = [path]
        outputfile = path.with_suffix('.asm')
    else:
        raise ValueError(f'Expected a VM file or directory: {inputfile}')
    if not inputfiles:
        raise ValueError(f'No VM files in {inputfile}')

    # Automatically bootstrap complete programs that define Sys.init.
    # Standalone tests without Sys.init initialize SP using their test scripts.
    if bootstrap is None:
        bootstrap = False
        for filename in inputfiles:
            with open(filename, 'r') as f:
                for line in f:
                    tokens = line.split('//', 1)[0].split()
                    if len(tokens) == 3 and tokens[:2] == ['function', 'Sys.init']:
                        bootstrap = True
                        break
            if bootstrap:
                break

    coder = CodeWriter(str(outputfile))
    if bootstrap:
        coder.writeInit()

    for filename in inputfiles:
        parser = Parser(inputfile=filename)
        coder.setFileName(str(filename))

        while parser.hasMoreLines():
            parser.advance()
            coder.writeComment(parser.curLine())
            command = parser.commandType()

            if command == CommandType.C_ARITHMETIC:
                coder.writeArithmetic(parser.arg1())
            elif command in (CommandType.C_PUSH, CommandType.C_POP):
                coder.writePushPop(command, parser.arg1(), parser.arg2())
            elif command == CommandType.C_LABEL:
                coder.writeLabel(parser.arg1())
            elif command == CommandType.C_GOTO:
                coder.writeGoto(parser.arg1())
            elif command == CommandType.C_IF:
                coder.writeIf(parser.arg1())
            elif command == CommandType.C_FUNCTION:
                coder.writeFunction(parser.arg1(), parser.arg2())
            elif command == CommandType.C_CALL:
                coder.writeCall(parser.arg1(), parser.arg2())
            elif command == CommandType.C_RETURN:
                coder.writeReturn()

    coder.close()
    coder.writeComment('VMTranslator: finished translation.')
    return str(outputfile)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description='Translate VM code to Hack assembly.')
    cli.add_argument('inputfile', nargs='?', default='.')
    flags = cli.add_mutually_exclusive_group()
    flags.add_argument('--bootstrap', dest='bootstrap', action='store_true')
    flags.add_argument('--no-bootstrap', dest='bootstrap', action='store_false')
    cli.set_defaults(bootstrap=None)
    args = cli.parse_args()
    vm_translate(args.inputfile, bootstrap=args.bootstrap)
