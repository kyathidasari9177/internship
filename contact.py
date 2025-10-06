contacts = []

while True:
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        contacts.append({"name": name, "phone": phone})
        print("Added.")
    elif choice == "2":
        for c in contacts:
            print(f"Name: {c['name']}, Phone: {c['phone']}")
    elif choice == "3":
        n = input("Search name: ")
        for c in contacts:
            if c['name'] == n:
                print(f"Name: {c['name']}, Phone: {c['phone']}")
    elif choice == "4":
        n = input("Delete name: ")
        for c in contacts:
            if c['name'] == n:
                contacts.remove(c)
                print("Deleted.")
                break
    elif choice == "5":
        break
    else:
        print("Invalid.")
