# name: your full name
# section: your section
# course: ELEC 4 - Python Programming
# activity: P7 - Student Management System with Classes
# date: december 5, 2026

# factorial function
# base case: returns 1 when n is 0 or 1
# recursive call: multiplies n by factorial of n - 1
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# fibonacci function
# base case: returns n when n is 0 or 1
# recursive call: adds the two preceding fibonacci numbers
def fibonacci(n):
    if n == 0 or n == 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# sum_numbers function
# base case: returns 0 when n reaches 0
# recursive call: adds n to the sum of numbers from 1 to n - 1
def sum_numbers(n):
    if n == 0:
        return 0

    return n + sum_numbers(n - 1)


# search function
# base case: returns false when the list becomes empty
# recursive call: searches the remaining items in the list
def search(items, target):
    if len(items) == 0:
        return False

    if items[0] == target:
        return True

    return search(items[1:], target)


# displays the menu and allows the user to select a recursive function
def main():
    while True:
        print("\n========== RECURSION TOOLKIT ==========")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of Numbers")
        print("4. Recursive Search")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            try:
                n = int(input("Enter a non-negative integer: "))

                if n < 0:
                    print("Please enter a non-negative integer.")
                else:
                    print(f"Factorial of {n}: {factorial(n)}")

            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "2":
            try:
                n = int(input("Enter the number of Fibonacci terms: "))

                if n < 0:
                    print("Please enter a non-negative integer.")
                else:
                    print(f"Fibonacci number at position {n}: {fibonacci(n)}")

                    terms = [fibonacci(i) for i in range(n)]
                    print(f"First {n} Fibonacci terms: {terms}")

            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "3":
            try:
                n = int(input("Enter a non-negative integer: "))

                if n < 0:
                    print("Please enter a non-negative integer.")
                else:
                    print(f"Sum from 1 to {n}: {sum_numbers(n)}")

            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "4":
            items = input("Enter list items separated by commas: ").split(",")
            items = [item.strip() for item in items if item.strip()]

            target = input("Enter the value to search for: ").strip()

            if search(items, target):
                print(f"{target} was found in the list.")
            else:
                print(f"{target} was not found in the list.")

        elif choice == "5":
            print("Exiting Recursion Toolkit...")
            break

        else:
            print("Invalid choice. Please select from 1 to 5.")


if __name__ == "__main__":
    main()


# this activity demonstrates recursion through four functions that solve
# problems by calling themselves with smaller inputs. each function uses
# a base case to stop the recursive calls and prevent infinite recursion.
# the menu allows users to test factorial, fibonacci, summation, and search.