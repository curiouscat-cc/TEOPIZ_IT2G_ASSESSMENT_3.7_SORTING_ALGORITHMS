from insertion_sort_program import FULL_NAME, get_unsorted_array, insertion_sort


def show_menu():
    unsorted = get_unsorted_array(FULL_NAME)

    while True:
        print("\n==========================================")
        print("     ASSESSMENT 3.7: INSERTION SORT       ")
        print("==========================================")
        print(" 1. Show Unsorted & Sorted Arrays")
        print(" 2. Insertion Sort Program")
        print(" 3. Exit")
        print("==========================================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            sorted_arr = insertion_sort(unsorted, show_steps=False)
            print(f"\nUnsorted Array : {unsorted}")
            print(f"Sorted Array   : {sorted_arr}")
        elif choice == "2":
            sorted_arr = insertion_sort(unsorted, show_steps=True)
            print(f"\nUnsorted Array : {unsorted}")
            print(f"Sorted Array   : {sorted_arr}")
        elif choice == "3":
            print("\nExiting program. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please enter 1, 2, or 3.")


if __name__ == "__main__":
    show_menu()