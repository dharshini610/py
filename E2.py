"""import hashlib
file = open("C:\\Users\\dhars\\PythonProject\\MOSH\\PYDS", "rb")
data = file.read()
hash_o = hashlib.sha256()
hash_o.update(data)
print("Hash is:", hash_o.hexdigest())
file.close()

PYRAMID
def py(n):
    for i in range(1,n+1):
        print(" "*(n-i),end = ' ')
        print("*" *(2*i-1))
n=int(input("enter rows"))
py(n)


PYRAMID 12345
def npy(n):
    for i in range(1,n+1):
        print(' ' * (n - i),end=' ')
        for j in range(1, 2 * i):
            print(j,  end='')
        print()
n=int(input("enter rows"))
npy(n)


MERGING OF TWO DICTIONARY

dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}

merged = {**dict1, **dict2}
print("Merged dictionary:", merged)


dict1 = {'a': 7,'b':19}
dict2 = {'c': 10,'d':27}


def byte(data):
    return data.decode('utf-8')
result=byte(b'f///')
print("converted String :",result)


data = 'Welcome'
text = data.encode('utf-8')
print(text)
"

dup = [1,1,2,3,4,4,5,6,7,10,10]
real=list(set(dup))
print(real)


def duplic(list):
    unique=[]
    for item in list:
        if item  not in unique:
            unique.append(item)
    return unique
a=[1,7,9,9,6,8,5]
print(duplic(a))




COUNT THE NUMBER OF OCCURENCE IN STRING"""

def occ(string,count):
    count=0
    for c in string:
        if c == ch:
            count += 1
    return count
s="FCB welcomes you"
ch='o'
print(occ(s,ch))









































