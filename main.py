
# Python & Bash - DevOps Assignment
# Name: Adya Tirvir

# --------------------------------------------------
# TASK 1: GRADE CHECKER
# --------------------------------------------------

def grade_checker():
    print("\n--- Grade Checker ---")

    score = float(input("Enter your score (0-100): "))

    if score < 0 or score > 100:
        print("Invalid score! Please enter a score between 0 and 100.")
    elif score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")


# --------------------------------------------------
# TASK 2: STUDENT GRADES
# --------------------------------------------------

students = {
    "Adya": "A",
    "Rahul": "B",
    "Priya": "A"
}


def student_grades():
    while True:
        print("\n--- Student Grades Management ---")
        print("1. Add a new student")
        print("2. Update an existing student's grade")
        print("3. Display all student grades")
        print("4. Return to main menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")

            if name in students:
                print("Student already exists!")
            else:
                grade = input("Enter student grade: ").upper()
                students[name] = grade
                print("Student added successfully!")

        elif choice == "2":
            name = input("Enter student name to update: ")

            if name in students:
                grade = input("Enter the new grade: ").upper()
                students[name] = grade
                print("Student grade updated successfully!")
            else:
                print("Student not found!")

        elif choice == "3":
            print("\nStudent Grades:")

            if students:
                for name, grade in students.items():
                    print(f"{name}: {grade}")
            else:
                print("No student records available.")

        elif choice == "4":
            break

        else:
            print("Invalid choice! Please try again.")


# --------------------------------------------------
# TASK 3: WRITE TO A FILE
# --------------------------------------------------

def write_to_file():
    print("\n--- Write to File ---")

    content = input("Enter content to write into the file: ")

    with open("student_grades.txt", "w") as file:
        file.write(content)

    print("Content successfully written to student_grades.txt")


# --------------------------------------------------
# TASK 4: READ FROM A FILE
# --------------------------------------------------

def read_from_file():
    print("\n--- Read from File ---")

    try:
        with open("student_grades.txt", "r") as file:
            content = file.read()

        print("\nFile Contents:")
        print(content)

    except FileNotFoundError:
        print("File not found! Please write to the file first.")


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main():
    while True:
        print("\n================================")
        print("     PYTHON ASSIGNMENT")
        print("================================")
        print("1. Grade Checker")
        print("2. Student Grades")
        print("3. Write to a File")
        print("4. Read from a File")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            grade_checker()
        elif choice == "2":
            student_grades()
        elif choice == "3":
            write_to_file()
        elif choice == "4":
            read_from_file()
        elif choice == "5":
            print("Thank you for using the Python Assignment Program!")
            break
        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()