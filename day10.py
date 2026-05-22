'''
control statements
-------------------
1.Iteration
2.repitation



for loop for known values
while loop for unknown until condition meet

for var in seq:
    #stmts
--> str,list,tuple,set dict,range()

enumarate is used for find complete index
enumerator finds index,key,value
#while loop
for i in range(start,stop,step):

using sets in enumerators does not have any indexing
we can find index without enum in sets



#break:
execute code until condition meet 
'''

pin=1234
for i in range(5):
    entered_pin=int(input("enter the pin: "))
    if entered_pin==pin:
        print('unlock the phone')
        break
    else:
        print('invalid pin')
else:
    print('try after 60 secs.')
        
