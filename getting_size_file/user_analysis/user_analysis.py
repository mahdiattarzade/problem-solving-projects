from typing import List,Dict
import json
from collections import Counter


with open("users.json","r",encoding='utf-8')as file:
        users:List[dict]=json.load(file)

activate_user=[ user for user in users if user.get('is_active',False)]

sorted_activate_user=sorted(activate_user,key=lambda u : len(u['skills']),reverse=True)

countries=[user['country']  for user in activate_user]
Counter_coun=Counter(countries)
top_country=[ country for country,count in Counter_coun.items() if count > 1 ]

output_data={"activate_user":sorted_activate_user,
            "top_countries":list(top_country)}


with open('filtered_users.json','w',encoding='utf-8')as file:
       json.dump(output_data,file,ensure_ascii=False,indent=2)




