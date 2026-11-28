#!/usr/bin/env python3
"""Generates Box.asm for your K.   python make_box.py 41"""
import sys
K = int(sys.argv[1])
ROWS = 20
WORDS = (K % 4) + 1            # width = 16 * WORDS pixels
START = 16384 + 32 * K         # first word of row K

asm = f"""// Box.asm  --  K = {K}
// Box starts at row {K}, {ROWS} rows tall, {16*WORDS} pixels ({WORDS} word(s)) wide.
// First word of box = SCREEN + 32*{K} = {START}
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
    @{START}
    D=A
    @ptr            // ptr = first word of current row
    M=D
    @{ROWS}
    D=A
    @rows           // rows left to draw
    M=D
(ROW)
    @{WORDS}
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
"""
open("Box.asm", "w").write(asm)
print(f"Box.asm written: K={K} start={START} words={WORDS}")
