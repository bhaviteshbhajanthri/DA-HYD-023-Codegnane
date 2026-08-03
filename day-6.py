'''
#control statement --> control of flow of execution of the program
                   --> conditional statements --> if,elif,else...
                   --> Repetition statements(Loops) --> for,while (for with else)
                                                            (while with else)
                   --> Jumping statements --> break,continue,pass
'''
#Loops --> loops helpful for repetition (Automative tasks)
#for keyword will be helpful to iterate over a sequence / range 
#syntax for (For Keyword):
'''
for <temparory_var> in sequence/range:
     statements(s)....
     .......

#range(start,stop,step)
#by default range picks 0 as start value
for i in range(10):
    print(i)
#In above case we got 10 iterations
for i in range(1,10):
    #if i > 5:
        #print(f'value of i is -->{i}')
    #Now i want to get only even numbers with above conditions
    if i > 5 and i%2 ==0:
       print(f'final value of i is --> {i}')
       '''
#range(start,stop,stop,) -->here step -->interval...
for i in range(1,10,2):
    print(i)
    print("Done")
