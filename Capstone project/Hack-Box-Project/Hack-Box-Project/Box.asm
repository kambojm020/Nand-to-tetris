// Box.asm  --  K = 41
// Box starts at row 41, 20 rows tall, 32 pixels (2 word(s)) wide.
// First word of box = SCREEN + 32*41 = 17696
// Key pressed -> black (-1), no key -> white (0).

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE           // any key (non-zero) -> black
    @color
    M=0             // no key -> white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1
(DRAW)
    @17696
    D=A
    @ptr            // ptr = first word of current row
    M=D
    @20
    D=A
    @rows           // rows left to draw
    M=D
(ROW)
    @2
    D=A
    @cols           // words left in this row
    M=D
    @ptr
    D=M
    @cur            // cur = address being written
    M=D
(COL)
    @color
    D=M
    @cur
    A=M
    M=D             // RAM[cur] = color
    @cur
    M=M+1
    @cols
    MD=M-1
    @COL
    D;JGT
    @32
    D=A
    @ptr
    M=D+M           // next row: ptr += 32
    @rows
    MD=M-1
    @ROW
    D;JGT
    @LOOP
    0;JMP
