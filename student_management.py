class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def update_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.marks = new_marks
            print("✔ Marks updated successfully")
        else:
            print("✖ Invalid marks (0–100 only)")

    def display(self):
        print(f"Name  : {self.name}")
        print(f"Roll  : {self.roll}")
        print(f"Marks : {self.marks}")


students = {}   # roll : Student object

while True:
    print("""
========= STUDENT MANAGEMENT SYSTEM =========
1. Add student
2. Display student by roll
3. Update marks
4. Display ALL students
5. Exit
===========================================
""")

    choice = input("Enter your choice: ")

    # ADD STUDENT
    if choice == "1":
        roll = int(input("Enter roll number: "))

        if roll in students:
            print("✖ Roll number already exists")
            continue

        name = input("Enter name: ")
        marks = int(input("Enter marks: "))

        if 0 <= marks <= 100:
            students[roll] = Student(name, roll, marks)
            print("✔ Student added successfully")
        else:
            print("✖ Invalid marks")

    # DISPLAY BY ROLL
    elif choice == "2":
        roll = int(input("Enter roll number: "))
        if roll in students:
            print("\n---------------------------")
            students[roll].display()
            print("---------------------------")
        else:
            print("✖ Student not found")

    # UPDATE MARKS
    elif choice == "3":
        roll = int(input("Enter roll number: "))
        if roll in students:
            new_marks = int(input("Enter new marks: "))
            students[roll].update_marks(new_marks)
        else:
            print("✖ Student not found")

    # DISPLAY ALL
    elif choice == "4":
        if not students:
            print("✖ No students found")
        else:
            print("\n========= STUDENT LIST =========")
            for student in students.values():
                print("-------------------------------")
                student.display()
            print("-------------------------------")
            print(f"Total students: {len(students)}")

    # EXIT
    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("✖ Invalid choice")
