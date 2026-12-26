# Phone Management System
class Phone : 
    def __init__(self , brand , model , battery ): 
        self.brand = brand
        self.model = model 
        self.battery = battery 
        def turn_on(self) : 
            print('گوشی روشن شد')
        def turn_off(self) : 
            print('گوشی خاموش شد') 
        def show_spece(self): 
            print("Brand:" , self.brand) 
            print("Model:" , self.model) 
            print("battrey:" , self.battrey) 
brand = input("Brand:") 
Model = input("Mo0del:")  
battrey = input("Battrey:") 
phone1 = Phone(brand , Model , battrey)               
phone1.turn_on() 
phone1.show_specs() 
phone1.trun_off() 
# animal class
class animal : 
    def __init__(self, name , species , age) : 
        self.name = name 
        self.species = species 
        self.age = age 
    
    def make_sound(self) : 
        print("Animal makes a sound !") 
        
    def introduce(self): 
        print(f"my name is {self.name}.") 
        print(f"I am a {self.species}.")
        print(f"I am {self.age} years old.") 
animal1 = animal("Milo" , "cat" , 2) 
animal1.make_sound() 
animal1.introduce() 
# Triangle Geometry calculator  
import math
class Triangle : 
    def __init__(self , a , b , c) :
        self.a = a 
        self.b = b 
        self.c = c 
    def perimeter(self) : 
        return self.a + self.b + self.c 
    def area(self) : 
        s = self.perimeter() / 2 
        return math.sqrt(s*(s - self.a)* (s - self.b)* (s - self.c)) 
a = float(input("Enter side a: ")) 
b = float(input("Enter side b: ")) 
c = float(input("Enter side c: ")) 
Triangle = Triangle(a , b , c) 
print("Perimeter:" , Triangle.perimeter()) 
print("Area:" , Triangle.area()) 
# Temperature converter 
class Temperature : 
    def __init__(self , celsius) : 
        self.celsius = celsius 
    def to_fahrenheit(self) : 
        return (self.celsius * 9/5) + 32 
    def to_kelvin(self) : 
        return self.celsius + 273.15 
    def  show(self) : 
        print("celsius:" , self.celsius) 
        print("fahrenheit:" , self.to_fahrenheit()) 
        print("kelvin:" , self.to_kelvin()) 
celsius = float(input("Enter temperature in celsius: ")) 
temp = Temperature(celsius) 
temp.show() 
# Shopping cart Management System 
class shoppingcart : 
    def __init__(self) : 
        self.items = {} 
    def add_item(self , name , price) : 
        self.items[name] = price 
    def remove_item(self, name) : 
        if name in self.items : 
            del self.items[name] 
        else : 
            print("Item not found !") 
    def total(self) : 
        return sum(self.items.values()) 
    def show_cart(self) : 
        print("shopping cart: ") 
        for name, price in self.items.items() : 
            print(name , ":" , price) 
        print("Number of items:" , len(self.items)) 
        print("Total price:" , self.total()) 
cart = shoppingcart() 
cart.add_item("book", 200) 
cart.add_items("pen", 50) 
cart.add_items("Notbook", 100) 
cart.show_cart() 
cart.remove_items("pen") 
print("After removeing pen:") 
cart.show_cart 
# Student Grade Management System 
class student: 
    def __init__(self , name , age) : 
        self.name = name 
        self.age = age 
        self.grades = [] 
    def add_grade(self, grade) : 
        self.grades.append(grade) 
    def average(self) : 
        if len(self.grades) == 0: 
            return 0 
        return sum(self.grades)/len(self.grades) 
    def introduce(self) : 
        print("name:", self.name) 
        print("age:", self.age) 
        print("Grades:" , self.grades) 
        print("average:" , self.average()) 
name = input("enter student name: ") 
age = int(input("enter student age: ")) 
student1 = student(name , age) 
grade1 = float(input("enter first grade: ")) 
student1.add_grade(grade1) 
grade2 = float(input("enter second grade: ")) 
student1.add_grade(grade2) 
grade3 = float(input("enter third grade: ")) 
student1.add_grade(grade3) 
student.introduce() 

    
    