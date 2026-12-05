# DSCM4L3 After Class Project: My Train Seat Finder
# How to run: python3 seat_finder.py, or paste into one Google Colab cell and press Run.
# The free seats of a train coach are sorted. Find a seat two ways: a loop and recursion.
# Count the checks of the loop and the depth of the recursion (calls waiting at once).

def find_seat(seats, target):
    """Binary search with a loop. Returns (index or -1, checks)."""
    low, high, checks = 0, len(seats) - 1, 0
    # TODO 1: Binary search with a loop, as in class: find mid, count the check, return
    #         when seats[mid] is the target, otherwise keep the half it can be in.
    #         Check: seat 130 is at index 7 after 4 loop checks.
    while low <= high:
        mid = (low + high) // 2
        checks = checks + 1
        if seats[mid] == target:
            return mid, checks
        elif seats[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, checks


def find_seat_recursive(seats, target, low, high, depth):
    """Binary search that calls itself on one half. Returns (index or -1, depth)."""
    if low > high:  # (given) B: base case, nothing left to search
        return -1, depth
    mid = (low + high) // 2
    # TODO 2: If the middle seat is the target, send back mid and the current depth.
    #         Check: seat 130 is found by the recursion (index 7 on both sides).
    if seats[mid] == target:
        return mid, depth
    # TODO 3: Recursive case: call find_seat_recursive on the right half (if seats[mid]
    #         is too small) or on the left half, one level deeper, and send back its answer.
    #         Check: seat 130 shows recursion depth = 4; seat 133 shows depth = 5.
    if seats[mid] < target:
        return find_seat_recursive(seats, target, mid + 1, high, depth + 1)
    return find_seat_recursive(seats, target, low, mid - 1, depth + 1)


# (given) A: the sorted free seats and four seats to look for (133 is not free).
seats = [101, 104, 108, 112, 115, 120, 125, 130, 135, 140, 145, 150]
print("Free seats:", seats)
for target in [130, 101, 150, 133]:
    index, checks = find_seat(seats, target)
    rindex, depth = find_seat_recursive(seats, target, 0, len(seats) - 1, 1)
    if index == -1:
        print("Seat", target, ": not free   loop checks =", checks, "  recursion depth =", depth)
    else:
        print("Seat", target, ": index", index, "  loop checks =", checks, "  recursion depth =", depth)

print("Same answers with", len(seats), "seats. Loop: O(log n) time, O(1) extra space.")
print("Recursion: O(log n) time, O(log n) extra space (one waiting call per halving).")
print("Empty coach:", find_seat([], 120), find_seat_recursive([], 120, 0, -1, 1))

# Why seat 133 shows depth 5 but 4 loop checks:
# The while loop performs 4 mid comparisons until low > high, returning (-1, 4).
# Recursion starts at depth = 1, makes 4 recursive calls (increasing depth to 5),
# and hits the base case (low > high) at depth = 5 to return (-1, 5).