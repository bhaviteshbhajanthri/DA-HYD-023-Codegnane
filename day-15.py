'''
sequence --> strings,Lists,Tuples,Sets,Frozenset
mapping--> Dictonory
'''
#sets --> A set is a Unique Collection of objects,Unordered,Mutable,
#Hashing,Unordered,unique,Heterogenous
#set(),{}
a = {}# its an empty dictonary
'''
a = set()
print(type(a))
stud_ids = {123,345,234,564,234}
print(stud_ids)
print(type(stud_ids))
print(len(stud_ids))
#print(stud_ids[2])#TyperError

print(234 in stud_ids)
#print(stud_ids *2)#TypeError: unsupported operand type(s) for *: 'set' and 'int'
#print(stud_ids + stud_ids)#Two sers cannot be Merged

#data = {12,3,4,5,[12,3,4],'bhavitesh'}
#print(data) #No lists inside a set  (hashing technique) Lists are Mutable

data = {12,3,4,5,[12,3,4],'bhavitesh'}
print(data)
print(len(data))
for i in data:
    print(i)
    
'''
#Methods on sets --> add(),update(),remove(),discard(),pop()
names = {'sai','bhavitesh','teja','codegnan'}
print(len(names))
names.add('python')
print(names)
#names.add ('bhavitesh','poll')
#print(names)
names.add(('poll','police'))
print(names)
da_names = {'mani','akash','sai','sonu'}
#Update()  We can update multiple elements (set)
names.update(da_names)
print(names)
print(len(names))
print(da_names)
print(len(names))
da_names.update(names)
print(len(names))
print(len(da_names))

#remove(),discard(),pop(),clear()
da_names.remove('sai')
print(da_names)
#da_names.removal('sai') #KeyError
#discard()will remove an element if its present else it ignores
da_names.discard('codegnan')
'''
da_names.pop()
print(da_names)
print(da_names.pop())
print(da_names)
da_names.clear()
print(da_names)
da_names.add('saira')
print(da_names)
da_names.update(['sai','akash'])
print(da_names)

#Copy()
d = da_names.copy()
print(d)
d.update({'python','codegnan'})
print(d)
print(da_names)
'''
#Mathematical operations -->union(),intersection(),differnce(),symentric_d:
#issubsets(),issupperset(),isdisjoint()

da_23 = {12,23,34,45,23,36}
da_24 = {34,46,47,23}
#event = da_23.union(da_24)
'''event = da_23 | da_24
print(event)
print(len(event))
#common = da_23.intersection(da_24)
common = da_23 & da_24 #&
print(common)
print(len(common))
#print(len(common))
common = da_23.intersection_update(da_24)
print(common)#it returns none
print(da_23)#common elements are finally stored
'''
print(da_23)
print(da_24)

diff = da_23.difference(da_24)
print(diff)
f = da_23 - da_24
print(f)
symm = da_23.symmetric_difference(da_24)
#print(symm)
h = da_23 ^ da_24
#print(h)

#issubset()-->checks for all elements to be present in other set
da_24.remove(46)
da_24.remove(47)

print(da_24.issubset(da_23))
print(da_23.issuperset(da_24))

#isdisjoint() returns false for sets having comman elements
print(da_23.isdisjoint(da_24))






























