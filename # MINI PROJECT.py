# MINI PROJECT
# CODE FOR STUDENT RECORD MANAGEMENT SYSTEM

# to store student details
students = {}
# each student data is refered an id => uniqueness => set
student_ids = set()
# set will not allow duplicate ids
# course are fixed in college => tuple
courses = ("ECE", "MCA", "CSE", "AI", "CSD")

# method
def add_student():
    sid = int(input("Enter student id: "))
    if sid in student_ids:
        print("Student id already exists!")
        return

    # student details:
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    branch = input(f"Enter student branch{courses}: ")
    marks = float(input("Enter student marks: "))

     #each student details must be stored in a dict
    student = {
    "Name" : name,
    "Age" : age,
    "Branch" : branch,
    "Marks" : marks
}  # subdictionary 1 dimensional

    students[sid] = student
    student_ids.add(sid)
    print("Student added Successfully!")


def view_student():
    if not students:
        print("No records found!")
        return

    for k, v in students.items():
        print(k, v)


def search_student():
    sid = int(input("Enter student id: "))
    if sid not in students:
        print("Student not present!")
        return

    print(students[sid])


def delete_student():
    sid = int(input("Enter student id: "))
    if sid not in students:
        print("Student not present!")
        return

    del students[sid]
    student_ids.remove(sid)
    print("Student deleted successfully!")


# display
while True:
    print("---STUDENT RECORD MANAGEMENT SYSTEM---")
    print("1. Add student")
    print("2. View student")
    print("3. Search student")
    print("4. Delete student")
    print("5. Exiting program")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_student()
    elif choice == 3:
        search_student()
    elif choice == 4:
        delete_student()
    elif choice == 5:
        print("Exiting program")
        break
    else:
        print("Invalid choice")
