user={
    "name":"Gopika",
    "age": 21,
    "isMarried":True
    }
print(user)
print(type(user))


print(user["name"])

"""
inbuilt get function
"""
print(user.get('age'))
print(user.keys())
print(user.values())
print(user.items())


for x in user:
    print(x)
    print(user[x])


"""
user function()....

"""
for x in user.values():
    print(x)
    
    
