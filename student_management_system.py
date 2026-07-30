

from statistics import mean

admins = {"Krishna": "Pass@123", "Krish": "abc123"}

studentDict = {
    "Krishna": [78, 89, 87],
    "Aditi": [67, 85, 43],
    "Jai": [56, 75, 77]
}

def get_grade():
    while True:
        try:
            g = int(input("Enter grade (0-100): "))
            if 0 <= g <= 100:
                return g
            print("Grade must be between 0 and 100.")
        except ValueError:
            print("Enter a valid integer.")

# ---------- Student ----------
def add_student():
    name = input("Student name: ").strip()
    if name in studentDict:
        print("Student already exists.")
    else:
        studentDict[name] = []
        print("Student added.")

def remove_student():
    name = input("Student name to remove: ").strip()
    if studentDict.pop(name, None) is None:
        print("Student not found.")
    else:
        print("Student removed.")

def search_student():
    name = input("Student name: ").strip()
    if name not in studentDict:
        print("Student not found.")
        return
    grades = studentDict[name]
    print(f"\n{name}")
    print("Grades :", grades if grades else "No grades")
    if grades:
        print("Average:", round(mean(grades),2))

def view_students():
    if not studentDict:
        print("No students.")
        return
    print("\nStudents:")
    for s in studentDict:
        print("-", s)

def student_average():
    name = input("Student name: ").strip()
    if name in studentDict and studentDict[name]:
        print("Average:", round(mean(studentDict[name]),2))
    elif name in studentDict:
        print("No grades.")
    else:
        print("Student not found.")

# ---------- Grades ----------
def add_grade():
    name=input("Student name: ").strip()
    if name in studentDict:
        studentDict[name].append(get_grade())
        print("Grade added.")
    else:
        print("Student not found.")

def update_grade():
    name=input("Student name: ").strip()
    if name not in studentDict or not studentDict[name]:
        print("Student/grades not found.")
        return
    for i,g in enumerate(studentDict[name],1):
        print(i,g)
    try:
        idx=int(input("Grade number: "))-1
        studentDict[name][idx]=get_grade()
        print("Updated.")
    except:
        print("Invalid choice.")

def delete_grade():
    name=input("Student name: ").strip()
    if name not in studentDict or not studentDict[name]:
        print("Student/grades not found.")
        return
    for i,g in enumerate(studentDict[name],1):
        print(i,g)
    try:
        idx=int(input("Grade number: "))-1
        print("Removed:", studentDict[name].pop(idx))
    except:
        print("Invalid choice.")

# ---------- Statistics ----------
def all_student_averages():
    for s,g in studentDict.items():
        if g:
            print(f"{s:<15}{mean(g):.2f}")
        else:
            print(f"{s:<15}No grades")

def class_average():
    allg=[x for lst in studentDict.values() for x in lst]
    if allg:
        print("Class Average:", round(mean(allg),2))
    else:
        print("No grades.")

def topper():
    best=None
    bestavg=-1
    for s,g in studentDict.items():
        if g:
            a=mean(g)
            if a>bestavg:
                bestavg=a
                best=s
    if best:
        print("Topper:",best,"Average:",round(bestavg,2))

def highest_grade():
    best=(-1,"")
    for s,g in studentDict.items():
        if g and max(g)>best[0]:
            best=(max(g),s)
    print("Highest Grade:",best[0],"\nStudent:",best[1])

def lowest_grade():
    low=(101,"")
    for s,g in studentDict.items():
        if g and min(g)<low[0]:
            low=(min(g),s)
    print("Lowest Grade:",low[0],"\nStudent:",low[1])

# ---------- Menus ----------
def student_menu():
    while True:
        print("""
==== Student Management ====
1. Add Student
2. Remove Student
3. Search Student
4. View All Students
5. Student Average
6. Back
""")
        c=input("Choice: ")
        if c=="1": add_student()
        elif c=="2": remove_student()
        elif c=="3": search_student()
        elif c=="4": view_students()
        elif c=="5": student_average()
        elif c=="6": break
        else: print("Invalid choice.")

def grade_menu():
    while True:
        print("""
==== Grade Management ====
1. Add Grade
2. Update Grade
3. Delete Grade
4. Back
""")
        c=input("Choice: ")
        if c=="1": add_grade()
        elif c=="2": update_grade()
        elif c=="3": delete_grade()
        elif c=="4": break
        else: print("Invalid choice.")

def stats_menu():
    while True:
        print("""
==== Class Statistics ====
1. All Student Averages
2. Class Average
3. Topper
4. Highest Grade
5. Lowest Grade
6. Back
""")
        c=input("Choice: ")
        if c=="1": all_student_averages()
        elif c=="2": class_average()
        elif c=="3": topper()
        elif c=="4": highest_grade()
        elif c=="5": lowest_grade()
        elif c=="6": break
        else: print("Invalid choice.")

def login():
    print("===== ADMIN LOGIN =====")
    u=input("Username: ")
    p=input("Password: ")
    return admins.get(u)==p, u

def main():
    ok,user=login()
    if not ok:
        print("Invalid username or password.")
        return
    print(f"\nWelcome, {user}!")
    while True:
        print("""
=========== GRADE CENTRAL ===========
1. Student Management
2. Grade Management
3. Class Statistics
4. Exit
""")
        c=input("Choice: ")
        if c=="1": student_menu()
        elif c=="2": grade_menu()
        elif c=="3": stats_menu()
        elif c=="4":
            print("Thank you!")
            break
        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()
