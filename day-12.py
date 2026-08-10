'''
strings --> caseconversions,searching & finding,string testing method,
Replace,space removal
'''
#searching,findings,replacing,joining...
a="Codegnan"
print(len(a))
print(min(a))
print(max(a))
'''
b= a.index('g')#it returns the index position
print(b)
c = a.index('n')#it returns only the first occurance
print(c)
d = a.index('n',6)#it returns the next occurance
print(d)
#e = a.index('n',8)
#print(e)
#f = a.index('t')#value error
#print(f)
g = a. index('n',1,4)
print(g)

#rindex() --> returns last occurance
b = a.rindex('g')
print(b)
c = a.rindex('n')#there 'n' is occuring at 7th index
print(c)
#d = a.rindex('n',8) #it returns valueerror
#print(d)

#count() -->returns the number of items object is repating

print('codegnan'.count('n'))
print('code'.count('w'))#it returs 0 as we dont have 'w' in 'code'
print('caskhjasaksajs'.count('a'))

#find()-->first occurance but it avoid error returns -1 if substring is 
#not found
print('codegnan'.find('r'))#it returns -1

print('codegnan'.find('n'))

print('codegnan'.rfind('n'))

a ="Data"
print(len(a))
for i in a:
    #print(i)
    print(a.count(i),a.index(i))
    

#Replacing,splitting,joining

#strings are immutable (which cannot be modified)
a = 'codegnan'
#a[4] = 's'
print(a.replace('g','s'))
print(a)
a = a.replace('g','s')
print(a)


a = 'code bablu python'
print(len(a))
b = a.split()#by default if we have space it splits (['code', 'bablu', 'python']
print(b)
print(len(b))
c = 'code,bablu,python'
d = c.split()
print(d)
e = c.split(',')
print(e)



#join(iterable) -->concatenate any number of strings

a ='code'
b ='gnan'
print(a.join(b))
print(b.join(a))
print('#'.join('bablu'))
c = a+b
print(c)

#string testing methods(boolean) (it tells (yes) or (no))
#isalpha(),isalnum(),isdigit(),isupper(),islower()...

a = 'codegnan'
print(a.isalnum())#returns true for alphanumeric strings else false
b = 'codegnan'
print(b.isalnum())
print(a.isalpha())#returns true only for alphabets
print(a.isdigit())#return true only for digit string
print('9553794367'.isdigit())
print('2345'.isnumeric())#this has upper edge (numbers,fractions,romans)
print('codegnan'.startswith('c'))
print('codegnan'.startswith('g'))
print('codegnan'.startswith('g',4))
print('codegnan'.endswith('f'))


print('codegnan'.islower())#return True for all lowercase
print('COdegann'.isupper())#return True for all uppercase
print('codegnan python'.istitle())


#space removal --> strip()(removes leading and trailing spaces)

a = 'codegnan'
print(a.strip())
b = input("Enter the string:").strip().lower()
print(b)

'''
print('234'.zfill(4))
print('234'.zfill(7))



























































































































