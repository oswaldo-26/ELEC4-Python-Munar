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