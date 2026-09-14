class Command:
    def __init__(self, function, *parameters):
        self.function = function
        self.parameters = parameters
        
    def call(self):
        return self.function(*self.parameters)
        
    def __str__(self):
        return str(self.call())
        
    def __repr__(self):
        params = ""
        for param in self.parameters:
            params += str(param)
        return f"{self.function.__name__}({params})"

class Break:
    pass
    
class Continue:
    pass
    
class Return:
    def __init__(self, value):
        self.value = value
        
    def __str__(self):
        return str(self.value)

def RETURN(value):
    return Return(COMMAND_USE(value))

def COMMAND_USE(value):
    if isinstance(value, Command):
        return value.call()
    
    return value

class Block:
    def __init__(self, code): #Code is going to be array of comments ex.: [Command(PRINT, 13), Command(ADD, 5, 7)]
        self.code = code
        
    def execute(self):
        for command in self.code:
            result = command.call()
            
            if isinstance(result, (Break, Continue, Return)):
                return result
                
    def __add__(self, command):
        return Block(self.code + command)
        
    def __iter__(self):
        for command in self.code:
            yield command
            
    def __repr__(self):
        retr = ""
        for command in self.code:
            retr +=  "\n" + repr(command)
        return str(retr)