OPTAB = {
    "STOP": "00",
    "ADD": "01",
    "SUB": "02",
    "MULT": "03",
    "MOVER": "04",
    "MOVEM": "05",
    "COMP": "06",
    "BC": "07",
    "DIV": "08",
    "READ": "09",
    "PRINT": "10"
}

REGTAB = {
    "AREG": "1",
    "BREG": "2",
    "CREG": "3",
    "DREG": "4"
}

def pass2(intermediate, SYMTAB, LITTAB):
    machine_code = []
    location_counter = 100

    for line in intermediate:
        parts = line.replace("(", "").replace(")", "").replace(",", " ").split()
        if not parts:
            continue

        if parts[0] == "AD":
            if parts[1] == "01":  
                location_counter = int(parts[3])
            elif parts[1] == "03":  
                break
            elif parts[1] == "02": 
                location_counter += 1
            continue

        elif parts[0] == "DL":
            if parts[1] == "01":  
                machine_code.append(f"{location_counter} 00 0 {parts[3]}")
                location_counter += 1
            elif parts[1] == "02": 
                size = int(parts[3])
                for _ in range(size):
                    machine_code.append(f"{location_counter} 00 0 000")
                    location_counter += 1

        elif parts[0] == "IS":
            opcode = parts[1]
            reg = "0"
            addr = "000"

            for p in parts:
                if p in REGTAB:
                    reg = REGTAB[p]

            for p in parts:
                if p == "S":
                    sym_index = int(parts[parts.index("S") + 1])
                    addr = str(SYMTAB[sym_index][1])
                elif p == "L":
                    lit_index = int(parts[parts.index("L") + 1])
                    addr = str(LITTAB[lit_index][1])

            machine_code.append(f"{location_counter} {opcode} {reg} {addr}")
            location_counter += 1

    return machine_code

if __name__ == "__main__":
    intermediate = [
        "(AD,01) (C,100)",
        "(IS,04) (RG,1) (S,1)",
        "(IS,05) (RG,1) (L,1)",
        "(AD,02)",
        "(DL,01) (C,5)",
        "(DL,02) (C,1)",
        "(AD,03)"
    ]

    SYMTAB = {1: ["A", 105], 2: ["B", 106]}
    LITTAB = {1: ["=5", 107]}

    machine_code = pass2(intermediate, SYMTAB, LITTAB)

    print("\n--- MACHINE CODE OUTPUT ---")
    for line in machine_code:
        print(line)
