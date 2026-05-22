'''
#1
for i in range(5):
    for j in range(5):
        print('*',end='')
    print()
#2
for i in range(3):
    for j in range(5):
        print('*',end='')
    print()

#3
n=int(input())
for i in range(n):
    for j in range(i+1):
        print('*',end='')
    print()
  
#4
n=int(input())
for i in range(n):
    for j in range(n-i):
        print('*',end='')
    print()

#5
n=int(input())
for i in range(n):
    for j in range(i+1):
        print(i+1,end='') 
    print()
  
#6
n=int(input())
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end='')
    print()

#7
n=int(input())
c=1
for i in range(n):
    for j in range(i):
        print(c,end='')
        c+=1
    print()
 
#8
n=int(input())
for i in range(1,n+1):
    for j in range(i):
        print(chr(65+j),end=' ')
    print()

#9
for i in range(5):
    print('*')

#10
for i in range(4):
    print('*',end='')
   
#11

n=int(input())
for i in range(1,n+1):
    print(' ' * (n-i),end='')
    print('*'*(2*i-1))

#12

n = int(input())
for i in range(n, 0, -1):
    print(' ' * (n - i), end='')
    print('*' * (2 * i - 1))
 
#13
n=int(input())
for i in range(1,n+1):
    print(' ' * (n-i),end='')
    print('*'*(2*i-1))
for i in range(n, 0, -1):
    print(' ' * (n - i), end='')
    print('*' * (2 * i - 1))
    
#14  
n = int(input())
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
  
#15
rows = int(input())
cols = int(input())

for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()

#16
n = int(input())

for i in range(1, n + 1):
    for j in range(1, i + 1):
        if j == 1 or j == i or i == n:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()


'''
#18

n = int(input())

for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print(j, end='')
    print()


    
