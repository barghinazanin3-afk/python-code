# car 
def car( brand , model , date = None ) : 
    print(f"car brand :{brand}\ncar model : {model}") 
    if date is not None : 
       print(f"car daet : {date} ")
#book information 
def book_info( title , auther ) :
    result = (f"book title :{title}\nbook auther : {auther}") 
    return result 
print(book_info("python" , "Eric Matthes")) 
# A welcom program for someone 
def welcom(name , family): 
    return f"hello {name} {family}!" 
name = input("Enter your name : ") 
if name == "q" : 
    print("Ended")
else : 
    family = input("Enter your family : ") 
    print(welcom(name , family)) 
# introduction to the Animal 
def animal(name , animal_type = "cat") :
    print(f"animal name :{name}\nanimal_type :{animal_type}") 
# Order Transfer 
orders = ["Pizza" , "Burger" , "pasta"] 
completed_orders = [ ] 
def transfer_order(orders , completed_orders) : 
    while orders : 
        order = orders.pop(0)  
        completed_orders.append(order) 
        print("Preparing : " , order) 
    print(completed_orders) 
transfer_order(orders, completed_orders) 
#creating a Student Profile 
def build_student(first_name , last_name , **kwargs) : 
    student = {"first name" : first_name , "last name" : last_name} 
    student.update(kwargs) 
    return student 
first = input("Enter your first name :") 
last = input("Enter your last name :") 
info = input("Extra info (optional) : ") 
if info :
    key , value = info.split() 
    print(build_student(first , last , **{key : value})) 
else : 
    print(build_student(first , last)) 
# Student Registration System 
def build_student(first_name , last_name , major , age): 
    student = {"first_name" : first_name , "last_name" : last_name , "major" : major , "age" : age } 
    return student 
students = [] 
while True : 
    first_name = input("Enter first name: ") 
    if first_name == "q" :
       break 
    else : 
        last_name = input("Enter last name :") 
        major = input("Enter major :") 
        age = int(input("Enter age :")) 
        student = build_student(first_name , last_name , major , age) 
        students.append(student) 
for number , student in enumerate(students , start=1 ) : 
    print(number , student) 

    