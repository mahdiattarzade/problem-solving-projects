import sys
users=[]
def parse_arg(arguments:str):
    user={}
    for item in arguments:
        if ':' in item:
            key,value=item.split(':',1)
            if key=='age':
                value=int(value)

            elif key=='skill':
                value=set(value.split(','))
            user[key]=value


    return user

def add(data:dict[str,int]):
    for item in users:
        if item['name']==data['name']:
            print(f" User {data['name']} already exists.")
            return
    users.append({'name':data['name'],
                  'age':data['age'],
                  'skills':data['skills']})
    print(f'the user added :{data["name"]} ')

def remove(data:dict[str]):
    global users
    user=[ user for user in users if data['name'] !=user['name']]
    print(f'User with name {user} removed (if existed).')
    
def list_user():
    for item in users:
        print(f' user:{item['name']} age:{item['age']} skills:{','.join(item['skills'])}')





if sys.argv[1]=='--add':
    data=parse_arg(sys.argv[2:])
    add(data)
    print(users)

elif sys.argv[1]=='--remove':
    data=parse_arg(sys.argv[2])
    remove(data)
    
elif sys.argv[1] == '--list':
        list_user()
    
