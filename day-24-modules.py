'''
from datetime import date,time,datetime,timedelta

t=date.today()

print(t)
print(t.year)
print(t.month)
print(t.day)
print(t.weekday())
print(t.isoweekday())

from datetime import date,time,datetime,timedelta
#print(date(2026,2,1))

#print(time(21,59,50))


from datetime import date,time,datetime,timedelta

n=datetime.now()
print(n.year)
print(n.month)
print(n.day)
print(n.hour)
print(n.minute)
print(n.second)



from datetime import date,time,datetime,timedelta
n=datetime.now()

print(n.strftime('%Y/%m/%d'))
print(n.strftime('%y/%m/%d'))
print(n.strftime('%y/%m/%d %H:%M:%S'))
print(n.strftime('%y/%m/%d %I:%M:%S %p'))
print(n.strftime('%a %y/%m/%d %I:%M:%S %p'))
print(n.strftime('%A, %d %b %Y %I:%M:%S %p'))
print(n.strftime('%A, %d %B %Y %I:%M:%S %p'))


from datetime import date,time,datetime,timedelta
n=datetime.now()
d=date.today()

a7=d+timedelta(days=20)
#a7=d-timedelta(days=7)
#print(a7)

a15=n+timedelta(minutes=15)
print(a15)

'''



























