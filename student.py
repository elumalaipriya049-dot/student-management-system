students = []

while True:
    print("\n--- Student Management System ---")
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search for a Student")
    print("4. Remove a Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        if name in students:
            print("Student already exists! Duplicate name not allowed.")
        else:
            students.append(name)
            print(name, "added successfully.")

    elif choice == "2":
        if len(students) == 0:
            print("No students found.")
        else:
            print("Student List:")
            for i in range(len(students)):
                print(i + 1, ".", students[i])

    elif choice == "3":
        name = input("Enter name to search: ")
        if name in students:
            print(name, "is found in the list.")
        else:
            print(name, "is not found.")

    elif choice == "4":
        name = input("Enter name to remove: ")
        if name in students:
            students.remove(name)
            print(name, "removed successfully.")
        else:
            print(name, "is not found.")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Enter 1 to 5.")