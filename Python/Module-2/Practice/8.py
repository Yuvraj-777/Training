# build a phone book
phonebook = {
}

while True:
  print("\n-----PhoneBook-----")
  print("1.Add Contact")
  print("2.Search Contact")
  print("3.Update Contact")
  print("4.Delete Contact")
  print("5.Display All Contact")
  print("6.Exit")

  choice = int(input("Enter your choice:- "))
  if choice == 1:
    name = input("Enter name:- ")
    number = input("Enter phone number:- ")

    phonebook[name] = number
    print("Contact added successfully")

  elif choice == 2:
    name = input("Enter name:- ")

    if name in phonebook:
      print("Phone Number:- ",phonebook[name])
    else:
      print("Contact not found")
  elif choice == 3:
    name = input("Enter name to update:- ")
    if name in phonebook:
      phonebook[name] = int(input("Enter new number:- "))
      print("Contact Updated")
    else:
      print("contact not founf")
  elif choice == 4:
    name = input("Enter name to delete: ")
    if name in phonebook:
      phonebook.pop(name)
      print("Contact deleted!")
    else:
      print("Contact not found!")

  elif choice == 5:
    if phonebook:
      for name, number in phonebook.items():
        print(name, ":", number)
    else:
        print("Phonebook is empty!")
  elif choice == 6:
    print("Exiting phonebook...")
    break
  else:
    print("Invalid choice!")
