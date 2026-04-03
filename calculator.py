def add(a, b):
    return a + b

def sub(a, b):
    return a - b

while True:
    print("1. Add 2. Subtract 3. Exit")
    choice = input("Enter Your Choice: ")

    if choice == "1":
        a = int(input("Enter a: "))
        b = int(input("Enter b: "))
        print("Result:", add(a, b)) 

    elif choice == "2":
        a = int(input("Enter a: "))
        b = int(input("Enter b: "))
        print("Result:", sub(a, b))

    elif choice == "3":
        print("Exiting...")
        break

    else:
        print("Invalid choice")