from ..control import *
from ..variables import *
from ..functions import *

def METHOD(name, method, *values):
    if isinstance(method, Function):
        return name.method.execute(*values)
        
    return name.method

class Key:
    def __init__(self, name, formattable = False):
        self.name = name
        self.formattable = bool(formattable)
        
    def __pos__(self):
        self.formattable = True

class Property:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        
class Object:
    def __init__(self, name, properties):
        self.name = str(name)
        self.props = properties
        
    def grab(self, name):
        for prop in self.props:
            if prop.key.name == name:
                return COMMAND_USE(prop.value)
                
        raise NameError ("Property not found.")
        
    def insert(self, prop):
        self.props.append(prop)
        
        return self
        
    def __repr__(self):
        return f"name: {self.name}\nproperties: {self.props}"
        
    def __str__(self):
        returnDict = {}
        
        for prop in self.props:
            returnDict[prop.key.name] = COMMAND_USE(prop.value)
            
        return str(returnDict)
        
    def copy(self, name):
        return Object(name, self.props.copy())
        
    def copyf(self, name, *values):       
        values = list(values)
        newProps = []
        
        p = 0
        for prop in self.props:
            if prop.key.formattable:
                if p >= len(values):
                    raise ValueError("Not enough values")
                newProps.append(Property(prop.key, values[p]))
                p += 1
            else:
                newProps.append(prop)
                
        return Object(name, newProps)
        
    def replace(self, value, prop):
        self.props[prop].value = value
        return self.value