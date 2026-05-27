from dataclasses import dataclass,field

@dataclass
class Order:
    Customer:str
    items:list=field(default_factory=list)
    total:float=0.0

    def __post_init__(self):
        if self.total < 0:
            raise ValueError('Total can not be negetive')
        

#o=Order('Alice')
#o.items.append('book')
#o.total=25.5
#print(o)

def sum(func):
    def inner(*args,**kwargs):
        print(10 + 10)

        func(*args,**kwargs)
        print(10 + 10)
    return inner

def minus(func):
    def inner(*args,**kwargs):
        print(20-10)
        func(*args,**kwargs)
        print(20-10)

    return inner


#@sum
#@minus
#def printer(msg):
 #@   print(msg)

#printer('hello')

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    