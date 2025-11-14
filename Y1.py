def pass1_macro(lines):
    MNT = {}        
    MDT = []        
    ALA_TABLE = {}  
    intermediate = []  

    in_macro = False
    macro_name = ""

    for line in lines:
        parts = line.strip().split()
        if not parts:
            continue
        
        if parts[0].upper() == "MACRO":
            in_macro = True
            continue
        
        if parts[0].upper() == "MEND":
            MDT.append("MEND")
            in_macro = False
            macro_name = ""
            continue

        if in_macro:
            if macro_name == "":
                macro_name = parts[0]  
                params = [p.strip() for p in parts[1].split(",")]
                ALA = {param: f"#{i+1}" for i, param in enumerate(params)}
                MNT[macro_name] = len(MDT) + 1  
                ALA_TABLE[macro_name] = ALA     
            else:
                new_line = []
                for token in parts:
                    if token in ALA_TABLE[macro_name]:
                        new_line.append(ALA_TABLE[macro_name][token])
                    else:
                        new_line.append(token)
                MDT.append(" ".join(new_line))
            continue

        intermediate.append(line.strip())

    return MNT, MDT, ALA_TABLE, intermediate


if __name__ == "__main__":
    print("Enter source code (end with blank line):")
    lines = []
    while True:
        line = input()
        if not line.strip():
            break
        lines.append(line)

    MNT, MDT, ALA_TABLE, intermediate = pass1_macro(lines)

    print("\n--- MACRO NAME TABLE (MNT) ---")
    for name, index in MNT.items():
        print(f"{name:<10} MDT Index: {index}")

    print("\n--- MACRO DEFINITION TABLE (MDT) ---")
    for i, entry in enumerate(MDT, start=1):
        print(f"{i:<5} {entry}")

    print("\n--- ARGUMENT LIST ARRAY (ALA) ---")
    for macro, ala in ALA_TABLE.items():
        print(f"\nMacro: {macro}")
        for k, v in ala.items():
            print(f"  {k:<5} -> {v}")

    print("\n--- INTERMEDIATE CODE ---")
    for line in intermediate:
        print(line)


# Sample Input:
'''
MACRO
INCR &A, &B
MOVER AREG, &A
ADD AREG, &B
MOVEM AREG, &A
MEND
START 100
INCR A, B
END
'''
