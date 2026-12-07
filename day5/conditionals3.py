
# Demonstration of Conditional Statements in Python

# Taking input from the user
name = input("Enter your name: ")
age = int(input("Enter your age: "))

print("\nHello,", name)

# 1. Simple if statement
print("\n--- Simple IF Statement ---")

if age >= 18:
    print("You are eligible to vote.")


# 2. if-else statement
print("\n--- IF-ELSE Statement ---")

if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")


# 3. if-elif-else statement
print("\n--- IF-ELIF-ELSE Statement ---")

if age < 13:
    print("You are a child.")
elif age < 20:
    print("You are a teenager.")
elif age < 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")


# 4. Nested if statement
print("\n--- Nested IF Statement ---")

if age >= 18:
    print("You are eligible for a driving license.")

    if age >= 21:
        print("You are also eligible for a commercial driving license.")
    else:
        print("You are not yet eligible for a commercial driving license.")
else:
    print("You are too young to apply for a driving license.")
