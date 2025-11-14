def sjf_preemptive():
    n = int(input("Enter number of processes: "))

    pid = [i + 1 for i in range(n)]
    at = []
    bt = []
    rt = []
    ct = [0] * n

    for i in range(n):
        print(f"\nEnter details for Process P{pid[i]}:")
        at.append(int(input("Arrival Time: ")))
        bt.append(int(input("Burst Time: ")))
        rt.append(bt[i])

    completed = 0
    time = 0
    shortest = 0

    while completed < n:
        min_rt = float('inf')
        found = False

        for i in range(n):
            if at[i] <= time and rt[i] < min_rt and rt[i] > 0:
                min_rt = rt[i]
                shortest = i
                found = True

        if not found:
            time += 1
            continue

        rt[shortest] -= 1

        if rt[shortest] == 0:
            completed += 1
            ct[shortest] = time + 1

        time += 1

    tat = [0] * n
    wt = [0] * n

    for i in range(n):
        tat[i] = ct[i] - at[i]
        wt[i] = tat[i] - bt[i]

    print("\nP\tAT\tBT\tCT\tTAT\tWT")
    for i in range(n):
        print(f"P{pid[i]}\t{at[i]}\t{bt[i]}\t{ct[i]}\t{tat[i]}\t{wt[i]}")

if __name__ == "__main__":
    sjf_preemptive()
