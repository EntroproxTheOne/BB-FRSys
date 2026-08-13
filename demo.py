x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))
choice = str(input("Enter the choice: "))
if choice == "add":
    print(x+y)
elif choice == "sub":
    print(x-y)
elif choice == "mul":
    print(x*y)
elif choice == "div":
    print(x/y)
else:
    print("Invalid choice")