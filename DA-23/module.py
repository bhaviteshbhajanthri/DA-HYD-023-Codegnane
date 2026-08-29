import aug29
print(dir(aug29))
'''print(type(aug29.details))
print(type(aug29.greeting))

print(aug29.greeting())
print(aug29.details)
#we can access functions/datatypes using . operator

aug29.details['subjects'] = ['Python','SQL','EDA','PowerBI','Excel']
print(aug29.details.keys())

#we can use from keyword to access desired methods/datatypes
from aug29 import details
print(details)
#print(greeting()) as we did not import it raises NameError

details['subjects'] = ['Python','SQL','EDA','PowerBI','Excel']
print(details)

#we want to access group of methods/datatypes we can use comma
from aug29 import details,greeting
print(greeting())
print(details)

#you want to access all functions from a moduel at a time
# * is recommened only for user defined modules
from aug29 import *
print(details)
print(greeting())

#Aliasing means --> we use as keyword as shortcut for original file and for example (a name calling in a short name/pet name/nick name)
import aug29 as mod
print(mod.details)'''

#we will work on some built-in modules --> random, math
import random
import time

#random module --> get random number generation,random text
print(dir(random))
#OTP generator
#print(random.randint(1,10))
'''for i in range(5):
    print(random.randint(1000,9999)) # 1000 is the start limit & 9999 is endlimit
    time.sleep(5)#delay execution sleep(seconds)

print(random.random()) #returns a float value of random

details = ['A long back','Once upon a time','Apatloo','Ten years']
print(random.choice(details))
'''


#math moduel -->Mathemetical constants,log,exp,trignometric

import math
#print(dir(math))
print(math.ceil(4.5))#it returns the next highest value
print(math.floor(4.78))
print(math.factorial(5))
print(math.pi)
print(math.gcd(5,3)) # it returns Greatest Common Divisor
print(math.trunc(4.35))










