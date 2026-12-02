// Student Roll No: 2501730344 | K = 44

(MAIN_LOOP)
    @KBD
    D=M
    @SET_WHITE
    D;JEQ           

    @0
    D=A-1           
    @color
    M=D
    @CALC_START
    0;JMP

(SET_WHITE)
    @color
    M=0            
(CALC_START)
    // Calculate starting address: SCREEN + 32 * 44
    @SCREEN
    D=A
    @row_addr
    M=D             

    @44             
    D=A
    @row_offset
    M=D

(OFFSET_LOOP)
    @row_offset
    D=M
    @START_DRAW
    D;JEQ

    @32
    D=A
    @row_addr
    M=M+D           
    @row_offset
    M=M-1
    @OFFSET_LOOP
    0;JMP

(START_DRAW)
    @20             
    D=A
    @rows_left
    M=D

(ROW_LOOP)
    @rows_left
    D=M
    @MAIN_LOOP
    D;JEQ           

    @row_addr
    D=M
    @word_addr
    M=D             

    @1              
    D=A
    @words_left
    M=D

(WORD_LOOP)
    @words_left
    D=M
    @NEXT_ROW
    D;JEQ


    @color
    D=M
    @word_addr
    A=M
    M=D

    @word_addr
    M=M+1
    @words_left
    M=M-1
    @WORD_LOOP
    0;JMP

(NEXT_ROW)
    
    @32
    D=A
    @row_addr
    M=M+D

    @rows_left
    M=M-1
    @ROW_LOOP
    0;JMP