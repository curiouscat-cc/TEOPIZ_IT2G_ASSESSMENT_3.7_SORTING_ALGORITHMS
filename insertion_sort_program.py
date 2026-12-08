FULL_NAME = "ANGEL DAWN TEOPIZ"


def get_unsorted_array(full_name):
    """Takes letters from the full name, skips spaces/symbols, and removes duplicates."""
    unsorted = []
    for ch in full_name.upper():
        if ch.isalpha() and ch not in unsorted:
            unsorted.append(ch)
    return unsorted


def insertion_sort(unsorted, show_steps=True):
    """Sorts using the simple step-by-step Insertion Sort process."""
    sorted_arr = unsorted.copy()

    if show_steps:
        print(f"\nStart -> Sorted part: [ {sorted_arr[0]} ] | Unsorted part: {sorted_arr[1:]}")

    for i in range(1, len(sorted_arr)):
        picked = sorted_arr[i]
        spot = i - 1

        # Slide letters that come later in the alphabet one spot to the right
        while spot >= 0 and sorted_arr[spot] > picked:
            sorted_arr[spot + 1] = sorted_arr[spot]
            spot -= 1

        # Place the picked letter into its open spot
        sorted_arr[spot + 1] = picked

        if show_steps:
            print(f"Step {i:2d} (picked '{picked}'): {sorted_arr}")

    return sorted_arr


def run():
    unsorted = get_unsorted_array(FULL_NAME)
    sorted_arr = insertion_sort(unsorted, show_steps=True)

    print("\n=== Final Arrays ===")
    print(f"Unsorted : {unsorted}")
    print(f"Sorted   : {sorted_arr}")