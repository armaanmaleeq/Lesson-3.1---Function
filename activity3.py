def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    return x / y

num_1 = int(input("\nEnter the first number: "))
num_2 = int(input("Enter the second number: "))

print("\nPlease select operation:")
print("\na. Add")
print("b. Subtract")
print("c. Multiply")
print("d. Divide")

choice = input("\nPlease enter choice (a/b/c/d): ")

if choice == "a":
    print("\n", num_1, "+", num_2, "=", add(num_1, num_2), "\n")
elif choice == "b":
    print("\n", num_1, "-",num_2, "=", sub(num_1, num_2), "\n")
elif choice == "c":
    print("\n", num_1, "*", num_2, "=", mul(num_1, num_2), "\n")
elif choice == "d":
    print("\n", num_1, "/", num_2, "=", div(num_1, num_2), "\n")
else:
    print("\nInvalid choice!\n")