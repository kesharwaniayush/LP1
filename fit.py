def best_fit(block_size, process_size):
    m = len(block_size)
    n = len(process_size)
    allocation = [-1] * n

    for i in range(n):
        best_idx = -1
        for j in range(m):
            if block_size[j] >= process_size[i]:
                if best_idx == -1 or block_size[j] < block_size[best_idx]:
                    best_idx = j

        if best_idx != -1:
            allocation[i] = best_idx
            block_size[best_idx] -= process_size[i]

    print("\n--- Best Fit Allocation ---")
    print("Process No.\tProcess Size\tBlock No.")
    for i in range(n):
        print(f"{i + 1}\t\t{process_size[i]}\t\t", end="")
        if allocation[i] != -1:
            print(allocation[i] + 1)
        else:
            print("Not Allocated")


def first_fit(block_size, process_size):
    m = len(block_size)
    n = len(process_size)
    allocation = [-1] * n

    for i in range(n):
        for j in range(m):
            if block_size[j] >= process_size[i]:
                allocation[i] = j
                block_size[j] -= process_size[i]
                break

    print("\n--- First Fit Allocation ---")
    print("Process No.\tProcess Size\tBlock No.")
    for i in range(n):
        print(f"{i + 1}\t\t{process_size[i]}\t\t", end="")
        if allocation[i] != -1:
            print(allocation[i] + 1)
        else:
            print("Not Allocated")


def next_fit(block_size, process_size):
    m = len(block_size)
    n = len(process_size)
    allocation = [-1] * n
    last_allocated_index = 0

    for i in range(n):
        count = 0
        j = last_allocated_index
        allocated = False

        while count < m:
            if block_size[j] >= process_size[i]:
                allocation[i] = j
                block_size[j] -= process_size[i]
                last_allocated_index = j
                allocated = True
                break
            j = (j + 1) % m
            count += 1

        if not allocated:
            allocation[i] = -1

    print("\n--- Next Fit Allocation ---")
    print("Process No.\tProcess Size\tBlock No.")
    for i in range(n):
        print(f"{i + 1}\t\t{process_size[i]}\t\t", end="")
        if allocation[i] != -1:
            print(allocation[i] + 1)
        else:
            print("Not Allocated")


def worst_fit(block_size, process_size):
    m = len(block_size)
    n = len(process_size)
    allocation = [-1] * n

    for i in range(n):
        worst_idx = -1
        for j in range(m):
            if block_size[j] >= process_size[i]:
                if worst_idx == -1 or block_size[j] > block_size[worst_idx]:
                    worst_idx = j

        if worst_idx != -1:
            allocation[i] = worst_idx
            block_size[worst_idx] -= process_size[i]

    print("\n--- Worst Fit Allocation ---")
    print("Process No.\tProcess Size\tBlock No.")
    for i in range(n):
        print(f"{i + 1}\t\t{process_size[i]}\t\t", end="")
        if allocation[i] != -1:
            print(allocation[i] + 1)
        else:
            print("Not Allocated")


if __name__ == "__main__":
    m = int(input("Enter number of memory blocks: "))
    block_size = []
    for i in range(m):
        size = int(input(f"Enter size of block {i + 1}: "))
        block_size.append(size)

    n = int(input("Enter number of processes: "))
    process_size = []
    for i in range(n):
        size = int(input(f"Enter size of process {i + 1}: "))
        process_size.append(size)

    while True:
        print("\nSelect Memory Allocation Method:")
        print("1. First Fit")
        print("2. Best Fit")
        print("3. Worst Fit")
        print("4. Next Fit")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            first_fit(block_size.copy(), process_size)
        elif choice == 2:
            best_fit(block_size.copy(), process_size)
        elif choice == 3:
            worst_fit(block_size.copy(), process_size)
        elif choice == 4:
            next_fit(block_size.copy(), process_size)
        elif choice == 5:
            print("Exiting program...")
            break
        else:
            print("Invalid choice! Please select between 1-5.")
