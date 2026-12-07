# identifying divisible numbers 
m = int(input("please Enter a namber : ") )
if m %15 == 0 : 
    print ("fizzbuzz")    
elif m %3 == 0 : 
    print("fizz")
elif m %5 == 0 : 
    print("buzz") 
else : 
    print(m)
print("__" * 30)  
#poll    
while True : 
  name = input(" Enter your name: ") 
  book = input("please Enter your favorite book :") 
  person = {"name" : name , "favorit book " : book } 
  print( person) 
  print(name + " loves reading " + book)
  n = input("is there anyone else ?(yes/no):") 
  if n.lower() == "no": 
      print("ok.Goodbye") 
      break
print("__" * 30) 
#shopping management 
shopping_cart = ['milk' , 'breed' , 'eggs' , 'apple']
purchasing_items = [ ]  
for k in shopping_cart:
    purchasing_items.append(k) 
    print("purchasing :" , k) 
print("purchasing :" , purchasing_items)    
print("__" * 30) 
#proper names
users = [ 'admin' , 'john' , 'sara' , 'mike'] 
user_info = { } 
while True :     
    d = input("Enter your name :") 
    if d.lower().strip() == "exit": 
        print("program finished!")
        break
    if d in users : 
      l =input("how old are you ?")
      h =input("where do yoe live ?") 
      user_info [ d ]= {"name" : d , "age" : l , "place of residence " : h}
      print(user_info)
    else :
        print("user not found!")  
print("All users information:\n") 
print(user_info)

    
