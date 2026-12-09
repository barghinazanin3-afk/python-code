# Repetition of words
a = input("please Enter sentence :") 
b = {}
c= a.split() 
for d in c:
    if d in b  : 
        b[d] +=1 
    else : 
        b[d] = 1 
print(b) 
print("___" * 30) 
#Audiences
contacts = {"nazi" : "09192711308"} 
while True :
    print("\n1.add contact") 
    print("2.search contact") 
    print("3.Delete contact") 
    print("4.Exit") 
    choise = input("choose an option: ")  
    
    if choise == "1":
        name =input("Enter name:") 
        nambure = input("Enter your nambure:") 
        contacts[name] = nambure 
        print("contact added successfully.") 
    elif choise == "2": 
        name = input("Enter name to search:") 
        if name in contacts :
            print("phone number:", contacts[name]) 
        else :
            print("contact not found!") 
    elif choise == "3" :
        name = input("Enter name to Delete :") 
        if name in contacts :
            del contacts[name] 
            print("contact Delete !") 
        else : 
            print("contact not found!") 
    elif choise == "4" : 
        break 
    else :
        print("Invalid choice!") 
print("contacts:" , contacts) 
print("___" * 30)
#sum of numbars
c = {'a':10 , 'b' : 20 , 'c': 30} 
a = 0
for k,v in c.items():
    a += v 
print(a) 
print("___" * 30) 
# max Numbar
g = {'ali' : 17 , ' sara ' : 19 , 'reza' : 15} 
max_num = 0 
for k,v in g.items() : 
    if v > max_num :
        max_num = v 
        max_key = k 
print(max_key , max_num)
print("___" * 30) 
#Remove duplicate key 
q = {"a" : 1 , "b" : "None" , "c" : 3 , "d" :"None" } 
for k,v in list(q.items()) : 
    if v == "None" :
        del q[k] 
print(q) 
print("___" * 30) 
#print Dictionary 
k = {'ali' : 7 , 'reza' : 10 , 'nazi' : 20 }
for name,nambur in k.items() : 
   print(name , ":" , nambur) 
print("___" * 30) 
#sorting
words = { ' print ' : ' چاپ کردن' , ' input' : ' دریافت ورودی   ' , 'if' :' شرط ' , ' for ' : ' حلقه تکرار ' , ' list' : ' لیست '} 
for k,v in sorted(words.items()): 
    print(k , ':' , v ) 