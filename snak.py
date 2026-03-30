students=[]
def add_student():
    name=input("enter student name:")
    marks=input("enter student marks:")

    student= {
        "name":name,
        "marks":marks, 
    }   

    students.append(student)

def show_students():
    for s in students:
        print(s["name"],s["marks"])

while True:
    print("1 add student")
    print("2 show students")
    print("3 exit")

    choice = input("enter choice:")

    if choice =="1":
        add_student()

    elif choice =="2":
        show_students()

    elif choice =="3":
        break
    else:
        print("invaild choice")                        