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

    print("\nProcess No.\tProcess Size\tBlock No.")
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

    worst_fit(block_size, process_size)
