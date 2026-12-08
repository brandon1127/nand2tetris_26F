'''
N2T VM Translator, Project 8, CodeWriter class
stough F26

Example processes in a comment at the bottom. Some of these
ops are going to lead to a lot of assembly instructions.

Notes:
    - Following the API specified in N2T Ch 7 and 8
'''

import os
from vm_parser import (CommandType,
                        arithmetic_all,
                        arithmetic_comp,
                        arithmetic_binary,
                        arithmetic_unary)

# Would be a good idea to put together some standard snippets of code that are used over and over again.
# I'm thinking:
# push_d, pop_d: either take D and push it to the stack, or pop the stack into D.
# deref_push, deref_pop: take a segment and index, compute the address, then push or pop to that address.
#                       this is one is for local, argument, this, that. Those are ones where you do addr
#                       arithmetic.
# direct push and pop, for pointer and temp
standard_pushd = '@SP\nA=M\nM=D\n@SP\nM=M+1\n' # done in class but there's a more efficient version.

standard_popd = '@SP\nAM=M-1\nD=M\n'


class CodeWriter(object):
    '''
    I put a bunch of dictionaries here to simplify some processing.
    python has string-formatting capabilities, see my video. For example
    s = '@{}\nD=M\nA=M...{}...'
    s.format('LCL', index)
    '''

    '''
    comparison ops are harder. They involve making a computation on
    x and y, optimistically assuming true (M=-1), then skipping ahead 
    if it was true, or else setting the value to false and falling through.
    The skip ahead has to be unique in the code, so we must keep track. 
    I'll keep that in the init, since it changes versus these others that
    are read only.
    I made a comp_boiler kind of static string that could be used for any
    of the logic ops, which require executing a comparison in assembly, 
    really hard to think about
    s = 'some string {} but also {{}}'
    s.format('first') -> s is now 'some string first but also {}'
    s.format('second') -> s is now 'some string first but also second'
    '''

    def __init__(self, outfile=None):
        if outfile is None:
            outfile = './Garbage.asm'
            print(f'CodeWriter: default outfile {outfile}.')
        self._outfile = outfile
        with open(self._outfile, 'w') as f:
            f.write(f'// CodeWriter Hack assembly output file {outfile}\n\n')
        # You'll have to keep track of comparison counts for the logic ops lt, gt, eq
        self.comp_counts = {
            'lt': 0,
            'eq': 0,
            'gt': 0
        }
        self.call_count = 0
        self.function_name = None
        self.static_count = 0
        self.static_name = self.extract_static_name(self._outfile)

    def _write(self, assembly):
        with open(self._outfile, 'a') as f:
            f.write(assembly)

    def writeArithmetic(self, command: str):
        assert command in arithmetic_all, f'Unknown arithmetic command: {command}'
        binary = {'add': 'M=D+M', 'sub': 'M=M-D',
                  'and': 'M=D&M', 'or': 'M=D|M'}
        unary = {'neg': 'M=-M', 'not': 'M=!M'}
        if command in arithmetic_binary:
            self._write(self.gettwo() + binary[command] + '\n')
        elif command in arithmetic_unary:
            self._write(self.getone() + unary[command] + '\n')
        else:
            self._write(self._comparison(command))

    def _comparison(self, command):
        # x is the older operand, y is the top operand.
        # For signed lt/gt, check opposite signs before subtracting:
        # subtraction can overflow when x and y have different signs.
        number = self.comp_counts[command]
        self.comp_counts[command] += 1
        prefix = f'__VM_CMP_{command}_{number}'
        true = prefix + '$TRUE'
        false = prefix + '$FALSE'
        end = prefix + '$END'
        jump = {'eq': 'JEQ', 'gt': 'JGT', 'lt': 'JLT'}[command]
        code = self.gettwo()
        if command == 'eq':
            code += f'D=M-D\n@{true}\nD;{jump}\n@{false}\n0;JMP\n'
        else:
            xnegative = prefix + '$XNEG'
            same = prefix + '$SAME'
            xpos_yneg = true if command == 'gt' else false
            xneg_ypos = true if command == 'lt' else false
            # Save y in R13; x is still at RAM[SP-1].
            code += '@R13\nM=D\n@SP\nA=M-1\nD=M\n'
            code += f'@{xnegative}\nD;JLT\n'
            code += f'@R13\nD=M\n@{xpos_yneg}\nD;JLT\n@{same}\n0;JMP\n'
            code += f'({xnegative})\n@R13\nD=M\n@{xneg_ypos}\nD;JGE\n'
            code += f'({same})\n@R13\nD=M\n@SP\nA=M-1\nD=M-D\n'
            code += f'@{true}\nD;{jump}\n@{false}\n0;JMP\n'
        code += f'({true})\n@SP\nA=M-1\nM=-1\n@{end}\n0;JMP\n'
        code += f'({false})\n@SP\nA=M-1\nM=0\n({end})\n'
        return code

    def writePushPop(self, command: CommandType, segment: str, index: int):
        assert command in (CommandType.C_PUSH, CommandType.C_POP)
        if not 0 <= index <= 32767:
            raise ValueError(f'Invalid index: {index}')
        bases = {'local': 'LCL', 'argument': 'ARG',
                 'this': 'THIS', 'that': 'THAT'}
        if segment == 'constant':
            if command != CommandType.C_PUSH:
                raise ValueError('Cannot pop into constant segment')
            self._write(f'@{index}\nD=A\n' + standard_pushd)
        elif segment in bases:
            base = bases[segment]
            if command == CommandType.C_PUSH:
                self._write(f'@{index}\nD=A\n@{base}\nA=D+M\nD=M\n' + standard_pushd)
            else:
                # Save the destination address before popping the value.
                self._write(f'@{index}\nD=A\n@{base}\nD=D+M\n@R13\nM=D\n'
                            + standard_popd + '@R13\nA=M\nM=D\n')
        elif segment in ('pointer', 'temp'):
            limit = 2 if segment == 'pointer' else 8
            if index >= limit:
                raise ValueError(f'Invalid {segment} index: {index}')
            address = (3 if segment == 'pointer' else 5) + index
            if command == CommandType.C_PUSH:
                self._write(f'@{address}\nD=M\n' + standard_pushd)
            else:
                self._write(standard_popd + f'@{address}\nM=D\n')
        elif segment == 'static':
            self.staticPushPop(command, index)
        else:
            raise ValueError(f'Unknown segment: {segment}')

    def staticPushPop(self, command, index):
        varname = f'{self.static_name}.{index}'
        if command == CommandType.C_PUSH:
            self._write(f'@{varname}\nD=M\n' + standard_pushd)
        else:
            self._write(standard_popd + f'@{varname}\nM=D\n')

    def gettwo(self):
        # Pop y into D, then point A at x (which remains on the stack).
        return standard_popd + 'A=A-1\n'

    def getone(self):
        # Address the top value without changing SP.
        return '@SP\nA=M-1\n'

    def extract_static_name(self, filename):
        base, file = os.path.split(filename)
        name, ext = os.path.splitext(file)
        return name

    def setFileName(self, filename):
        # Static variables and top-level labels belong to the current VM file.
        self.static_name = self.extract_static_name(filename)
        self.function_name = None

    def _scopedLabel(self, label):
        scope = self.function_name or self.static_name
        return f'{scope}${label}'

    def writeLabel(self, label):
        self._write(f'({self._scopedLabel(label)})\n')

    def writeGoto(self, label):
        self._write(f'@{self._scopedLabel(label)}\n0;JMP\n')

    def writeIf(self, label):
        self._write(standard_popd + f'@{self._scopedLabel(label)}\nD;JNE\n')

    def writeFunction(self, functionName, nVars):
        if not 0 <= nVars <= 32767:
            raise ValueError(f'Invalid local variable count: {nVars}')
        self.function_name = functionName
        self._write(f'({functionName})\n')
        # Each local variable is initialized to zero on the stack.
        if nVars:
            self._write('@0\nD=A\n' + standard_pushd * nVars)

    def writeCall(self, functionName, nArgs):
        if not 0 <= nArgs <= 32767:
            raise ValueError(f'Invalid argument count: {nArgs}')
        # Every call site needs its own return label.
        ret = f'__VM_RET_{self.call_count}'
        self.call_count += 1
        code = f'@{ret}\nD=A\n' + standard_pushd
        for segment in ('LCL', 'ARG', 'THIS', 'THAT'):
            code += f'@{segment}\nD=M\n' + standard_pushd
        # ARG = SP - 5 - nArgs; LCL = SP.
        code += f'@SP\nD=M\n@5\nD=D-A\n@{nArgs}\nD=D-A\n@ARG\nM=D\n'
        code += '@SP\nD=M\n@LCL\nM=D\n'
        code += f'@{functionName}\n0;JMP\n({ret})\n'
        self._write(code)

    def writeReturn(self):
        # FRAME = LCL (R13); RET = *(FRAME - 5) (R14).
        code = '@LCL\nD=M\n@R13\nM=D\n@5\nA=D-A\nD=M\n@R14\nM=D\n'
        # *ARG = pop(); SP = ARG + 1.
        code += standard_popd + '@ARG\nA=M\nM=D\n'
        code += '@ARG\nD=M+1\n@SP\nM=D\n'
        # Restore the caller's segment pointers in reverse order.
        for segment in ('THAT', 'THIS', 'ARG', 'LCL'):
            code += f'@R13\nAM=M-1\nD=M\n@{segment}\nM=D\n'
        # Jump to the saved return address.
        code += '@R14\nA=M\n0;JMP\n'
        self._write(code)

    def writeInit(self):
        self.writeComment('Bootstrap: SP = 256; call Sys.init 0')
        self._write('@256\nD=A\n@SP\nM=D\n')
        self.writeCall('Sys.init', 0)
        # If Sys.init returns, stop instead of falling into another function.
        self._write('@__VM_END\n0;JMP\n')

    def close(self):
        # Finish with an infinite loop.
        self._write('(__VM_END)\n@__VM_END\n0;JMP\n')

    def writeComment(self, comment):
        self._write(f'\n//{comment}\n')
