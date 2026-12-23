phonebook = {}

while True:
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        name = input("Enter contact name: ")
        if name in phonebook:
            print(f"'{name}' already exists")
        else:
            phone = input("Enter 10-digit phone number: ")
            phonebook[name] = phone
            print(f"Added '{name}' ({phone}).")

    elif choice == "2":
        name = input("Enter name to search: ")
        if name in phonebook:
            print(f"Available: {name} : {phonebook[name]}")
        else:
            print(f"Contact '{name}' not found.")

    elif choice == "3":
        name = input("Enter name to update: ")
        if name in phonebook:
            new_phone = input(f"Enter new 10-digit number for {name}: ")
            phonebook[name] = new_phone
            print(f"Updated '{name}' to {new_phone}.")
        else:
            print(f"Contact '{name}' does not exist.")

    elif choice == "4":
        name = input("Enter name to delete: ")
        if name in phonebook:
            deleted_phone = phonebook.pop(name)
            print(f"Removed '{name}' ({deleted_phone}).")
        else:
            print(f"Contact '{name}' not found.")

    elif choice == "5":
        print("Exiting Phonebook")
        break

    else:
        print("Wrong choice. Please enter a number between 1 and 5.")
