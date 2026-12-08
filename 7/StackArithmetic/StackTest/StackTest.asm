// CodeWriter Hack assembly output file StackArithmetic/StackTest/StackTest.asm


//push constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1

//eq
@SP
AM=M-1
D=M
A=A-1
D=M-D
@__VM_CMP_eq_0$TRUE
D;JEQ
@__VM_CMP_eq_0$FALSE
0;JMP
(__VM_CMP_eq_0$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_eq_0$END
0;JMP
(__VM_CMP_eq_0$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_eq_0$END)

//push constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 16
@16
D=A
@SP
A=M
M=D
@SP
M=M+1

//eq
@SP
AM=M-1
D=M
A=A-1
D=M-D
@__VM_CMP_eq_1$TRUE
D;JEQ
@__VM_CMP_eq_1$FALSE
0;JMP
(__VM_CMP_eq_1$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_eq_1$END
0;JMP
(__VM_CMP_eq_1$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_eq_1$END)

//push constant 16
@16
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 17
@17
D=A
@SP
A=M
M=D
@SP
M=M+1

//eq
@SP
AM=M-1
D=M
A=A-1
D=M-D
@__VM_CMP_eq_2$TRUE
D;JEQ
@__VM_CMP_eq_2$FALSE
0;JMP
(__VM_CMP_eq_2$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_eq_2$END
0;JMP
(__VM_CMP_eq_2$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_eq_2$END)

//push constant 892
@892
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1

//lt
@SP
AM=M-1
D=M
A=A-1
@R13
M=D
@SP
A=M-1
D=M
@__VM_CMP_lt_0$XNEG
D;JLT
@R13
D=M
@__VM_CMP_lt_0$FALSE
D;JLT
@__VM_CMP_lt_0$SAME
0;JMP
(__VM_CMP_lt_0$XNEG)
@R13
D=M
@__VM_CMP_lt_0$TRUE
D;JGE
(__VM_CMP_lt_0$SAME)
@R13
D=M
@SP
A=M-1
D=M-D
@__VM_CMP_lt_0$TRUE
D;JLT
@__VM_CMP_lt_0$FALSE
0;JMP
(__VM_CMP_lt_0$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_lt_0$END
0;JMP
(__VM_CMP_lt_0$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_lt_0$END)

//push constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 892
@892
D=A
@SP
A=M
M=D
@SP
M=M+1

//lt
@SP
AM=M-1
D=M
A=A-1
@R13
M=D
@SP
A=M-1
D=M
@__VM_CMP_lt_1$XNEG
D;JLT
@R13
D=M
@__VM_CMP_lt_1$FALSE
D;JLT
@__VM_CMP_lt_1$SAME
0;JMP
(__VM_CMP_lt_1$XNEG)
@R13
D=M
@__VM_CMP_lt_1$TRUE
D;JGE
(__VM_CMP_lt_1$SAME)
@R13
D=M
@SP
A=M-1
D=M-D
@__VM_CMP_lt_1$TRUE
D;JLT
@__VM_CMP_lt_1$FALSE
0;JMP
(__VM_CMP_lt_1$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_lt_1$END
0;JMP
(__VM_CMP_lt_1$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_lt_1$END)

//push constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 891
@891
D=A
@SP
A=M
M=D
@SP
M=M+1

//lt
@SP
AM=M-1
D=M
A=A-1
@R13
M=D
@SP
A=M-1
D=M
@__VM_CMP_lt_2$XNEG
D;JLT
@R13
D=M
@__VM_CMP_lt_2$FALSE
D;JLT
@__VM_CMP_lt_2$SAME
0;JMP
(__VM_CMP_lt_2$XNEG)
@R13
D=M
@__VM_CMP_lt_2$TRUE
D;JGE
(__VM_CMP_lt_2$SAME)
@R13
D=M
@SP
A=M-1
D=M-D
@__VM_CMP_lt_2$TRUE
D;JLT
@__VM_CMP_lt_2$FALSE
0;JMP
(__VM_CMP_lt_2$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_lt_2$END
0;JMP
(__VM_CMP_lt_2$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_lt_2$END)

//push constant 32767
@32767
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1

//gt
@SP
AM=M-1
D=M
A=A-1
@R13
M=D
@SP
A=M-1
D=M
@__VM_CMP_gt_0$XNEG
D;JLT
@R13
D=M
@__VM_CMP_gt_0$TRUE
D;JLT
@__VM_CMP_gt_0$SAME
0;JMP
(__VM_CMP_gt_0$XNEG)
@R13
D=M
@__VM_CMP_gt_0$FALSE
D;JGE
(__VM_CMP_gt_0$SAME)
@R13
D=M
@SP
A=M-1
D=M-D
@__VM_CMP_gt_0$TRUE
D;JGT
@__VM_CMP_gt_0$FALSE
0;JMP
(__VM_CMP_gt_0$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_gt_0$END
0;JMP
(__VM_CMP_gt_0$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_gt_0$END)

//push constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 32767
@32767
D=A
@SP
A=M
M=D
@SP
M=M+1

//gt
@SP
AM=M-1
D=M
A=A-1
@R13
M=D
@SP
A=M-1
D=M
@__VM_CMP_gt_1$XNEG
D;JLT
@R13
D=M
@__VM_CMP_gt_1$TRUE
D;JLT
@__VM_CMP_gt_1$SAME
0;JMP
(__VM_CMP_gt_1$XNEG)
@R13
D=M
@__VM_CMP_gt_1$FALSE
D;JGE
(__VM_CMP_gt_1$SAME)
@R13
D=M
@SP
A=M-1
D=M-D
@__VM_CMP_gt_1$TRUE
D;JGT
@__VM_CMP_gt_1$FALSE
0;JMP
(__VM_CMP_gt_1$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_gt_1$END
0;JMP
(__VM_CMP_gt_1$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_gt_1$END)

//push constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 32766
@32766
D=A
@SP
A=M
M=D
@SP
M=M+1

//gt
@SP
AM=M-1
D=M
A=A-1
@R13
M=D
@SP
A=M-1
D=M
@__VM_CMP_gt_2$XNEG
D;JLT
@R13
D=M
@__VM_CMP_gt_2$TRUE
D;JLT
@__VM_CMP_gt_2$SAME
0;JMP
(__VM_CMP_gt_2$XNEG)
@R13
D=M
@__VM_CMP_gt_2$FALSE
D;JGE
(__VM_CMP_gt_2$SAME)
@R13
D=M
@SP
A=M-1
D=M-D
@__VM_CMP_gt_2$TRUE
D;JGT
@__VM_CMP_gt_2$FALSE
0;JMP
(__VM_CMP_gt_2$TRUE)
@SP
A=M-1
M=-1
@__VM_CMP_gt_2$END
0;JMP
(__VM_CMP_gt_2$FALSE)
@SP
A=M-1
M=0
(__VM_CMP_gt_2$END)

//push constant 57
@57
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 31
@31
D=A
@SP
A=M
M=D
@SP
M=M+1

//push constant 53
@53
D=A
@SP
A=M
M=D
@SP
M=M+1

//add
@SP
AM=M-1
D=M
A=A-1
M=D+M

//push constant 112
@112
D=A
@SP
A=M
M=D
@SP
M=M+1

//sub
@SP
AM=M-1
D=M
A=A-1
M=M-D

//neg
@SP
A=M-1
M=-M

//and
@SP
AM=M-1
D=M
A=A-1
M=D&M

//push constant 82
@82
D=A
@SP
A=M
M=D
@SP
M=M+1

//or
@SP
AM=M-1
D=M
A=A-1
M=D|M

//not
@SP
A=M-1
M=!M
(__VM_END)
@__VM_END
0;JMP

//VMTranslator: finished translation.
