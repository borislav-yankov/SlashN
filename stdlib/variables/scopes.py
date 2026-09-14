from .variables import *
from .structures import *
from .objects import *
from ..control import *

VAR_TYPES = ["string", "number", "boolean"]
LOCAL_SCOPE = {}
PYTHON_SCOPE = {}
FUNCTION_SCOPE = {}

#Local (SlashN) variable functions

def VAR(varType, name, value = None):
    if varType not in VAR_TYPES:
        raise TypeError ("Illegal variable type assign was attempted.")
    
    if name in LOCAL_SCOPE:
        raise NameError ("Said name exists. Use \\assign.")
        
    LOCAL_SCOPE[name] = Variable(VAR_TYPES.index(varType) + 1, name, COMMAND_USE(value))

def ASSIGN(varType, name, value = None):
    if name not in LOCAL_SCOPE:
        raise NameError ("Variable with said name does not exist. Use \\var.")
    
    if varType not in VAR_TYPES:
        raise TypeError ("Illegal variable type assign was attempted.")
    
    LOCAL_SCOPE[name].reassign(COMMAND_USE(value), varType)
    return LOCAL_SCOPE[name]
    
def GET(name):
    if name not in LOCAL_SCOPE:
        if name not in FUNCTION_SCOPE:
            raise NameError ("Variable with said name does not exist. Use \\var.")
            
        return FUNCTION_SCOPE[name]
           
    return LOCAL_SCOPE[name]
    
def DELETE(name):
    if name in LOCAL_SCOPE:
        del LOCAL_SCOPE[name]
    elif name in FUNCTION_SCOPE:
        del FUNCTION_SCOPE[name]
    
def STRUCT(name, *value):
    if name in LOCAL_SCOPE:
        raise NameError ("Said name exists. Use \\assign.")
        
    LOCAL_SCOPE[name] = Structure(name, list(value))
    
def OBJECT(name, keys, values):
    if name in LOCAL_SCOPE:
        raise NameError ("Said name exists. Use \\assign.")
        
    props = []
    
    for key, value in zip(keys, values):
        props.append(Property(key, value))
        
    LOCAL_SCOPE[name] = Object(name, props)

#Python variable functions
    
def PVAR(name, value):
    PYTHON_SCOPE[name] = value
    
def PGET(name):
    if name not in PYTHON_SCOPE:
        raise NameError ("Variable with said name does not exist. Use # syntax.")
        
    return PYTHON_SCOPE[name]