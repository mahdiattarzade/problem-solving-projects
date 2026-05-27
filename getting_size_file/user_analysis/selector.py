from typing import List,Dict
import json
def select_users():
    with open('user.jsaon','r',encoding='utf-8')as file:
        users:List[dict]=json.load(file)

        return users

