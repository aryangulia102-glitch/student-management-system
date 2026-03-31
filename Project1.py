students = []

# Load data from file
def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                name, roll = line.strip().split(",")
                students.append({"name": name, "roll": roll})
    except FileNotFoundError:
        pass

# Save data to file
def save_students():
    with open("students.txt", "w") as file:
        for s in students:
            file.write(f"{s['name']},{s['roll']}\n")

# Add student
def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    
    # Duplicate check
    for s in students:
        if s["roll"] == roll:
            print("❌ Roll number already exists!")
            return
    
    students.append({"name": name, "roll": roll})
    save_students()
    print("✅ Student added successfully!")

# View students
def view_students():
    if not students:
        print("\n📭 No students found\n")
        return
    
    print("\n📋 STUDENT LIST")
    print("-" * 30)
    print(f"{'Name':<15}{'Roll No':<10}")
    print("-" * 30)
    
    for s in students:
        print(f"{s['name']:<15}{s['roll']:<10}")
    
    print("-" * 30)

# Find students (name or roll)
def find_students(value):
    matches = []
    
    for s in students:
        if s["roll"] == value or s["name"].lower() == value.lower():
            matches.append(s)
    
    return matches

# Choose student from multiple results
def choose_student(matches):
    if len(matches) == 1:
        return matches[0]
    
    print("\nMultiple students found:")
    
    for i in range(len(matches)):
        print(f"{i+1}. {matches[i]['name']} ({matches[i]['roll']})")
    
    choice = input("Select number: ")
    
    if not choice.isdigit():
        print("❌ Invalid input")
        return None
    
    choice = int(choice)
    
    if 1 <= choice <= len(matches):
        return matches[choice - 1]
    
    print("❌ Invalid choice")
    return None

# Search student
def search_student():
    value = input("Enter Name OR Roll number: ")
    
    matches = find_students(value)
    
    if not matches:
        print("❌ Student not found")
        return
    
    print("\n✅ Matching Students:")
    for s in matches:
        print(f"Name: {s['name']}, Roll: {s['roll']}")

# Delete student
def delete_student():
    value = input("Enter Name OR Roll number: ")
    
    matches = find_students(value)
    
    if not matches:
        print("❌ Student not found")
        return
    
    student = choose_student(matches)
    
    if student is None:
        return
    
    confirm = input(f"Delete {student['name']}? (y/n): ")
    
    if confirm.lower() == "y":
        students.remove(student)
        save_students()
        print("🗑️ Deleted successfully")
    else:
        print("❌ Cancelled")

# Update student
def update_student():
    value = input("Enter Name OR Roll number: ")
    
    matches = find_students(value)
    
    if not matches:
        print("❌ Student not found")
        return
    
    student = choose_student(matches)
    
    if student is None:
        return
    
    print(f"Current: {student['name']} ({student['roll']})")
    
    new_name = input("New name: ")
    new_roll = input("New roll: ")
    
    # Duplicate check
    for s in students:
        if s["roll"] == new_roll and s != student:
            print("❌ Roll number already exists!")
            return
    
    confirm = input("Confirm update? (y/n): ")
    
    if confirm.lower() == "y":
        student["name"] = new_name
        student["roll"] = new_roll
        save_students()
        print("✅ Updated successfully")
    else:
        print("❌ Cancelled")

# Load existing data
load_students()

# Main menu
while True:
    print("\n===== 🎓 STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Update Student")
    print("6. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        update_student()
    elif choice == "6":
        print("👋 Exiting... Bye!")
        break
    else:
        print("❌ Invalid choice")