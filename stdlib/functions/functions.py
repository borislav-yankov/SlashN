from ..control import blocks as BL
from ..variables import variables as VR
from ..variables import scopes as SC

def FVAR(varType, name, value = None):
    if varType not in SC.VAR_TYPES:
        raise TypeError ("Illegal variable type assign was attempted.")
    
    if name in SC.FUNCTION_SCOPE or name in SC.LOCAL_SCOPE:
        raise NameError ("Said name exists.")

    SC.FUNCTION_SCOPE[name] = VR.Variable(SC.VAR_TYPES.index(varType) + 1, name, value)
    
def FUNC(name, block, *args):
    if name in SC.LOCAL_SCOPE:
        raise NameError ("Said function exists.")
        
    SC.LOCAL_SCOPE[name] = Function(name, block, *args)

class Function:
    def __init__(self, name, block, *args):
        self.args = list(args)
        self.name = str(name)
        self.block = block
    
    def execute(self, *value):
        value = list(value)
        
        for arg, val in zip(self.args, value):
            if arg.value is None:
                try:
                    arg.value = val.value
                except:
                    raise ValueError("No given value to function parameter")
            else:
                try:
                    arg.value = val.value
                except:
                    arg.value = arg.value
                    
        
        execBlock = BL.Block([])
        
        for arg in self.args:
            execBlock += [BL.Command(FVAR, arg.type, arg.name, arg.value)]
        
        for command in self.block:
            execBlock += [command]
        
        for arg in self.args:
            execBlock += [BL.Command(SC.DELETE, arg.name)]
            
        return execBlock.execute()
        
    def __repr__(self):
        return str(self.block)
        
def CALL(name, *value):
    result = SC.LOCAL_SCOPE[name].execute(*value)
    
    if isinstance(result, BL.Return):
        return result.value
    
    return result