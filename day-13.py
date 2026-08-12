'''
sequences --> strings,Lists,Tuples,Sets
Mapping --> Dictionary


#Lists --> collection of heterogenous elements(items)
#Lists --> Indexed,ordered,Mutable,Heterogenous,we use [] to store the data

marks = [35,25,21,45]
print(marks)
print(len(marks))
print(type(marks))
print(45 in marks)
#Operations : Indexcing,Slicing,Striding,Membership,Merging,Repetitiom

'''
#Nested List --> A list inside another list

names = ['codegnan',25,4.6,[45,35,25,65],'DA23',34]
print(len(names))
'''
print(names[0])
print(names[3])
print(names[-3])
print(type(names[0]))
print(names[0][:4])#It returns code
print(names[0][4:])
#get the output as Cdga
print(names[0][::2])
names[0]= names[0][::-1]
print(names)

print(names[3])
print(len(names[3]))
print(names[3][2])
#Indexing,Slicing -->Mutable
names[2] = 'Python'
print(names)
#By indexing if we change the elements,lengths of collection will remain same
names[4] = ['codegnan','PFS','JFS','DA','AAA','DS']
print(names)
print(len(names))
print(names[4][0][4:])
'''
names[2:4] = 'Bablu','Bhavitesh','Sai','Teja'
print(names)
#In Slicing whatever elements u pass as per the logic length keeps on increase

#o\p as follows
#['codegnan','25', 'Bablu', 'python', 'sai', 'java', 'DA23', '34']
names[3:6:2] =['python', 'Java',]
print(names)

#list functions  -->append(),insert(),extend(),pop(),remove(),clear()
#index(),count(),copy(),sort(),reverse()

names = ['codegnan','bhavitesh']
#append() -->inserts single element to the end of the list
names.append('data')
#print(names)
#names.append(['analysis','agents'])#TypeError
#print(names)
#append()will always increment the length of lists by 1
#print(names[3])
#print(names[3].append('chatgpt'))#it returns none as append is applicable
#on list not print
print(names)

#extend()--> insert multiple elements to the end of lists
'''
names.extend('analysis')#string will be splitted
print(names)
names.extend(['analysis'])
print(names)
names.extend([45,75,24,56])
print(names)
#names.extend(35,45)TypeError -> as only 1 arugument to be passed...
#print(names)

#inserts wants 2 aruguments (insert,object)-->inserts given object before index
names.insert(1,'python')
print(names)
names.insert(0,'java')
print(names)
#names.insert([1:4],[a,'b',]syntaxError 
print(names)
names.insert(-1,'AAA')
print(names)
'''

#pop(),removal(),clear()
#pop() by default last, else given index
print(names.pop())
print(names)
names.pop(1)
print(names)

#removal() we can removal a specific value
names.extend ([23,14,15])
print(names)

names.remove(14)
print(names)
#names.removal(14)#it raises valueError
del names[1:3]#del keyword will apply permanent changes
print(names)
names.clear()#clear()eill removal all elements and returns empty list
print(names)

      










































































