def lru_page_replacement(pages, frames_count):
    frames = [-1] * frames_count  
    recent_use = {}               
    page_faults = 0

    print("\nPage\tFrames")
    for i in range(len(pages)):
        page = pages[i]
        hit = False

        if page in frames:
            hit = True

        if not hit:
            page_faults += 1

            lru_index = -1
            min_recent = float('inf')

            for j in range(frames_count):
                if frames[j] == -1:
                    lru_index = j
                    break
                elif recent_use.get(frames[j], -1) < min_recent:
                    min_recent = recent_use.get(frames[j], -1)
                    lru_index = j

            frames[lru_index] = page

        recent_use[page] = i

        print(f"{page}\t", end="")
        for f in frames:
            print(f"{f if f != -1 else '-'} ", end="")
        print()

    print(f"\nTotal Page Faults: {page_faults}")


# Driver code
if __name__ == "__main__":
    n = int(input("Enter number of pages: "))
    pages = []
    print("Enter page reference sequence:")
    for _ in range(n):
        pages.append(int(input()))

    frames_count = int(input("Enter number of frames: "))

    lru_page_replacement(pages, frames_count)
