# creating a list of dictionaries and modifying their values based on a condition , then counting the number of colors.
alines = [ ] 
for i in range(3) : 
    aline = {'color' : 'green' , 'score' : 5 , 'speed' : 'slow' } 
    alines.append(aline) 
for s in alines :
    if s['color'] == 'green' :
       s['color'] = 'yellow' 
    if s['score'] == 5 :
       s['score'] = 10 
    if s['speed'] == 'slow' :
       s['speed'] = 'average' 
for d in alines : 
    if d['color'] == 'yellow' :
       d['color'] = 'red '
    if d['score'] == 10 :
       d['score'] = 15 
    if d['speed'] == 'average' :
       d['speed'] = 'fast ' 
print(alines) 
t = { }
for d in alines: 
    v = d['color'] 
    if v in t : 
        t[v] += 1 
    else :
        t[v] = 1 
print(t)
print('___' * 30) 
#working with dictionaries and lists to manage pizza information and categorize programming languages used by individuals.
pizza = {'dough' : 'thick' , 'ingredients' : ['cheese' , 'mushroom' , 'pepper' , 'olive']} 
for i in pizza['ingredients'] : 
    print(i) 
order_summary = {'dough' : pizza['dough'] , 'ingredients_count' : len(pizza['ingredients'])} 
print(order_summary)
print('___' * 30)    
#programming language survey with Duplicate languages
people = {'ali' : ['python' , 'java'] , 'sara' : ['python' , 'c++'] , 'reza' : ['java' , 'python']} 
languages = set() 
for values in people.values() : 
    for lang in values :
        languages.add(lang) 
print(languages) 
new_dict = { } 
for name , values in people.items() : 
    for lang in values : 
        if lang not in new_dict :
            new_dict[lang] = [ ]
        new_dict[lang].append(name) 
print(new_dict)
print('___' * 30) 
#Designing a phone book with the ability to add , search and delete contacts 
phonebook = { } 
commands = ["add ali 0912" , "add sara 0935" , "add ali 0913" , "get ali" , " get raza" , "remove sara " , "get sara "] 
for command in commands : 
    parts = command.split() 
    action = parts[0] 
    name = parts[1] 
    if action == "add" : 
        number = parts[2] 
        if name not in phonebook : 
            phonebook[name] = [ ] 
        phonebook[name].append(number) 
    elif action == "get" : 
        if name in phonebook :
            print(phonebook[name]) 
        else :
            print("Not found") 
    elif action == "remove" : 
        if name in phonebook :
            del phonebook[name] 
        else : 
            print("was not") 
print(phonebook)
        
        
        
