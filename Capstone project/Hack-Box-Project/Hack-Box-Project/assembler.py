#!/usr/bin/env python3
"""Hack assembler (two-pass).  Usage: python assembler.py Prog.asm [--k 41]

--k N : your K. Turns on only the extra feature for K mod 3
        0 -> write symbols.txt      1 -> clear error messages with line numbers
        2 -> warn on duplicate labels
Without --k all three features are on.
"""
import re
import sys

PREDEF = {"SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
          "SCREEN": 16384, "KBD": 24576}
PREDEF.update({f"R{i}": i for i in range(16)})

COMP = {  # a-bit + c1..c6
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "!D": "0001101", "!A": "0110001",
    "-D": "0001111", "-A": "0110011", "D+1": "0011111", "A+1": "0110111",
    "D-1": "0001110", "A-1": "0110010", "D+A": "0000010", "D-A": "0010011",
    "A-D": "0000111", "D&A": "0000000", "D|A": "0010101",
    "M": "1110000", "!M": "1110001", "-M": "1110011", "M+1": "1110111",
    "M-1": "1110010", "D+M": "1000010", "D-M": "1010011", "M-D": "1000111",
    "D&M": "1000000", "D|M": "1010101",
    # commuted spellings
    "A+D": "0000010", "M+D": "1000010", "A&D": "0000000", "M&D": "1000000",
    "A|D": "0010101", "M|D": "1010101",
}
JUMP = {"": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
        "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111"}
NAME = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


def clean(line):
    """Remove comment and ALL whitespace."""
    return "".join(line.split("//")[0].split())


def dest_bits(d):
    if d == "":
        return "000"
    if any(c not in "ADM" for c in d) or len(set(d)) != len(d):
        return None
    return f"{'A' in d:d}{'D' in d:d}{'M' in d:d}"


def first_pass(src, errors, warnings, warn_dup):
    """Collect labels; return list of (line_no, instruction) and symbol table."""
    symbols = dict(PREDEF)
    label_line = {}
    instrs = []
    pc = 0
    for n, raw in enumerate(src, 1):
        t = clean(raw)
        if not t:
            continue
        if t[0] == "(":
            name = t[1:-1]
            if not t.endswith(")") or not NAME.match(name):
                errors.append(f"Line {n}: invalid label '{raw.strip()}'")
                continue
            if name in label_line or name in PREDEF:
                if warn_dup:
                    warnings.append(
                        f"Line {n}: warning: label '{name}' already defined"
                        f" (first on line {label_line.get(name, 'predefined')})")
                continue  # keep the first definition
            label_line[name] = n
            symbols[name] = pc          # label points to NEXT instruction
        else:
            instrs.append((n, t))
            pc += 1
    return instrs, symbols


def second_pass(instrs, symbols, errors):
    out = []
    next_var = 16
    for n, t in instrs:
        if t[0] == "@":
            s = t[1:]
            if s.isdigit():
                v = int(s)
                if v > 32767:
                    errors.append(f"Line {n}: address {v} too large")
                    continue
            elif NAME.match(s):
                if s not in symbols:
                    symbols[s] = next_var
                    next_var += 1
                v = symbols[s]
            else:
                errors.append(f"Line {n}: invalid A-instruction '{t}'")
                continue
            out.append(f"0{v:015b}")
        else:
            d, rest = (t.split("=", 1) if "=" in t else ("", t))
            c, j = (rest.split(";", 1) if ";" in rest else (rest, ""))
            db = dest_bits(d)
            if db is None:
                errors.append(f"Line {n}: invalid destination '{d}'")
            elif c not in COMP:
                errors.append(f"Line {n}: invalid instruction '{t}'"
                              f" (bad computation '{c}')")
            elif j not in JUMP:
                errors.append(f"Line {n}: invalid jump '{j}'")
            else:
                out.append("111" + COMP[c] + db + JUMP[j])
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    path = argv[1]
    k = int(argv[argv.index("--k") + 1]) if "--k" in argv else None
    feat = None if k is None else k % 3
    with open(path) as f:
        src = f.read().splitlines()
    errors, warnings = [], []
    instrs, symbols = first_pass(src, errors, warnings, feat in (None, 2))
    predef_and_labels = set(symbols)
    code = second_pass(instrs, symbols, errors)

    for w in warnings:
        print(w)
    if errors:
        for e in errors:
            print(e)
        print(f"Assembly failed: {len(errors)} error(s). No .hack file written.")
        return 1
    out = path.rsplit(".", 1)[0] + ".hack"
    with open(out, "w") as f:
        f.write("\n".join(code) + "\n")
    if feat in (None, 0):
        sym_path = path.rsplit("/", 1)[0] + "/symbols.txt" if "/" in path else "symbols.txt"
        with open(sym_path, "w") as f:
            for name, addr in symbols.items():
                if name not in PREDEF:
                    kind = "label" if name in predef_and_labels else "variable"
                    f.write(f"{name}\t{addr}\t{kind}\n")
    print(f"OK: {len(code)} instructions -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
