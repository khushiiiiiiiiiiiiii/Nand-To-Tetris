
@10
D=A
@5
D=D+A
@R0
M=D

@10
D=A
@5
D=D-A
@R1
M=D


@4
D=A
@R2
M=D

@3
D=A
@R3
M=D

@0
D=A
@R4
M=D

(LOOP)
@R3
D=M
@END
D;JEQ

@R2
D=M
@R4
M=D+M

@R3
M=M-1
@LOOP
0;JMP

(END)
@END
0;JMP