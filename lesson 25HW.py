try:
    limit = int(input("Enter a positive integer: "))
    if limit > 0:
        odd_numbers = [i for i in range(1, limit) if i % 2 != 0]
        print(odd_numbers)
    else:
        print("[]")
except ValueError:
    print("[]")


fruits = ["apple", "banana", "cherry", "date", "elderberry"]

capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print(capitalized_fruits)