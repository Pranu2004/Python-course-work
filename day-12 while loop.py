'''
#initalization
while cond:
    #update


l=[1,2,0,3,0,2,0,4,5,0,2,0,4,20,2,12,0,45,12]
while 0 in l:
    l.remove(0)
print(l)



i=1
while i<=10:
    print(i)
    i+=1
    

i=100
while i>=2:
    print(i)
    i-=2

#table's code
n=int(input())
i=1
while i<=10:
    print(f'{n}x{i}={n*i}')
    i+=1
  
i=1
while i<=10:
    i+=1
    if i==5:
        break
    print(i)

#sum of digits
n=int(input())
sum=0
while n>0:
    sum+=n%10
    n//=10
print('sum:',sum)   

# factorial
n=int(input())
fact=1
for i in range(1,n+1):
    fact*=i
print(fact)
    

#factors of a number

n=int(input())
for i in range(1,n+1):
    if n%i==0:
        print(i,end=' ')
        
#print next alphabet for a str
n=input()
res=''
for i in n:
    res+=chr(ord(i)+1)
print(res)


#reverse the index of str
n=input()
i=len(n)-1
while i>=0:
    print(n[i],i)
    i-=1


#counting unrepeated char
n=input()
for i in n:
    if n.count(i)==1:
        print(i)
        break
else:
    print('all are repeated multiple times')
'''

#reverse a integer
n=int(input())
res=0
while n>0:
    rem=n%10
    res=res*10+rem
    n//=10
print(res)
    






