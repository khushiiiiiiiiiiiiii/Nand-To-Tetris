
@10
D=A
@5
D=D-A

@GREATER
D;JGT

@LESS
0;JMP

(GREATER)
@100
D=A
@R0
M=D
@END
0;JMP

(LESS)
@200
D=A
@R0
M=D

(END)
@END
0;JMP