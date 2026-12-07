#making and printing the list
a = [ 1 , 2 , 3 , 4 , 5 ] 
print(a) 
for value in range (1,6):
    print(value) 
print('----'*30)  
#the first and last element 
b = [ 'nazi' , 'fati' , 'mina' , 'tina'] 
print(b[0:1]) 
print(b[-1 :])
print ("---" *30) 
#the length of the list
c = [ "a" , "b" , "c"] 
print("L:" , len(c)) 
print("---" *30) 
#add to list
numbers = [ 1, 2 , 3] 
numbers.append(4) 
print(numbers) 
print ("---" *30)
#Delete from the list
del numbers[-2] 
print(numbers) 
print ("---" *30) 
#sum of two prime numbers 
d = numbers[0] + numbers[1] 
print(d)
print ("---" *30) 
#checking the presence of the element 
m = [ 2 , 4 , 6 , 8 , 10] 
if 8 in m : 
    print("ok") 
else : 
    print(not"ok")
print ("---" *30)  
#empty list
h = [ ] 
h.append(3) ; h.append(6) ; h.append(9)
print(h)
print ("---" *30)  
#the sum of the numbers in the list
k = [ 10 , 20 , 30 , 40 , 50]
t = 0 
for f in k:
    t += f 
print(f"avg : {t}") 
print ("---" *30) 
#printing numbers greater than ten
q = [ 5 , 15 , 8 , 20 , 3] 
for y in q:
    if y > 10 :
        print(y)
print ("---" *30)    
g = [ 1 , 2 , 3] 
o = [ 4 , 5 , 6] 
print(g + o)