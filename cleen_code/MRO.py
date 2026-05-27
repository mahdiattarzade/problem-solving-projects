class BaseModule :
    module_name = 'top'

    def __init__(self,module_name):
        self.name = module_name

    def __str__(self):
        return f'{self.module_name}:{self.name}'

class BaseModule1(BaseModule):
    module_name = 'module-1'

class BaseModule2(BaseModule):
    module_name = 'module-2'

class BaseModule3(BaseModule):
    module_name = 'module-3'

class ConcreteModule(BaseModule1,BaseModule2):
    """extand 1 & 2"""

class ConcreteModule1(BaseModule2,BaseModule3):
    """extand 1 & 2"""

#print(str(ConcreteModule('test')))
#print([cls.__name__ for cls in ConcreteModule1.mro()])
class BaseTokenizer:
    def __init__(self,str_token):
        
        self.str_token = str_token
    
    def __iter__(self):
        yield from self.str_token.split("-")

#tk = BaseTokenizer('asdf-qwer3443-fdfjd')
#print(list(tk))

class UpperIterableMixin:
    def __iter__(self):
        return map(str.upper,super().__iter__())

class Tokenizer(UpperIterableMixin,BaseTokenizer):
    pass

c = Tokenizer('asdf-qwer3443-fdfjd')
print(list(c))