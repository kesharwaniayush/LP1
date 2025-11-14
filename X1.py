def pass1_assembler(lines):
    MOT = {          
        "MOVER": "(IS,04)",
        "MOVEM": "(IS,05)",
        "ADD": "(IS,01)",
        "SUB": "(IS,02)",
        "MULT": "(IS,03)",
        "COMP": "(IS,06)"
    }
    AD = {"START": "(AD,01)", "END": "(AD,02)", "LTORG": "(AD,03)"}
    DL = {"DC": "(DL,01)", "DS": "(DL,02)"}

    SYMBOL_TABLE = {}
    LITERAL_TABLE = []
    POOL_TABLE = [0]
    INTERMEDIATE = []

    locctr = 0

    for line in lines:
        parts = line.strip().split()
        if not parts:
            continue

        opcode = parts[0].upper()

        if opcode == "START":
            locctr = int(parts[1])
            INTERMEDIATE.append(f"{locctr}\t{AD['START']}\t(C,{locctr})")
            continue

        if opcode in ["LTORG", "END"]:
            INTERMEDIATE.append(f"{locctr}\t{AD[opcode]}")
            for i in range(POOL_TABLE[-1], len(LITERAL_TABLE)):
                LITERAL_TABLE[i]["address"] = locctr
                INTERMEDIATE.append(f"{locctr}\t{DL['DC']}\t(C,{LITERAL_TABLE[i]['literal'][1:]})")
                locctr += 1
            POOL_TABLE.append(len(LITERAL_TABLE))
            continue

        label = ""
        if opcode not in MOT and opcode not in AD and opcode not in DL:
            label = opcode
            opcode = parts[1].upper()
            SYMBOL_TABLE[label] = locctr
            operands = parts[2:] if len(parts) > 2 else []
        else:
            operands = parts[1:] if len(parts) > 1 else []

        if opcode in MOT:
            op_code = MOT[opcode]
            operand_str = ""
            for operand in operands:
                operand = operand.strip(",")
                if operand.startswith("="):  # Literal detection
                    if not any(lit["literal"] == operand for lit in LITERAL_TABLE):
                        LITERAL_TABLE.append({"literal": operand, "address": -1})
                    operand_str += f"(L,{len(LITERAL_TABLE)}) "
                elif operand in SYMBOL_TABLE:
                    operand_str += f"(S,{operand}) "
                else:
                    operand_str += f"(C,{operand}) " if operand.isdigit() else operand
            INTERMEDIATE.append(f"{locctr}\t{op_code}\t{operand_str.strip()}")
            locctr += 1

        elif opcode in DL:
            value = int(operands[0]) if operands else 1
            INTERMEDIATE.append(f"{locctr}\t{DL[opcode]}\t(C,{value})")
            SYMBOL_TABLE[label] = locctr
            locctr += value

    return SYMBOL_TABLE, LITERAL_TABLE, POOL_TABLE, INTERMEDIATE


if __name__ == "__main__":
    print("Enter source program (end with blank line):")
    lines = []
    while True:
        line = input()
        if not line.strip():
            break
        lines.append(line)

    SYMBOL_TABLE, LITERAL_TABLE, POOL_TABLE, INTERMEDIATE = pass1_assembler(lines)

    print("\n--- INTERMEDIATE FILE ---")
    for line in INTERMEDIATE:
        print(line)

    print("\n--- SYMBOL TABLE ---")
    for symbol, addr in SYMBOL_TABLE.items():
        print(f"{symbol:<10} {addr}")

    print("\n--- LITERAL TABLE ---")
    for i, lit in enumerate(LITERAL_TABLE, start=1):
        print(f"{i:<5} {lit['literal']:<10} {lit['address']}")

    print("\n--- POOL TABLE ---")
    for i, pool in enumerate(POOL_TABLE, start=1):
        print(f"#{i}: {pool}")


# Sample Input:
'''
START 200
MOVER AREG, =5
ADD BREG, ALPHA
LTORG
MULT CREG, =10
LABEL SUB DREG, ALPHA
ALPHA DS 2
BETA DC 7
END
'''