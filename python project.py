students = []

def calculate_grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "Fail"

while True:
    print("\n===== Student Grade Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        try:
            mark = float(input("Enter marks (0-100): "))

            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
                continue

            grade = calculate_grade(mark)

            student = {
                "Name": name,
                "Marks": mark,
                "Grade": grade
            }

            students.append(student)

            print("Student added successfully!")

        except ValueError:
            print("Please enter valid marks.")

    elif choice == "2":

        if len(students) == 0:
            print("No student records found.")
        else:
            print("\nStudent Records")
            print("-" * 40)

            for student in students:
                print(f"Name  : {student['Name']}")
                print(f"Marks : {student['Marks']}")
                print(f"Grade : {student['Grade']}")
                print("-" * 40)

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")
