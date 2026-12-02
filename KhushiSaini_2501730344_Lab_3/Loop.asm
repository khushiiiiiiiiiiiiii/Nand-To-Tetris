
@5
D=A
@R1
M=D

@0
D=A
@R0
M=D

(LOOP)
@R1
D=M
@END
D;JEQ

@R1
D=M
@R0
M=D+M

@R1
M=M-1

@LOOP
0;JMP

(END)
@END
0;JMP