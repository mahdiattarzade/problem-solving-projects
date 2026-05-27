from collections import defaultdict

class CallCount:
    def __init__(self):
        self._counts=defaultdict(int)

    def __call__(self,argumnets):
        self._counts[argumnets]+=1

        return self._counts[argumnets]
    
#cc=CallCount()
#a=cc(2)
#a=cc(2)

#b=cc(1)



# MUABLE DEFAULT ARGUMENTS
def wrong_user_display(user_metadata: dict={'name':'mahdi',"age":23}):
    name=user_metadata.pop('name')
    age=user_metadata.pop('age')

    return f'{name} {(age)}' 

#a=wrong_user_display()
#print(a)
#b=wrong_user_display({'name':'ali','age':54})
#print(b)
#c=wrong_user_display()# it outputs an error 
#print(c) 

#the solution
def wrong_user_display1(user_metadata:dict=None):
    user_metadata=user_metadata or {'name':"mahdi","age":23}

    name=user_metadata.pop("name")
    age=user_metadata.pop('age')
    return f'{name} {(age)}' # it works properly 

#extanding built in types
# it does not solve the problem 
from collections import UserList

class BadList(UserList):
    def __getitem__(self,index):
        value=super().__getitem__(index)
        if index %2==0:
            prefix="even"
        else:
            prefix="odd"

        return f'[{prefix}]{value}'
    

b1=BadList((0,2,3,4,5,6))

print(b1[1])
print(' '.join(b1))

from collections import UserDict

class MyDict(UserDict):
    def __setitem__(self, key, value):
        print("Setting:", key)
        super().__setitem__(key, value)

#d = MyDict()
#d["a"] = 1
#d.update({"b":2})  # ✅ "Setting" printed — works consistently