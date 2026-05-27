import json

class JasonHandler:
    def __init__(self,file_path,mode='r'):
        self.file_path=file_path
        self.mode=mode
        self.file=None
        self.data=None
    
    def __enter__(self):
        self.file=open(self.file_path,self.mode)    
        if 'r' in self.mode:
            self.data=json.load(self.file)
            return self.data
        
        return self.file
    

    def __exit__(self,exc_type,exc_val,exc_tab):
        if self.file:
            self.file.close()


def read_user_data():
    with JasonHandler('user_data.json')as data:
        print(data['name'])




def write_user_data():
    user_info={'name':'mahdi','age':22}
    with JasonHandler('user_data.json','w')as file:
        json.dump(user_info,file,indent=2)

#write_user_data()
#read_user_data()

from contextlib import contextmanager

@contextmanager
def json_handler(file_path,mode='r'):
    file=open(file_path,mode)
    try:
        if 'r' in mode:
            data=json.load(file)

            yield data
        
        else :
            yield file

    finally:
        file.close()


#def read_user_data1():
 #   with json_handler('user_data.json') as data:
  #      print(f'{data['name'],  data['age']}')
        



def write_user_data1():
    user_info={'name':'mahdi','age':22}
    with json_handler('user_data.json','w')as file:
        json.dump(user_info,file,indent=2)



#'write_user_data1()
#read_user_data1()

from contextlib import suppress

with suppress(FileNotFoundError):
    with open('optional_config.json') as f:
        config = f.read()

#print("ادامه برنامه بدون خطا")

#list comprehension

#numbers=[run_calcutaion(i) for i in range (10)]
from typing import Iterable, Set
import re
def collect_account_ids_from_arns(arns: Iterable[str]) -> Set[str]:
    """Given several ARNs in the form
        arn:partition:service:region:account-id:resource-id
    Collect the unique account IDs found on those strings, and return them.
    """
    ARN_REGEX=r'arn:aws:[a-zA-z0-9-]+:[a-z\-0-9]*:\d{12}:.+'
    
    match_arns=filter(None,(re.match(ARN_REGEX,arn)for arn in arns))
    return {m.group(0).split(":")[4] for m in match_arns}


arns = [
    "arn:aws:s3:::my-bucket",
    "arn:aws:iam::123456789012:user/Alice",
    "arn:aws:lambda:us-east-1:987654321098:function:my-function",
    "invalid-arn",
    "arn:aws:ec2:us-west-2:123456789012:instance/i-1234567890abcdef0",
]
#a=collect_account_ids_from_arns(arns)
#print(a)

#another way

def collect_account_ids_from_arns1(arns: Iterable[str]) -> Set[str]:
 ARN_REGEX=r'arn:aws:[a-zA-z0-9-]+:[a-z\-0-9]*:\d{12}:.+'
 return {
 matched.groupdict()["account_id"]
 for arn in arns
 if (matched := re.match(ARN_REGEX, arn)) is not None
 }

arns = [
    "arn:aws:s3:::my-bucket",
    "arn:aws:iam::123456789012:user/Alice",
    "arn:aws:lambda:us-east-1:987654321098:function:my-function",
    "invalid-arn",
    "arn:aws:ec2:us-west-2:123456789012:instance/i-1234567890abcdef0",
]

#a=collect_account_ids_from_arns1(arns)
#mystring=['ddfsA','E','G','d',3,5]
#if (has_digit := any(char.isdigit() for char in mystring)):
  #  print("There is at least one digit")

class Connector:
    def __init__(self,source):
        self.source=source
        self.__time=60

    def connect(self):
        print('connecting with{0}s'.format(self.__time))

#conn=Connector('mysql:localhost')
#print(vars(conn))
#print(conn._Connector__time)
#print(conn.connect())

class Cordinates:
    def __init__(self,lat:float,long:float):
        self.__latitude=self.__longitude=None
        self.latitude=lat
        self.longitude=long

    @property
    def latitude(self)->float:
             return self.__latitude
    
    @latitude.setter
    def latitude(self,lat_value:float)->None:
        if lat_value not in range(-90,90+1):
            raise ValueError(f'{lat_value} is an invalid value for latitude')
        self.__latitude=lat_value
        
    @property
    def longitude(self)->float:
        return self.__longitude
    
    @longitude.setter
    def longitude(self,long_value:float)->None:
        if long_value not in range(-180, 180 + 1):
            raise ValueError(f"{long_value} is an invalid value for longitude")
        
        self.__longitude = long_value   

c=Cordinates(200,180)
#print(c.latitude)
#print(c.longitude)
    


        


