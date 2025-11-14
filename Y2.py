MNT = {
    "INCR": 1,   
    "SWAP": 5
}

MDT = {
    1: ["MOVER AREG, #1", "ADD AREG, #2", "MOVEM AREG, #1", "MEND"],
    5: ["MOVER AREG, #1", "MOVER BREG, #2", "MOVEM AREG, #2", "MOVEM BREG, #1", "MEND"]
}

intermediate_code = [
    "START 100",
    "INCR A, B",
    "SWAP X, Y",
    "END"
]

print("\n--- Expanded Code ---")
for line in intermediate_code:
    words = line.split()

    if words[0] in MNT:  
        index = MNT[words[0]]
        params = words[1].split(",")  
        params = [p.strip() for p in params]

        for instr in MDT[index]:
            if instr == "MEND":
                break
            expanded = instr
            for i, p in enumerate(params):
                expanded = expanded.replace(f"#{i+1}", p)
            print(expanded)
    else:
        print(line)
