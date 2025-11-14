def round_robin():
    n = int(input("Enter number of processes: "))

    pid = [i + 1 for i in range(n)]
    at = []
    bt = []
    rt = []
    ct = [0] * n
    tat = [0] * n
    wt = [0] * n

    for i in range(n):
        print(f"\nEnter details for Process P{pid[i]}:")
        at.append(int(input("Arrival Time: ")))
        bt.append(int(input("Burst Time: ")))
        rt.append(bt[i])

    tq = int(input("\nEnter Time Quantum: "))

    time = 0
    completed = 0

    while completed != n:
        flag = False

        for i in range(n):
            if at[i] <= time and rt[i] > 0:
                flag = True
                if rt[i] > tq:
                    time += tq
                    rt[i] -= tq
                else:
                    time += rt[i]
                    rt[i] = 0
                    ct[i] = time
                    completed += 1

        if not flag:
            time += 1

    print("\nProcess\tAT\tBT\tCT\tTAT\tWT")
    for i in range(n):
        tat[i] = ct[i] - at[i]
        wt[i] = tat[i] - bt[i]
        print(f"P{pid[i]}\t{at[i]}\t{bt[i]}\t{ct[i]}\t{tat[i]}\t{wt[i]}")


if __name__ == "__main__":
    round_robin()
