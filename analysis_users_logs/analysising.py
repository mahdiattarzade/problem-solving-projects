import re
from collections import defaultdict

class AnalysisUsers:
    def __init__(self,logs:list):
        self.logs=logs

    def split_users(self)->dict[str,dict[str,any]]:
        pattern = re.compile( r" user:(\w+)\saction:(\w+)\s+ip:([\d\.]+)")
        users=defaultdict(lambda :{'actions':set(),'log_count':0,'ips':set()})
        for log in self.logs:
            match=pattern.search(log)
        
            if match:

                user,action,ip=match.groups()

                users[user]['actions'].add(action)
                users[user]['log_count']+=1
                users[user]['ips'].add(ip)


        return dict(users)

logs = [
    "[2025-06-25 10:23:11] user:Ali action:login ip:192.168.1.5",
    "[2025-06-25 10:24:31] user:Reza action:logout ip:192.168.1.5",
    "[2025-06-25 10:25:45] user:Ali action:upload ip:192.168.1.5",
    "[2025-06-25 10:27:10] user:Sara action:login ip:10.0.0.2",
    "[2025-06-25 10:30:55] user:Ali action:logout ip:192.168.1.5"
]

Analysis=AnalysisUsers(logs)
a=Analysis.split_users()
print(a)