import random
class Human:
    def __init__(self,name):
        self.name=name

class players(Human):
    def random_spread_team(self,team1,team2):
       random.shuffle(self.name)
       for index,name in enumerate(self.name):
           if index % 2==0:
               team1.append(name)
           else:
               team2.append(name)
       for name in team1:
           print(f'{name}:Esteghlal')
       for name in team2:
           print(f'{name}:Perspolis')
        

       
               
                                
names=['hossin','maziar','akbar','nima','mahdi','farhad','mohamdad','khashayar','milad','mostafa','amin',
         'saaid','poya','poria','reza','ali','behzad','soheil','behroz','shahroz','saman','mohsen']
team1=[]
team2=[]
ubject=players(names)
ubject.random_spread_team(team1,team2)









  

















        


        


