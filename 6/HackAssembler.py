"""
Hack Assembler, without the symbol table. 
Stough, F26

The idea is to use the Parser to parse each relevant line,
and use the Code to translate binary.
"""

from parser import Parser, InstructionType
from code import Code
import os
import sys
from SymbolTable import SymbolTable

def assemble(filename):
    parse = Parser(filename)
    code = Code()
    symbols = SymbolTable()


    print(f'{filename} has {len(parse.lines)} code lines.\n')
    code.makeMaps()
    outlines = []
    #parse.preprocessFile() #added this (already included in init)
    #Parser.__init__() #this isn't necessary??

    ##FIRST PASS: RECORD ROM ADDRESS OF LABELS AND ADD TO SYMBOL TABLE
    ROMaddr = 0
    while parse.hasMoreLines():
        parse.advance()
        if parse.instructionType() == InstructionType.L_INSTRUCTION:
            symbol = parse.symbol()
            if not symbols.contains(symbol):
                symbols.addEntry(symbol, ROMaddr)
        else:
            ROMaddr += 1

    #Reset for second pass
    nextsym = 16
    parse.reset()
    while parse.hasMoreLines():
        parse.advance()
        #Handle A Type Instructions
        if parse.instructionType() == InstructionType.A_INSTRUCTION:
            symbol = str(parse.symbol())
            if not symbols.contains(symbol):
                symbols.addEntry(symbol, nextsym)
                nextsym += 1
            if symbols.contains(symbol):
                curaddress = int(symbols.GetAddress(symbol))
            if symbol.isdigit():
                curaddress = int(symbol)
            temp = str(0) + f"{curaddress:015b}"
            outlines.append(temp)
        #Handle C Type Instructions
        if parse.instructionType() == InstructionType.C_INSTRUCTION:
            temp = "111" + code.comp(parse.comp()) + code.dest(parse.dest()) + code.jump(parse.jump())
            # if parse.dest() == None:
            #     dest = str(000)
            # if parse.dest() != None:
            #     tempdest = parse.dest()
            #     dest = code.dest(''.join(sorted(tempdest)))
            # if parse.jump() == None:
            #     jmp = str(000)
            # if parse.jump() != None: 
            #     jmp = code.jump(parse.jump())
            # if parse.comp() == None:
            #     comp = str(0000000)
            # if parse.comp() != None:
            #     comp = code.comp(parse.comp())
            # temp = f"{str(dest)}{str(comp)}{str(jmp)}"
            outlines.append(temp)

    basename, ext = os.path.splitext(filename)
    outfilename = basename + '.hack'
    with open(outfilename, 'w') as outfile:
        for line in outlines:
            outfile.write(line + '\n')
    print(f'Wrote {len(outlines)} lines to {outfilename}.\n')

if __name__ == '__main__':
    assemble(sys.argv[1])