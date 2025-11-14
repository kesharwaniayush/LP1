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

    next_fit(block_size, process_size)
