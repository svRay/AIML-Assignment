name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

if age < 10:
    category = "Child"
elif age < 18:
    category = "Teen"
elif age < 60:
    category = "Adult"
else:
    category = "Senior Citizen"

print("\n--- Personalized Message ---")
print(f"Hello {name}! You are categorized as a {category}.")
print(f"It's great to know that you enjoy {hobby}!")