#!/usr/bin/env python3
"""

Student Roll No: 2501730344 | K = 44 | K mod 3 = 2
Extra feature (K mod 3 == 2): Prints a warning if the same label is written twice.
"""

import sys
from pathlib import Path

PREDEFINED_SYMBOLS = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "R0": 0,
    "R1": 1,
    "R2": 2,
    "R3": 3,
    "R4": 4,
    "R5": 5,
    "R6": 6,
    "R7": 7,
    "R8": 8,
    "R9": 9,
    "R10": 10,
    "R11": 11,
    "R12": 12,
    "R13": 13,
    "R14": 14,
    "R15": 15,
    "SCREEN": 16384,
    "KBD": 24576,
}

COMP_TABLE = {
    "0": "0101010",
    "1": "0111111",
    "-1": "0111010",
    "D": "0001100",
    "A": "0110000",
    "!D": "0001101",
    "!A": "0110001",
    "-D": "0001111",
    "-A": "0110011",
    "D+1": "0011111",
    "A+1": "0110111",
    "D-1": "0001110",
    "A-1": "0110010",
    "D+A": "0000010",
    "A+D": "0000010",
    "D-A": "0010011",
    "A-D": "0000111",
    "D&A": "0000000",
    "D|A": "0010101",
    "M": "1110000",
    "!M": "1110001",
    "-M": "1110011",
    "M+1": "1110111",
    "M-1": "1110010",
    "D+M": "1000010",
    "M+D": "1000010",
    "D-M": "1010011",
    "M-D": "1000111",
    "D&M": "1000000",
    "D|M": "1010101",
}

DEST_TABLE = {
    "": "000",
    "M": "001",
    "D": "010",
    "MD": "011",
    "DM": "011",
    "A": "100",
    "AM": "101",
    "MA": "101",
    "AD": "110",
    "DA": "110",
    "AMD": "111",
    "ADM": "111",
}

JUMP_TABLE = {
    "": "000",
    "JGT": "001",
    "JEQ": "010",
    "JGE": "011",
    "JLT": "100",
    "JNE": "101",
    "JLE": "110",
    "JMP": "111",
}


def clean_line(raw_line: str) -> str:
    return raw_line.split("//", 1)[0].strip()


def encode_c_instruction(instr: str) -> str:
    dest = ""
    rest = instr

    if "=" in rest:
        dest, rest = rest.split("=", 1)
        dest = dest.strip()
        rest = rest.strip()

    jump = ""
    if ";" in rest:
        comp, jump = rest.split(";", 1)
        comp = comp.strip()
        jump = jump.strip()
    else:
        comp = rest.strip()

    return f"111{COMP_TABLE[comp]}{DEST_TABLE[dest]}{JUMP_TABLE[jump]}"


def assemble(asm_path: Path) -> list[str]:
    symbol_table = dict(PREDEFINED_SYMBOLS)
    defined_labels: set[str] = set()
    instructions: list[str] = []

    raw_lines = asm_path.read_text(encoding="utf-8").splitlines()

    # First pass: strip comments/blank lines and record (LABEL) positions
    rom_address = 0
    for line_no, raw_line in enumerate(raw_lines, start=1):
        line = clean_line(raw_line)
        if not line:
            continue

        if line.startswith("(") and line.endswith(")"):
            label = line[1:-1].strip()
            # Extra feature for K = 44 (44 mod 3 == 2): warn on duplicate label
            if label in defined_labels:
                print(
                    f"Warning: Duplicate label '({label})' on line {line_no}",
                    file=sys.stderr,
                )
            else:
                defined_labels.add(label)
                symbol_table[label] = rom_address
        else:
            instructions.append(line)
            rom_address += 1

    # Second pass: translate every instruction into 16-bit binary
    next_ram_address = 16
    binary_output: list[str] = []

    for instr in instructions:
        if instr.startswith("@"):
            symbol = instr[1:].strip()
            if symbol.isdigit():
                address = int(symbol)
            else:
                if symbol not in symbol_table:
                    symbol_table[symbol] = next_ram_address
                    next_ram_address += 1
                address = symbol_table[symbol]
            binary_output.append(f"{address:016b}")
        else:
            binary_output.append(encode_c_instruction(instr))

    return binary_output


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python assembler.py <program.asm>", file=sys.stderr)
        sys.exit(1)

    asm_path = Path(sys.argv[1])
    if not asm_path.exists():
        print(f"Error: File not found: {asm_path}", file=sys.stderr)
        sys.exit(1)

    machine_code = assemble(asm_path)
    hack_path = asm_path.with_suffix(".hack")
    hack_path.write_text("\n".join(machine_code) + "\n", encoding="utf-8")
    print(f"Created {hack_path} ({len(machine_code)} instructions)")


if __name__ == "__main__":
    main()