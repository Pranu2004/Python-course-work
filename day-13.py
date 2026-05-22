#patterns
#1
'''
n=int(input())
for row in range(n):
    for col in range(n):
        print('*',end=' ')
    print()

#2
for i in range(5):
    for j in range(i+1):
        print('*',end=' ')
    print()

#3
n=int(input())
for i in range(n):
    for j in range(n-i):
        print('*',end=' ')
    print()

#4
n=int(input())
for i in range(n):
    for sp in range(n-i-1):
        print(' ',end=' ')
    for j in range(i+1):
        print('*',end=' ')
    print()

#5
n=int(input())
for i in range(n):
    for sp in range(i):
        print(' ',end=' ')
    for j in range(n-i):
        print('*',end=' ')
    print()

#6
n=int(input())
for row in range(n):
    for col in range(n):
        print(int(col%2==0),end=' ')
    print()

#7
n=int(input())
for row in range(n):
    for col in range(n):
        print(int(not(col%2==0)),end=' ')
    print()

#8
n=int(input())
for row in range(n):
    for col in range(n):
        print(int((row+col)%2==0),end=' ')
    print()


#9
n=int(input())
for i in range(n):
    for j in range(n):
        if i==0 or i==(n-1) or j==0 or j==(n-1):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

#10
n=int(input())
for i in range(n):
    for j in range(n):
        if i==0 or i==(n-1) or j==0 or j==(n-1) or n//2==i or n//2==j:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
  
#11  Z pattern
n=int(input())
for i in range(n):
    for j in range(n):
        if i==0 or i==(n-1) or i+j==n-1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
 
#12    X pattern
n=int(input())
for i in range(n):
    for j in range(n):
        if i+j==(n-1) or i==j:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
''' 
#13  G pattern
n=int(input())
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or (i==(n-1) and j<=n//2) or (j==n//2 and i>=n//2) or (i==n//2 and j>=n//2)or (j==n//2 and i>=n//2) or (j==n-1 and i==n//2): 
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()











