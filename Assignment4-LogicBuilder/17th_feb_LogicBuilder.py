def fizz_buzz_counter(n):
    fizz = 0
    buzz = 0
    fizzbuzz = 0

    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
            fizzbuzz += 1
        elif i % 3 == 0:
            print("Fizz")
            fizz += 1
        elif i % 5 == 0:
            print("Buzz")
            buzz += 1
        else:
            print(i)

    return fizz, buzz, fizzbuzz


# Run for numbers 1–50
f, b, fb = fizz_buzz_counter(50)

print("\nCounts:")
print("Fizz:", f)
print("Buzz:", b)
print("FizzBuzz:", fb)