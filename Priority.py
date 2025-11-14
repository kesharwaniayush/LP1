class Process:
    def __init__(self, pid, at, bt, pr):
        self.pid = pid
        self.at = at
        self.bt = bt
        self.pr = pr
        self.ct = 0
        self.tat = 0
        self.wt = 0


def priority_non_preemptive(processes):
    n = len(processes)
    time = 0
    completed = 0
    visited = [False] * n

    while completed != n:
        index = -1
        best_priority = float('inf')

        for i in range(n):
            if processes[i].at <= time and not visited[i]:
                if processes[i].pr < best_priority:
                    best_priority = processes[i].pr
                    index = i

        if index == -1:
            time += 1
        else:
            visited[index] = True
            time += processes[index].bt
            processes[index].ct = time
            completed += 1

    print("\nProcess\tAT\tBT\tPR\tCT\tTAT\tWT")
    for p in processes:
        p.tat = p.ct - p.at
        p.wt = p.tat - p.bt
        print(f"P{p.pid}\t{p.at}\t{p.bt}\t{p.pr}\t{p.ct}\t{p.tat}\t{p.wt}")


if __name__ == "__main__":
    n = int(input("Enter number of processes: "))
    processes = []

    for i in range(n):
        print(f"\nEnter details for Process P{i + 1}:")
        at = int(input("Arrival Time: "))
        bt = int(input("Burst Time: "))
        pr = int(input("Priority (lower value = higher priority): "))
        processes.append(Process(i + 1, at, bt, pr))

    priority_non_preemptive(processes)
