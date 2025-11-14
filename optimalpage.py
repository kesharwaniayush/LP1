def optimal_page_replacement(pages, frames_count):
    frames = [-1] * frames_count  
    page_faults = 0

    print("\nPage\tFrames")

    for i in range(len(pages)):
        page = pages[i]
        hit = page in frames  

        if not hit:
            page_faults += 1
            replace_index = -1

            if -1 in frames:
                replace_index = frames.index(-1)
            else:
                farthest_use = -1
                for j in range(frames_count):
                    try:
                        next_use = pages[i + 1:].index(frames[j]) + i + 1
                    except ValueError:
                        next_use = float('inf') 

                    if next_use > farthest_use:
                        farthest_use = next_use
                        replace_index = j

            frames[replace_index] = page

        print(f"{page}\t", end="")
        for f in frames:
            print(f"{f if f != -1 else '-'} ", end="")
        print()

    print(f"\nTotal Page Faults: {page_faults}")

if __name__ == "__main__":
    n = int(input("Enter number of pages: "))
    pages = []
    print("Enter page reference sequence:")
    for _ in range(n):
        pages.append(int(input()))

    frames_count = int(input("Enter number of frames: "))

    optimal_page_replacement(pages, frames_count)
