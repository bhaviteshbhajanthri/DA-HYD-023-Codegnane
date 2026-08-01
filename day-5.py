'''69

marks=int(input("enter the marks"))
if marks>=90:
    print("the grade i A",marks)
elif marks>=80 and marks<90:
    print("the grade i B",marks)
elif marks>=70 and marks<80:
    print("the grade i C",marks)
elif marks>=60 and marks<70:
    print("the grade i D",marks)
elif marks>=0 and marks<60:
    print("the grade is fall")
else:
    print("please enter the invalid marks between 0 and 90")

students marks and grade analyser (if-else)
90-100-->'A'
80-89-->'B'
70-79-->'c'
60-69-->'D'
<60-->Fail
#also -ve cases should not be allowed and marks shoudnt be greater 100

marks=int(input("Enter the marks (1-100):"))
if marks >0 and marks <=100:
    if marks >=90:
        print("User has secured Grade A")
    if marks >=80 and marks<=89:
        print("User has secured Grade B")
    if marks >=70 and marks<=79:
        print("User has secured Grade C")
    if marks >=60 and marks<=69:
        print("User has secured Grade D")
    if marks <60:
        print("User has failed,study again")
else:
    print("Enter only +ve values greater than 0 and less than 100")

#elif keyword--> if-elif-else

if<condition1>:
   statement(s).....
if<condition2>:
   statement(s).....
if<condition3>:
   statement(s).....
   ...........
else
   statement(s).....

marks=int(input("Enter the student marks:")
if marks >100:
elif marks>=90 and marks<=100:
    print("the grade i A",marks)
elif marks>=80 and marks<89:
    print("the grade i B",marks)
elif marks>=70 and marks<79:
    print("the grade i C",marks)
elif marks>=60 and marks<69:
    print("the grade i D",marks)
elif marks>=60 and marks>=0:
    print("User hass failed,study again")
else:
    print("No negative values")

#Voters Eligibility checkcase-->make sure to satisfy all possiable conditions
#>=18 and 100-->Access
#<18-->no of years eligiablity should tell
#negitive values -->not acceptable

age=int(input("Enter the age:"))
if age>=18 and age <=100:
    print('------ User has vote Eligiablity ------')
    print('------ Access Granted ------')
elif age<18 and age >0:
    print('------ user still need to get vote Eligiablity ------')
    print('------ user need to wait for more',(18-age),'yrar(s)------')
else:
    print('------only +ve values and less than 100 Acceptable ------')

#Prefer if-else-else....

#output-->print()-->we can pass any values also use sep and end
#output formatting -->old style formating (using commas)
#% usage (%f,%d),.formate()usage,fstring notation
a,b=7,9
print(a)
print(b)
print(a,b)
name="codegnan";batch="DataAnalysis"
print(name,batch,sep=',')
print(name,batch,sep='------>')
#end='/n',\t-->tab space
print(name,batch,end='\t')
print(a,b)

name='codegnan';age=7;batch='DA-023';place='Hyderabad'
#Usage of comma
print(batch,'is in',name)#Variable and msg to be separated by comma
print(name,'is in',place,'age is',age,'years')
#old style formatting-->%d-->integer,%s-->string,f-->float
salary=24253.256
print("His salary is %d"(salary))
print("His salary is %f"(salary))
print("His Salary is %1f"%(salary))#%1f-->rounding to 1 decimal 
'''






































































   

