"""
N new katt beds
K different colors


the cat beds in a circle so that no two adjacent cat beds have the same color.

Hint: sometimes not possible (edge case)

if impossible: "Nej"
if possible: "Ja"


Bubble sort?


Rules of the sorting algorithm:
1. first and last elements cannot be same
2. adjacent elements cannot be same
"""

N, K = str(input()).split()
N = int(N)
K = int(K)

# Quit early
if N == (K + 1):
    print("Nej")
    exit()


# Get inputs
cat_beds = []
for _ in range(K):
    color, n_color = str(input()).split()
    n_color = int(n_color)

    for _ in range(n_color):
        cat_beds.append(color)


# Sort
sorted = False
idx = 0
not_swapped_counter = 0
while True:
    # cyclic indicies
    left = (idx) % N
    middle = (idx + 1) % N
    right = (idx + 2) % N

    # stop when sorted
    if sorted:
        break

    do_swap = False
    # 2. adjacent elements cannot be same
    if cat_beds[left] == cat_beds[middle]:
        do_swap = True
        not_swapped_counter = -1

    # Do the swapping
    if do_swap:
        temp = cat_beds[middle]
        cat_beds[middle] = cat_beds[right]
        cat_beds[right] = temp

    # update counter
    idx += 1
    not_swapped_counter += 1

    # +3 to acount for the circle arrangement of the beds
    if not_swapped_counter == (N + 3):
        print("Ja")
        print(" ".join(cat_beds))
        break

    # 3*N a large number
    if idx == 1000000*N:
        print("Nej")
        break

