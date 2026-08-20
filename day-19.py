'''
Functions -->Arguments Usage (variable length arguments)
          -->Keyword variable length arguments (**kwargs)

Exception Handling / scope of variable / Built-in Functions

Exception handling -->It is a mechanism that helps to respond or make the
flow of execution in normal way,without this errors will occur and disrup the
flow of program

common Exceptions -->valeError,TypeError,IndexError,AttributesError,ZeroDivisionError...

syntax:

try:
    #codethat will cause the exception
except Execeptionas e:
    #code will catch the exception
finally:
    #runs irrespective of try/except...
    ....



#basic Exception handling
try:
    #a = 10
    a = int(input("enter the value"))
    result = 20/a
    print(result)
#except Exception as e:
    #print(e)#it returns the message of error
except ValueError:#check by changing case
    print(f'invalid entry enter only integer values')
except ZeroDivisionError:
    print(f'Division by zero is not possiable')
except NameError:
    print(f'check the name of variable properly') 

#similarly if we want to check other Errors -->IndexError,AttributeError
try:
    a = [10,20,30]
    print(a[5])
#except Exception as e:
    #print(e)#returns the message of Error
except IndexError:
    print(f'check the length of list properly and access elements')
except AttributeError:
    print(f'dont rush write the name properly')
    

def sample(*a,**b):
    """Usage of both variable length and keyword variable length args"""
    result = 0
    for i in a:
        if type(i) in (int,float,complex):
            result = result + i
    #print(result)
    #return result
    for key,value in b.items():
        print(f'value is {value}')
        print(f'key is {key}')
        print(f'value is {value}')
    return result
print(sample(2,4,5,'police','codegnan',3.5,
             name="codegnan",
             place="hyd",
             batch="da23"))

#handling exceptions at a time
try:
    a = [10,20,30]
    a.append(24)
    print(a[5])
except (IndexError,AttributeError) as e:
    print(e)
    a = list(map(int,input("Enter").split(',')))
    print(a)

#BMI --> bmi = (weight) / ((height)**2)
#Feet --> 12 inches --> 1 inch -> 2.54cm
while True:
    try:
        weight = int(input("Enter the weight in kgs:"))
        height = float(input("Enter the height in meters:"))
        #write my logical condition
        if weight > 0 and height > 0:
            break #stops the flow of execution of program
            #continue #skips the current iteration and proceed for rmng item
            #print("bye")
        
        else:
            print("Make sure to enter only correct values")
    except ValueError:
            print(f'Make sure to enter weight as integer only,\height also as number')
bmi = ((weight) / (height)**2)
print(bmi)

#Use Exception Handling along with Jumping Statement in Functions BMI Task
'''

#scope of variable --> scope is basically the region/area where it is accesible
#Local Scope,Global Scope
#Global keyword,Enclosing scope(NestedFunctions nonlocal keyword)
'''

#Local scope -->variables defined inside the function accessible inside

def display():
    """Usage of Local scope"""
    name = "codegnan"#Local variable
    print(name)
display()
#print(name) #it raises NameError

#Global scope(variables) -->Defined outside and can be accessible anywhere in the script

place = "Hyderabad"#global variable
def display():
    """usage of local&global scope"""
    name = "codegnan" #local variable
    print(name)
    print(f'{name} is in {place}')
display()
print(place)
'''

















        
