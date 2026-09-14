from ..control import *

def USE(name, method, *values):
    match method:
        case "append":
            return COMMAND_USE(name).append(*values)
        case "delete":
            return COMMAND_USE(name).delete(*values)
        case "grab":
            return COMMAND_USE(name).grab(*values)
        case "insert":
            return COMMAND_USE(name).insert(*values)
        case "replace":
            return COMMAND_USE(name).replace(*values)
        case "copy":
            return COMMAND_USE(name).copy(*values)
        case "copyf":
            return COMMAND_USE(name).copyf(*values)
        case _:
            raise AttributeError ("Used method for structure / object does not exist.")

class Structure:
    def __init__(self, name, value):
        self.name = name
        self.value = value
        
        if not isinstance(value, list):
            raise ValueError ("Structure with no list as content was attempted to be created.")
        
    def append(self, value):
        self.value.append(value)
        return Structure(None, self.value)
            
    def delete(self, index):
        del self.value[int(index.value)]
        return Structure(None, self.value)
        
    def grab(self, indecies):      
        if not isinstance(indecies, (list, Structure)):
            return COMMAND_USE(Structure(None, self.value[int(indecies.value)]))
            
        returnList = []
        for structureGrab in indecies:
            returnList.append(self.value[int(structureGrab.value)])
        return Structure(None, returnList)
        
    def insert(self, value, index):
        self.value.insert(int(index.value), value)
        return Structure(None, self.value)
        
    def replace(self, value, index):
        self.value[int(index.value)] = value
        return Structure(None, self.value)
    
    def __bool__(self):
        return bool(self.value)
        
    #Comparing operations
    
    def __eq__(self, other):
        return self.value == other.value
        
    def __ne__(self, other):
        return self.value != other.value
    
    #Showing structure
    
    def __repr__(self):
        return f"name: {self.name}\nvalue: {self.value}\n"
        
    def __str__(self):
        vList = []
        for v in self.value:
            match v.type:
                case "string":
                    vList.append(str(v))
                case "number":
                    vList.append(float(v))
                case "boolean":
                    vList.append(bool(v))
                    
        return str(vList)