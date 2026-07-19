#recursion eg:
'''
1.
def p_n(n):
    if n==0:
        return
    p_n(n-1)
    print(n,end=' ')
n=int(input())
p_n(n)


2.
def r_n(n):
    if n==0:
        return
    print(n,end=' ')
    r_n(n-1)
    
n=int(input())
r_n(n)

3.
def n_num(n):
    if n==0:
        return 0
    return n+ n_num(n-1)
n=int(input())
print(n_num(n))

4.
def fact(n):
    if n==0 or n==1:
        return 1
    return n*fact(n-1)
n=int(input())
print(fact(n))

5.
def r_s(s):
    if s=='':
        return s
    return s[-1]+r_s(s[:-1])
s=input()
print(r_s(s))

6.
def fibonacci(n):
    if n==0:
        return 0
    elif n==1:
        return 1
    return fibonacci(n-1)+fibonacci(n-2)
n=int(input())
print(fibonacci(n))

7.
def sum_d(n):
    if n==o:
        return 0
    return (n%10)+sum(n//10)
n=int(input())
print(sum_d(n))

8.
def count(n):
    if n<10:
        return 1
    return 1+count(n//10)

n=int(input())
print(count(n))

9.
def power(x,n):
    if n==0:
        return 1
    return x*power(x,n-1)

x=int(input())
n=int(input())
print(power(x,n))

10.
def gcd(a,b):
    if b==0:
        return a
    return gcd(b,a%b)
a=int(input())
b=int(input())
print(gcd(a,b))

11.
def find_max(arr):
    if len(arr)==1:
        return arr[0]
    max=find_max(arr[1:])
    if arr[0]>max:
        return arr[0]
    else:
        return max

arr=list(map(int,input().split()))
print(find_max(arr))

12.
def is_palindrome(arr):
    if len(arr) <= 1:
        return True
    if arr[0] != arr[-1]:
        return False
    return is_palindrome(arr[1:-1])

arr = list(map(int, input().split()))
print(is_palindrome(arr))

13.
def binary_search(arr, low, high, target):
  
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid

    elif target < arr[mid]:
        return binary_search(arr, low, mid - 1, target)

    else:
        return binary_search(arr, mid + 1, high, target)

arr = list(map(int, input().split()))
target = int(input())

result = binary_search(arr, 0, len(arr) - 1, target)

if result != -1:
    print("Index", result)
else:
    print("Not Found")

14.
def sum_list(arr):
    if len(arr) == 0:
        return 0
    return arr[0] + sum_list(arr[1:])

arr = list(map(int, input().split()))
print(sum_list(arr))

15.
def count_occurrences(arr, x):
    if len(arr) == 0:
        return 0
    if arr[0] == x:
        return 1 + count_occurrences(arr[1:], x)
    else:
        return count_occurrences(arr[1:], x)
arr = list(map(int, input().split()))
x = int(input())
print(count_occurrences(arr, x))

16.
def permutations(s, answer=""):
    if len(s) == 0:
        print(answer)
        return
    for i in range(len(s)):
        ch = s[i]
        remaining = s[:i] + s[i+1:]

        permutations(remaining, answer + ch)
s = input()
permutations(s)

17.
def replace_char(s, old, new):
    if s == "":
        return ""
    if s[0] == old:
        return new + replace_char(s[1:], old, new)
    else:
        return s[0] + replace_char(s[1:], old, new)
s = input()
old = input()
new = input()
print(replace_char(s, old, new))

18.
def decimal_to_binary(n):
    if n == 0 or n == 1:
        return str(n)
    return decimal_to_binary(n // 2) + str(n % 2)

n = int(input())
print(decimal_to_binary(n))

19.
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])
s = input()
print(is_palindrome(s))
'''
20.
def first_index(arr, x, index=0):
 
    if index == len(arr):
        return -1
    if arr[index] == x:
        return index
    return first_index(arr, x, index + 1)
arr = list(map(int, input().split()))
x = int(input())
print(first_index(arr, x))



