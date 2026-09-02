students = []

while True:

    print("\n==========Main Menu==========")
    print("\n1. Add Student")
    print("2. Search Student")
    print("3. View Student")
    print("4. Add Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = int(input("\nEnter your choice: "))

    match choice:


        case 1:

            print("\n==========Add Student==========")

            name = input("Enter student name: ")
            roll_no = int(input("Enter roll number: "))
            age = int(input("Enter age: "))
            branch = input("Enter branch: ")

            student = {
                "name": name,
                "roll_no": roll_no,
                "age": age,
                "branch": branch
            }

            students.append(student)

            print("\nStudent added successfully!")


        case 2:

            print("\n==========Search Student==========")

            roll_no = int(input("Enter roll number to search: "))

            found = False

            for student in students:

                if student["roll_no"] == roll_no:

                    print("\nStudent Found!")

                    print("Name      :", student["name"])
                    print("Roll No   :", student["roll_no"])
                    print("Age       :", student["age"])
                    print("Branch    :", student["branch"])

                    found = True

                    break

            if found == False:

                print("\nStudent not found!")



        case 3:

            print("\n==========View Students==========")

            if len(students) == 0:

                print("No students available.")

            else:

                for student in students:

                    print("\n----------------------")

                    print("Name      :", student["name"])
                    print("Roll No   :", student["roll_no"])
                    print("Age       :", student["age"])
                    print("Branch    :", student["branch"])

                    print("----------------------")



        case 4:

            print("\n==========Add Student==========")

            name = input("Enter student name: ")
            roll_no = int(input("Enter roll number: "))
            age = int(input("Enter age: "))
            branch = input("Enter branch: ")

            student = {
                "name": name,
                "roll_no": roll_no,
                "age": age,
                "branch": branch
            }

            students.append(student)

            print("\nStudent added successfully!")



        case 5:

            print("\n==========Delete Student==========")

            roll_no = int(input("Enter roll number to delete: "))

            found = False

            for student in students:

                if student["roll_no"] == roll_no:

                    students.remove(student)

                    print("\nStudent deleted successfully!")

                    found = True

                    break

            if found == False:

                print("\nStudent not found!")



        case 6:

            print("\nThank you for using")
            print("Student Management System!")

            break

        case _:

            print("\nInvalid choice!")
            print("Please enter a number from 1 to 6.")