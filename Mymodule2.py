
#sample
'''import random
a=random.sample(range(20,40),5)
print(a)'''


#randit():
'''import random
a=random.randint(30,50)
print(a)'''

#choice():
'''import random
a=[10,30,50,20,60,70]
b=random.choice(a)
print(b)'''




#task:

'''import random
while True:
    input("Enter the roll of dice")
    a=random.randint(1,6)
    print(a)
    option=input("roll again? (y/n)")
    if option=="y":
        continue
    elif option=="n":
        break'''

#calendar:
'''import calendar
year=2026
month=7
print(calendar.month(year,month))'''



'''import calendar
year=2026
print(calendar.calendar(year))'''



'''import calendar
year=int(input("Enter the year:"))
month=int(input("Enter the month:"))
print(calendar.month(year,month))'''


#date and time:
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''


'''import time
a=time.time()
print(a)

b=time.localtime(a)
print(b)'''

#print(f"Today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year})

'''print(f"time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")
print(f"day is {b.tm_mday}-{b.tm_wday}-{b.tm_isdst}")'''



#Task:
'''import random
import time
for i in range(10):
    a=random.randint(1000,9999)
    print(a)
    time.sleep(2)'''

    





