# AERT Toolkit - Final Submission Code

# -------------------------------
# Part A: Stack ADT
# -------------------------------
class StackADT:
    def __init__(self):
        self.stack = []

    def push(self, x):
        self.stack.append(x)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return None

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        return None

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)


# -------------------------------
# Part B: Factorial
# -------------------------------
def factorial(n):
    if n < 0:
        return "Invalid input"
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# -------------------------------
# Fibonacci (Naive + Memo)
# -------------------------------
call_count_naive = 0
call_count_memo = 0

def fib_naive(n):
    global call_count_naive
    call_count_naive += 1

    if n <= 1:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)


memo = {}
def fib_memo(n):
    global call_count_memo
    call_count_memo += 1

    if n in memo:
        return memo[n]

    if n <= 1:
        memo[n] = n
    else:
        memo[n] = fib_memo(n - 1) + fib_memo(n - 2)

    return memo[n]


# -------------------------------
# Part C: Tower of Hanoi (FIXED)
# -------------------------------
def hanoi(n, source, auxiliary, destination, stack, f):
    if n == 1:
        move = f"Move disk 1 from {source} to {destination}"
        print(move)
        f.write(move + "\n")
        stack.push(move)
        return

    hanoi(n - 1, source, destination, auxiliary, stack, f)

    move = f"Move disk {n} from {source} to {destination}"
    print(move)
    f.write(move + "\n")
    stack.push(move)

    hanoi(n - 1, auxiliary, source, destination, stack, f)


# -------------------------------
# Part D: Binary Search
# -------------------------------
def binary_search(arr, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, key, low, mid - 1)
    else:
        return binary_search(arr, key, mid + 1, high)


# -------------------------------
# MAIN FUNCTION
# -------------------------------
def main():
    with open("output.txt", "w") as f:

        # -----------------------
        # Factorial
        # -----------------------
        print("Factorial:")
        f.write("Factorial:\n")

        for n in [0, 1, 5, 10]:
            result = factorial(n)
            print(f"factorial({n}) = {result}")
            f.write(f"factorial({n}) = {result}\n")

        # -----------------------
        # Fibonacci
        # -----------------------
        print("\nFibonacci:")
        f.write("\nFibonacci:\n")

        for n in [5, 10, 20, 30]:
            global call_count_naive, call_count_memo, memo

            call_count_naive = 0
            call_count_memo = 0
            memo = {}

            naive_result = fib_naive(n)
            memo_result = fib_memo(n)

            print(f"\nFib({n}) = {naive_result}")
            print(f"Naive Calls = {call_count_naive}")
            print(f"Memo Calls = {call_count_memo}")

            f.write(f"\nFib({n}) = {naive_result}\n")
            f.write(f"Naive Calls = {call_count_naive}\n")
            f.write(f"Memo Calls = {call_count_memo}\n")

        # -----------------------
        # Tower of Hanoi
        # -----------------------
        print("\nTower of Hanoi:")
        f.write("\nTower of Hanoi (N=3):\n")

        stack = StackADT()
        hanoi(3, 'A', 'B', 'C', stack, f)

        # -----------------------
        # Binary Search
        # -----------------------
        print("\nBinary Search:")
        f.write("\nBinary Search:\n")

        arr1 = [1, 3, 5, 7, 9, 11, 13]
        tests = [7, 1, 13, 2]

        for key in tests:
            result = binary_search(arr1, key, 0, len(arr1) - 1)
            print(f"Search {key}: Index = {result}")
            f.write(f"Search {key}: Index = {result}\n")

        arr2 = []
        result = binary_search(arr2, 5, 0, len(arr2) - 1)
        print(f"Empty array search: {result}")
        f.write(f"Empty array search: {result}\n")


# -------------------------------
# RUN PROGRAM
# -------------------------------
if __name__ == "__main__":
    main()