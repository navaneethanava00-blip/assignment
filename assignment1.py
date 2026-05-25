contacts = {}

while True:
    print("--------------Main Menu-----------")
    print("1. List All Records")
    print("2. Add Record")
    print("3. Edit Record")
    print("4. Delete Record")
    print("5. Exit")

    choice = int(input("enter your choice(1-5):"))

    if choice == 2:
        name = input("enter your name:")
        if name == "":
            print("name cannot be empty")
            continue
        elif not name.isalpha():
            print("name must be letters")
            continue

        contact = input("enter contact number:")
        if not contact:
            print("cannot be empty....")
            continue
        number = contact[3:]
        if not number.isdigit():
            print("Phone number must be number...")
            continue
        elif not contact.startswith('+91') or len(contact) != 13:
            print("contact number must start with +91 and followed by 10 numbers..")
            continue

        email = input("Enter your email:")
        if not email:
            print("cannot be empty......")
            continue
        elif not email.endswith("@gmail.com"):
            print("email must end with @gmail.com")
            continue

        
        contacts[name] = {"contacts": [contact], "email": [email]}
        print("record added successfully")

    elif choice == 3:
        name = input("enter your name:")
        if name == "":
            print("name cannot be empty")
            continue
        if name not in contacts:
            print("record not found")
            continue

        contact = input("enter contact number:")
        if not contact:
            print("cannot be empty....")
            continue
        elif not contact[3:].isdigit():
            print("Phone number must be number...")
            continue
        elif not contact.startswith('+91') or len(contact) != 13:
            print("contact number must start with +91 and followed by 10 numbers..")
            continue

        email = input("Enter your email:")
        if not email:
            print("cannot be empty......")
            continue
        elif not email.endswith("@gmail.com"):
            print("email must end with @gmail.com")
            continue

        # Update record
        contacts[name]["contacts"].append(contact)
        contacts[name]["email"].append(email)
        print("record updated successfully")

    elif choice == 4:
        name = input("enter name to delete:")
        if name not in contacts:
            print("record not found")
            continue

        print("1. delete entire record")
        print("2. delete phone number")
        print("3. delete email")

        delete = int(input("enter your choice:"))
        if delete == 1:
            confirm = input("are you sure yes/no:")
            if confirm.lower() == "yes":
                del contacts[name]
                print("record deleted successfully")

        elif delete == 2:
            phone = input("enter phone number to delete:")
            if phone in contacts[name]["contacts"]:
                contacts[name]["contacts"].remove(phone)
                print("phone number deleted successfully")
            else:
                print("phone number not found")

        elif delete == 3:
            email = input("enter your email to delete:")
            if email in contacts[name]["email"]:
                contacts[name]["email"].remove(email)
                print("email deleted successfully")
            else:
                print("email not found")

    elif choice == 5:
        print("Thank you")
        break

    else:
        print("invalid choice")
