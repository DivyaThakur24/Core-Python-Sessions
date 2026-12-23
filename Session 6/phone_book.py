"""Session 6 - Hands-on Activity 2: Phone book (solution).

The phone book is a dictionary: name -> phone number.
"""
book = {}

while True:
    print("\n1) Add  2) Search  3) Update  4) Delete  5) List all  6) Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        number = input("Number (10 digits): ").strip()
        if name in book:
            print(name, "already exists. Use update instead.")
        elif number.isdigit() and len(number) == 10:
            book[name] = number
            print("Added", name)
        else:
            print("Invalid number. Enter exactly 10 digits.")

    elif choice == "2":
        name = input("Name: ").strip()
        if name in book:
            print(book[name])
        else:
            print(name, "not found.")

    elif choice == "3":
        name = input("Name: ").strip()
        number = input("New number: ").strip()
        if name in book and number.isdigit() and len(number) == 10:
            book[name] = number
            print("Updated", name)
        else:
            print("Could not update. Check the name and number.")

    elif choice == "4":
        name = input("Name: ").strip()
        if name in book:
            book.pop(name)
            print("Deleted", name)
        else:
            print(name, "not found.")

    elif choice == "5":
        if len(book) == 0:
            print("Phone book is empty.")
        else:
            for name in sorted(book):
                print(f"{name:<15} {book[name]}")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Please choose 1-6.")
