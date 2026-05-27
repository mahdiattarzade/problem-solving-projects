import time
from collections import defaultdict
import heapq

class TaskScheduler:

    def __init__(self,tasks:list[tuple]):
        self.tasks=tasks
        self.queue = []
        self.state=defaultdict(int)
        

    def run_tasks(self):
        whole_run_time=27
        all_items = []
        start_time=time.time()
        
        elapsed=0
      #  deadline=0

        for task, priority,cooldown in self.tasks:

            heapq.heappush(self.queue,(-priority,task,cooldown))
      

        while self.queue:
            sorted_data=heapq.heappop(self.queue)
            all_items.append(sorted_data)

        while elapsed <= whole_run_time:
                
                for item in all_items:
                    if item[2]
                    print(f'the {item[1]} task is excuted and its priority is {item[0]}')
                    self.state[item]+=1   
                       
                  
                    time.sleep(2)

                    elapsed= time.time() - start_time

        return self.state
                                    
tasks = [
    ("email_sync0",  3, 2),
    ("db_backup",    5, 5),
    ("log_cleanup",  2, 1),
    ("email_sync",   3, 2),
    ("email_sync1",  3, 2),
    ("db_backup1",   5, 2),
    ("log_cleanup1", 1, 1),
]


def proccess():

    run=TaskScheduler(tasks)
    resault=run.run_tasks()

    for task,value in resault.items():
         print(f' the task {task[1]} with priority {task[0]} was executed {value} times')
         


proccess()
            







    
        