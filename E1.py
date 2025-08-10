
""" 1.
def is_isom(s, t):
    if len(s) != len(t):
        return False

    map_s_to_t = {}
    mapped_chars = set()

    for ch_s, ch_t in zip(s, t):
        if ch_s in map_s_to_t:
            if map_s_to_t[ch_s] != ch_t:
                return False
        else:
            if ch_t in mapped_chars:
                return False
            map_s_to_t[ch_s] = ch_t
            mapped_chars.add(ch_t)

    return True

# Test cases
test_cases = [
    ("egg", "add"),       # True
    ("foo", "bar"),       # False
    ("paper", "title"),   # True
    ("fry", "sky"),       # True
    ("apples", "apple")   # False
]

for s, t in test_cases:
    print(f"{s} -> {t} : {is_isom(s, t)}")



2

def sumsquare(l):
    odd_sum = 0
    even_sum = 0
    for num in l:
        if num % 2 == 0:
            even_sum += num ** 2
        else:
            odd_sum += num ** 2
    return [odd_sum, even_sum]

# Get input from user
n = int(input("Enter the number of elements: "))
l = []

for _ in range(n):
    ele = int(input("Enter the element : "))
    l.append(ele)

# ✅ Pass the list 'l' to the function (not 1!)
result = sumsquare(l)
print("Output:", result)



def most_words_in_string(sentences):
    max_words = 0
    for sentence in sentences:
        word_count = len(sentence.split())
        if word_count > max_words:
            max_words = word_count
    return max_words
sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
   
    ]
print(most_words_in_string(sentences))



4.

def is_palindrome(x):
    if not isinstance(x,int) or x < 0:
        return False
    x_str = str(x)
    return x_str == x_str[::-1]

test_cases = [121,111,90,3221,"dhard",151]
for x in test_cases:
    print(f"input: {x} -> Output: {is_palindrome(x)}")




5.

def climb(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    a , b = 1,2
    for i in range(3,n+1):
        total = a + b
        a, b = b, total
    return b
print(climb(1))
print(climb(2))
print(climb(3))
print(climb(4))
print(climb(5))


6.
def leapyear(year):
    if not isinstance(year,int) or year <= 0:
        print("Invalid year , or enter a positive integer.")
        return
    if year % 400 == 0:
        print("yeahh baby that's Leap year")
    elif year % 100 == 0:
        print("No bby its not leap year")
    elif year % 4 == 0:
        print("yes bby its leap year")
    else:
        print("not leap year")

try:
    year = int(input("enter the year:"))
    leapyear(year)
except ValueError:
    print("Invaild input")


7.

def pattern(n):
    for i in range(1,n+1):
        print(' ' *(n-i)+' ' .join(str(j)for j in range(i,0,-1)))
try:
    n = int(input("enter the number:"))
    if n > 0:
        pattern(n)
    else:
        print("enter a num  > 0")
except:
    print("invalid input")

8.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def mergeTwoLists(list1, list2):
    dummy = ListNode()
    tail = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    tail.next = list1 or list2
    return dummy.next

# Helper: Convert Python list → Linked List
def build_linked_list(arr):
    dummy = ListNode()
    curr = dummy
    for num in arr:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next

# Helper: Print Linked List
def print_linked_list(head):
    while head:
        print(head.val, end=' → ')
        head = head.next
    print("None")

# 🔸 Test case
list1 = build_linked_list([1, 2, 4])
list2 = build_linked_list([1, 3, 4])

merged = mergeTwoLists(list1, list2)
print_linked_list(merged)




9.

def profit(prices):
    n = len(prices)
    if n == 0:
        return 0

    left_profit = [0] * n
    right_profit = [0] * n

    # Left to Right pass
    min_price = prices[0]
    for i in range(1, n):
        min_price = min(min_price, prices[i])
        left_profit[i] = max(left_profit[i - 1], prices[i] - min_price)

    # Right to Left pass
    max_price = prices[-1]
    for i in range(n - 2, -1, -1):
        max_price = max(max_price, prices[i])
        right_profit[i] = max(right_profit[i + 1], max_price - prices[i])

    # Final loop to calculate max total profit
    max_total_profit = 0
    for i in range(n):
        total = left_profit[i] + right_profit[i]
        max_total_profit = max(max_total_profit, total)

    return max_total_profit
test_cases = [
    [7, 1, 5, 3, 6, 4],            # Output: 7
    [7, 6, 4, 3, 1],               # Output: 0
    [10, 22, 5, 75, 65, 80],       # Output: 87
    [2, 30, 15, 10, 8, 25, 80],    # Output: 100
    [10, 22, 5, 75, 65, 80],       # Output: 87
]

for i, prices in enumerate(test_cases, 1):
    result = profit(prices)
    print(f"Test Case {i}: Max Profit = {result}")



10.

from itertools import permutations
def comb(number):
    digits = list(str(abs(int(number))))
    perms = set(permutations(digits))
    for p in sorted(perms):
        print(''.join(p))
test_inputs = ['123']
for num in test_inputs:
    print(f"\nCombinations for {num}:")
    comb(num)


11.

def good_pairs(nums):
    count = 0
    freq = {}
    for i in nums:
        if i in freq:
            count += freq[i]
            freq[i] += 1
        else:
            freq[i] = 1
            return count
test_cases = [
    [1, 2, 3, 1, 1, 3],
    [1, 1, 1, 1],
    [1, 2, 3],
    [4, 5, 1, 3, 7],
    [1, 2, 2, 3]
]

for nums in test_cases:
    print(f"Input: {nums} → Good Pairs: {good_pairs(nums)}")


12.
A = int(input("Enter value of A: "))
B = int(input("Enter value of B: "))


print(" Using temp variable")
temp = A
A = B
B = temp
print(f"After Swapping: A = {A}, B = {B}")


13.Factors of number


def factors(d):
    if d == 0:
        print("bye bro")
    elif d < 0:
        print("sry bro")
    else:
        count = 0
        for i in range(1, d + 1):
            if d % i == 0:
                count += 1
        print(f"Number of factors of {d}: {count}")

try:
    a = int(input("Enter the value: "))
    factors(a)
except ValueError:
    print("invalid")


14.
1
1 2
1 2 3
1 2 3 4
11 2 3 4 5

n = int(input("enter the number"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j, end='')
    print()


15.COMPOSITE NUMBER

a= int(input("enter the number"))
b= int(input("enter the number"))
start = min(a,b)+1
end=max(a,b)
for num in range(start,end):
    if num > 1:
        for i in range(2,num):
            if num % i == 0:
                print(num, end=',')
                break


16.MEAN MODE MEDIAN
from statistics import mean,mode,median
data = [16, 18, 27, 16, 23, 21, 19]
data_sort=sorted(data)
mean =round(mean(data),2)
median=round(median(data),2)
mode=round(mode(data))
print(data_sort)
print(mean)
print(mode)
print(median)5 


17.PALINDROM
s = "Dare"
cleaned = ""
for char in s:
    if char.isalnum():
        cleaned+=char.lower()
        is_palindrome=cleaned==cleaned[::-1]
print("The  palindrome",is_palindrome)




18.GCD AND LCM
import math
def cal_gcd(a,b):
    return math.gcd(a,b)
def cal_lcm(a,b):
    if a == 0 or b == 0:
        return 0
    else:
        return abs(a*b)//math.gcd(a,b)
try:
    num1 = int(input("enter the number"))
    num2 = int(input("enter the number"))
except ValueError:
        print("Invalid")
else:
    gcd_result =cal_gcd(num1,num2)
    lcm_result =cal_lcm(num1,num2)
print(f"the gcd of {num1}and{num2}is {gcd_result}")
print(f"the lcm of {num1}and{num2}is {lcm_result}")

19.patterm fractional

rows = int(input("Enter the number of rows: "))

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(f"0.{j}", end=" ")
    print()



20.ARRAY how many elements are small




def smallnum(nums):
    result = []
    for i in range(len(nums)):
        count = 0
        for j in range(len(nums)):
            if i != j and nums[j]<nums[i]:
                count += 1
        result.append(count)
    return result
nums1 = [8, 1, 2, 2, 3]
print("Input:", nums1)
print("Output:", smallnum(nums1))



21.EMPOLYEE SALARY AND HIKE


grade = input("Enter the grade of the employee: ").upper()
salary = float(input("Enter the employee salary: "))

bonus = 0

if grade == "A":
    bonus = 0.05 * salary      # 5% bonus for grade A
elif grade == "B":
    bonus = 0.10 * salary      # 10% bonus for grade B
else:
    bonus = 0                  # Invalid grade: no bonus


if salary < 10000:
    bonus += 0.02 * salary

total = salary + bonus

print(f"Salary={salary}")
print(f"Bonus={bonus}")
print(f"Total to be paid:{total}")



22,operation  user choice


x=int(input("enter x:"))
n=int(input("enter y:"))

print("Choose operation:")
print("1. Power (X^N)")
print("2. Add (X+N)")
print("3. Subtract (X-N)")
print("4. Multiply (X*N)")
print("5. Divide (X/N)")
choice = int(input("Enter your choice (1-5): "))
if choice == 1:
    result = x ** n
    print(f"Pow({x},{n}) = {result}")
elif choice == 2:
    result = x + n
    print(f"Add({x},{n}) = {result}")
elif choice == 3:
    result = x - n
    print(f"Sub({x},{n}) = {result}")
elif choice == 4:
    result = x * n
    print(f"Mul({x},{n}) = {result}")
elif choice == 5:
    if n == 0:
        print("Cannot divide by zero.")
    else:
        result = x / n
        print(f"Div({x},{n}) = {result}")
else:
    print("Invalid choice.")



23.ROBERTS MATH CHCEK


a , b = map(int,input("enter two number : ").split())

total = a+b
product = a*b

if total != 0 and product % total == 0:
    print("YEAH BABY")
else:
    print("NAH BABY")


24.BACKTRACKING IN PYTHON



def genp(n):
    result = []
     
    def backtrack(current,open,close):
        if len(current) == 2 * n:
            result.append(current)
            return
        if open < n:
            backtrack(current + "(",open + 1,close)
        if close < open:
            backtrack(current + ")", open, close + 1)
    if n <= 0:
            return []
    backtrack("", 0,0)
    return result
    
print(genp(3))


25.Phone number plus letter combination

def lc(digit):
    if not digit:
        return[]
    phone_map = {
        "2": 'abc',
        "3": 'def',
        "4": 'ghi',
        "5": 'jkl',
        "6": 'mno',
        "7": 'pqrs',
        "8": 'tuv',
        "9":  'wxyz'
    }
    result = []
    def backtrack(index,current):
        if index == len(digit):
            result.append(current)
            return
        for letter in phone_map[digit[index]]:
            backtrack(index+1,current + letter)
    backtrack(0, "")
    return result
print(lc("47"))



26.FIZZBUZZ

n = int(input("enter the number"))  # ✔️ Gets number from user
ans = []                            # ✔️ Empty list to store results

for i in range(1, n + 1):           # ✔️ Loop from 1 to n
    if i % 15 == 0:                 # ✔️ Divisible by both 3 and 5
        ans.append("FizzBuzz")
    elif i % 3 == 0:                # ✔️ Divisible by 3
        ans.append("Fizz")
    elif i % 5 == 0:                # ✔️ Divisible by 5
        ans.append("Buzz")
    else:                           # ✔️ Not divisible by 3 or 5
        ans.append(str(i))

print(ans)                          # ✔️ Print the final list




1.SQUARE ROOT


n = 4
result = n ** 0.5
print(result)


2.AREA OF TRIANGLE

b = int(input("enter the number "))
h = float(input("enter the number "))
area = 0.5*b*h
print(area)

3.SWAP NUMBERS

a=int(input("enter the number"))
b=int(input("enter the number"))
temp = a
a = b
b =temp
print("after swapping")
print("a= ",a)
print("b= ",b)


4.KM to M

km = float(input("enter the km "))
M = km*1000
print(M)


5.Celsius to Fahrenheit


c=float(input("enter the value of celisius : "))
f=(c*9/5+32)
print(f)


6.odd even and positive and negative

n = int(input("enter the number : "))
if n% 2==0:
    print("even")
else:
    print("odd")


Positive and Negative

n = int(input("enter the number : "))
if n > 0:
    print("pos")
elif n < 0:
    print("Neg")
else:
    print("Invalid")



prime numbers i interval

M = int(input("enter the num: "))
N = int(input("enter the num: "))

print(f"{M} starts {N}till prime")
for num in range(M,N+1):
    if num > 1:
        for i in range(2,num):
            if num % i == 0:
                break
        else:
                print(num)


FACTORIAL WITH RECURSION AND WITHout

n = int(input("enter the number : "))
fact = 1
if n < 0:
    print("no chance of doing fac")
elif n == 0 :
    print("fact of 0 is 1")
else:
    for i in range(1,n+1):
        fact = fact*i
    print(f"factorial of {n} is {fact}")


RECURSION 

def factorial(n):
    if n == 0:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(5))


MULTIPLICATION

n = int(input("enter the following"))
print(f"Multiplication of {n}: ")
for i in range(1,11):
    print(f"{n}*{i} = {n*i}")


FIBBONCII

n = int(input("enter the num: "))
first = 0
second =1
count = 0
print("Fibonaci series ")
while count < n:
    print(first,end=" ")

ARMSTRONG

n = int(input("enter the number "))
order =len(str(n))
sum = 0
temp = n
while temp > 0:
    digit = temp%10
    sum += digit**order
    temp//=10
if sum == n:
    print("arm strong")
else:
    print("no strong")

Armstrong with interval

M= int(input("enter the number"))
N= int(input("enter the number"))
print("we'll be printing armstrong numbers with interval")


for num in range(M,N+1):
    order =len(str(num))
    sum = 0
    temp = num
    while temp > 0:
       digit = temp %10
       sum += digit**order
       temp//=10
    if num == sum:
       print(num, "arm strong")

SUM OF NATURALS
n = int(input("enter the numbers"))
sum =0
for i in range(1,n+1):
    sum= sum+i
print("sum is ",sum)

    


n = int(input("enter the number "))
sum = n * (n+1)//2
print(sum)


LAMBDA FUNCTION 

n = int(input("enter the following"))
power = lambda x: 2 ** x
print("powers of 2 :")
for i in range(n):
    print(f"2^{i}={power(i)}")

DECIMAL TO BINARY


def db(n):
    if n == 0:
        return  ""
    else:
        return db(n//2) + str (n%2)
print(db(5))


ADDITION OF TWO MATRIX
A=[[1,2,3],[4,5,6]]
B=[[7,8,9],[1,2,3]]
result=[[0,0,0],[0,0,0]]
for i in range(len(A)):
    for j in range(len(A[0])):
        result[i][j]=A[i][j]+B[i][j]
print("Addition of two matrix")
for row in result:
    print(row)


TRANSPOSE OF MATRIX
A =[[1,2,3],
    [9,8,7]]
transpose =[[0,0],
             [0,0],
             [0,0]]
for i in range(len(A)):
    for j in range(len(A[0])):
        transpose[j][i]=A[i][j]
print("Transpose matrix")
for row in transpose:
    print(row)



ASCII 

ch = input("Enter a character: ")
for i in range(256):  # Loop through 0 to 255 (ASCII range)
    if chr(i) == ch:
        print(f"ASCII value of '{ch}' is: {i}")
        break




HCF AND GCD

a = int(input("enter the num: "))
b = int(input("enter the num: "))
hcf = 1
small=min(a,b)
for i in range(1,small+1):
    if a % i ==0 and b % i == 0:
        hcf = i
print(f"hcf and gcd values {a} and {b} is {hcf}")


FACTORS OF NUMBERS
n = int(input("Enter a number: "))
print(f"Factors of {n} are:")
for i in range(1, n + 1):      
    if n % i == 0:             
        print(i, end=" ")



PALINDROME

d=input("enter the value : ")
rev = d[::-1]
if d == rev:
      print("Palindrome")
else:
    print("Not Palindrome")



s = input("Enter the sentence: ")
words = s.split()         # Split sentence into list of words
words.sort()              # Sort words in alphabetical order

print("Ap")
for word in words:
    print(word)           # Print each word one by one



Illustrate Different Set Operations



set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}

print("set1",set1)
print("set2",set2)

print("\nThe Union Operation : ",set1 | set2)
print("\nThe Intersection : ",set1 & set2)
print("\nThe Differnce :",set1- set2)
print("\nThe Differnce :",set2- set1)



Merge Mails


template = "Dear {name},\n your appointment on {date},\n is being confirmed over the {time}.\n Thank you"
recp = [
    {"name" :"Dharsh","date" : "27 th july","time":"27.00"},
    {"name" :"hash","date" : "20 th july","time":"7.00"},
    {"name" :"ash","date" : "2 th july","time":"19.00"}]
for person in recp:
    message=template.format(**person)
    print("_________merged Mails _________")
    print(message)
    print()


RESOLUTION OF THE IMAGE


from PIL import Image

img = Image.open(r"C:\Users\dhars\Downloads\D img.jpg")  # ✅ raw string fixes backslash issue
width, height = img.size 
print("Width  :", width)
print("Height :", height)
print("Resolution of image is:", width, "x", height)


def full_pyramid(n):
    for i in range(1, n + 1):
        # leading spaces
        print(' ' * (n - i), end='')
        # stars
        print('*' * (2 * i - 1))


def py(n):
    for i in range(1,n+1):
        print(" "*(n-i),end = ' ')
        print("*" *(2*i-1)
n=int(input("enter rows"))
"""
a=["orange","red","blue","look","orange","orange"]
print(a[0])













