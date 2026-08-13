'''
Lists,Tuples...

#Lists -->Mutable,Ordered,Heterogenous

#index(),count(),copy(),sort(),reverse()

details = ['codegnan',7,2018,'Hyderabad']
print(len(details))
print(details.index(7))
print(details.index('codegnan'))
details.extend([7,21,45,21])
print(details.index(21))#it returns first occurance
print(details.index(21,6))
#print (details.index9'python')) #ValueError

print(details.count(21))
print(details.count('python')) #it returns 0 as we dont have it
'''
data = ['codegnan','bhavitesh','python','java']#input
#output should be as follows
'''
0 = codegnan
1 = bhavitesh
2 = python
3 = java

for obj in data:
    print(data.index(obj),':',obj)

for obj in range(len(data)):
    print(obj,':',data[obj])

#copy() -->shallow copy of the given collection 

new = data.copy()
print(new)
print(type(new))
print(len(data))

new[2] = 'Agentic AI'
print(new)
print(data)

data.append('bhavitesh')
print(data)
print(new)

data = [1,4,5,[21,34,45],23]
print(data)
new = data.copy()
print(new)

new[3][2] = 'Agents' #whenever we make changes in nested list original will also be effected
print(new)
print(data)

new[1] = 'python'
print(new)
print(data)


marks = [14,24,-45,27,35]
print(marks)
#print(marks.sort())#returns none
#print(marks)#returns in ascending order
#marks.sort(reverse = True) #returns in Decending order...
#print(marks)
marks.insert(2,'code')
#marks.sort()
#reverse()--> retuns in reverse order
marks.reverse()
print(marks)
print(marks[::-1])

#type(),len(),max(),min(),print()

print(sorted('codegnan'))#returns list in ascending order
#print(sorted(['code','23',34,45]))#raise Error


#Tuples-->Tuples are Indexe,Ordered,Heterogenous,Immutable Collection
#dimensions,coordinates,database records,we prefer () for tuple notation

a = ()
print(type(a))
print(len(a))

dimensions = 1.5,2.5
print(dimensions)
print(type(dimensions))
print(len(dimensions))
'''
#operations -->Indexing,Slicing,Striding,Membership,Merging,Repetiton
'''
courses = ('PFS','JFS',('DA','DS'),'AgenticAI',[100,6,6])
print(courses)
print(len(courses))

print(courses[-2][-2:])
#courses[2] = 23 #Tupples are Immutable
courses[-1].append('codegnan') #We can make any modifications inside list
print(courses)

print('PFS' in courses) #Membership
d = courses * 2 #repetition
print(d)
e = courses + (2,3,4,5)#Merging
print(e)

#Tuples Immutable -->count(),index()
print(courses.index('AgenticAI')) #returns first occurance
print(courses.count('Agents'))

#print(courses.sort())#AttributeError --> sort()is in lists not in Tuples

print(sorted(courses[-1]))
#print(sorted(courses))#as we have mixed type

#TypeCasting
d = tuple(sorted([23,12,3,4,5]))
print(d)


#accept group of integers spacesseparated
a,b = map(int(,input("Enter the values").split())
print(a,b)'''

a = tuple(map(int,input("enter the values").split(',')))
print(a)
print('9+4')
#eval()function can take any kind of input
print(eval('9+4'))

a = eval(input("Enter a list:"))#in this case u can exactly enter data as 
print(a)
print(type(a))

      


          

