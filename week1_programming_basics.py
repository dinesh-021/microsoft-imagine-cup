"""
Microsoft Imagine Cup — Week 1 Practice Exercises
Domain 2: Software Development & Cloud Technologies
Covers: variables, data types, input/output, and 5 conditional/loop exercises.
"""

# --- Part A: Variables, Data Types & Basic I/O ---
def part_a_app_profile():
    app_name = input("Working idea / app name: ").strip()
    target_users = int(input("Estimated test users for prototype: "))
    uses_cloud = input("Will it use a cloud service? (y/n): ").strip().lower() == "y"
    print(f"\nIdea: {app_name} | Test users: {target_users} | Cloud planned: {uses_cloud}")


# --- Exercise 1: Leap year checker ---
def exercise_1_is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


# --- Exercise 2: Simple multiplication table generator ---
def exercise_2_table(num, limit=10):
    lines = []
    for i in range(1, limit + 1):
        lines.append(f"{num} x {i} = {num * i}")
    return lines


# --- Exercise 3: FizzBuzz up to n ---
def exercise_3_fizzbuzz(n):
    output = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            output.append("FizzBuzz")
        elif i % 3 == 0:
            output.append("Fizz")
        elif i % 5 == 0:
            output.append("Buzz")
        else:
            output.append(str(i))
    return output


# --- Exercise 4: Reverse digits of a positive integer using a while loop ---
def exercise_4_reverse_number(n):
    rev = 0
    temp = abs(n)
    while temp > 0:
        rev = rev * 10 + (temp % 10)
        temp //= 10
    return -rev if n < 0 else rev


# --- Exercise 5: Prime number checker ---
def exercise_5_is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def run_demo():
    print("Exercise 1 (2026 leap year?):", exercise_1_is_leap_year(2026))
    print("Exercise 2 (table of 6 up to 5):", exercise_2_table(6, 5))
    print("Exercise 3 (FizzBuzz 1..15):", ", ".join(exercise_3_fizzbuzz(15)))
    print("Exercise 4 (reverse 12045):", exercise_4_reverse_number(12045))
    primes = [x for x in range(1, 30) if exercise_5_is_prime(x)]
    print("Exercise 5 (primes < 30):", primes)


if __name__ == "__main__":
    run_demo()
    # Uncomment the line below to test interactive I/O:
    # part_a_app_profile()
