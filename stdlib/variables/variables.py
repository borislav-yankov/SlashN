class Variable:
    varTypes = ["string", "number", "boolean"]
    
    def __init__(self, type, name = None, value = None):
        if type < 1 or type > len(Variable.varTypes):
            raise TypeError ("Illegal variable type assign was attempted.")
        self.type = Variable.varTypes[type - 1] #Set the type of variable
        self.name = name #Set the name
        
        if isinstance(value, Variable):
            realValue = value.value
        else:
            realValue = value
        
        if value is None:
            self.value = None
        else:    
            match type:
                case 1: #string
                    self.value = str(realValue)
            
                case 2: #number
                    self.value = float(realValue)
                
                case 3: #boolean
                    if isinstance(realValue, str):
                        match realValue.strip().lower():
                            case "true":
                                self.value = True
                            case "false":
                                self.value = False
                            case _:
                                self.value = bool(realValue)
                                
                    else:
                        self.value = bool(value)
                        
    def reassign(self, value, type=None):
        if type is None:
            type = self.type
            
        if isinstance(type, int):
            type = Variable.varTypes[type - 1]
            
        if type not in Variable.varTypes:
            raise TypeError ("Illegal variable type assign was attempted.")
            
        self.type = type
        
        if isinstance(value, Variable):
            realValue = value.value
        else:
            realValue = value
        
        if value is None:
            self.value = None
        else:    
            match type:
                case "string": #string
                    self.value = str(realValue)
            
                case "number": #number
                    self.value = float(realValue)
                
                case "boolean": #boolean
                    self.value = bool(realValue)
                        
    def rename(self, name):
        if self.name == None:
            self.name = name
    
    #mathematical operations
    def __add__(self, variable): # a + b
        if self.type != variable.type:
            raise TypeError ("Operation between different types was attempted.")
            return None
        else:
            match self.type:
                case "string": #concatenation
                    return Variable(1, None, self.value + variable.value)
                case "number": #addition
                    return Variable(2, None, self.value + variable.value)
                case "boolean": #bitwise OR
                    return Variable(3, None, self.value | variable.value)
                
    def __sub__(self, variable): # a - b
        if self.type != variable.type:
            raise TypeError ("Operation between different types was attempted.")
            return None
        else:
            match self.type:
                case "string": #error
                    raise TypeError ("Strings cannot be subtracted from.")
                    return None
                case "number": #subtraction
                    return Variable(2, None, self.value - variable.value)
                case "boolean": #bitwise XOR
                    return Variable(3, None, self.value ^ variable.value)
    
    def __mul__(self, variable): # a * b
        if self.type != variable.type:
            if self.type == "string" and variable.type == "number" and variable.value == round(variable.value):
                return Variable(1, None, self.value * int(variable.value))
            else:
                raise TypeError ("Operation between different types was attempted.")
                return None
        else:
            match self.type:
                case "string": #error
                    raise TypeError ("Strings cannot be multiplied.")
                    return None
                case "number": #multiplication
                    return Variable(2, None, self.value * variable.value)
                case "boolean": #bitwise AND
                    return Variable(3, None, self.value & variable.value)
                    
    def __truediv__(self, variable): # a / b
        if self.type != variable.type:
            raise TypeError ("Operation between different types was attempted.")
            return None
        else:
            match self.type:
                case "string": #error
                    raise TypeError ("Strings cannot be divided.")
                    return None
                case "number": #division
                    if float(variable.value) != 0:
                        return Variable(2, None, self.value / variable.value)
                    else:
                        raise ZeroDivisionError ("Division by zero is not possible.")
                case "boolean": #bitwise AND
                    return Variable(3, None, self.value & variable.value)
                    
    def __floordiv__(self, variable): # a // b
        if self.type != variable.type:
            raise TypeError ("Operation between different types was attempted.")
            return None
        else:
            match self.type:
                case "string": #error
                    raise TypeError ("Strings cannot be divided.")
                    return None
                case "number": #division
                    if float(variable.value) != 0:
                        return Variable(2, None, self.value // variable.value)
                    else:
                        raise ZeroDivisionError ("Division by zero is not possible.")
                case "boolean": #bitwise AND
                    return Variable(3, None, self.value & variable.value)
                    
    def __mod__(self, variable): # a % b
        if self.type != variable.type:
            raise TypeError ("Operation between different types was attempted.")
            return None
        else:
            match self.type:
                case "string": #error
                    raise TypeError ("Strings cannot be divided.")
                    return None
                case "number": #division
                    if float(variable.value) != 0:
                        return Variable(2, None, self.value % variable.value)
                    else:
                        raise ZeroDivisionError ("Division by zero is not possible.")
                case "boolean": #bitwise AND
                    return Variable(3, None, self.value & variable.value)
                    
    #Comparing operations
    
    def __eq__(self, variable): # a == b
        if self.type != variable.type:
            return False
        else:
            return Variable(3, None, self.value == variable.value)
            
    def __ne__(self, variable): # a != b
        if self.type != variable.type:
            return True
        else:
            return Variable(3, None, self.value != variable.value)
            
    def __lt__(self, variable): # a < b
        if self.type == variable.type:
            return Variable(3, None, self.value < variable.value)
        else:
            return False
            
    def __gt__(self, variable): # a > b
        if self.type == variable.type:
            return Variable(3, None, self.value > variable.value)
        else:
            return False
            
    def __le__(self, variable): # a <= b
        if self.type == variable.type:
            return Variable(3, None, self.value <= variable.value)
        else:
            return False
    
    def __ge__(self, variable): # a >= b
        if self.type == variable.type:
            return Variable(3, None, self.value >= variable.value)
        else:
            return False
    
    #Unary operations
    
    def __neg__(self): # -a
        if self.type == "number":
            return Variable(2, None, -self.value)
        else:
            raise TypeError ("Operation on incompatable value and operator was attempted.")
            return None
            
    def __pos__(self): # +a
        if self.type == "number":
            return Variable(2, None, +self.value)
        else:
            raise TypeError ("Operation on incompatable value and operator was attempted.")
            return None
            
    def __invert__(self): # ~a
        if self.type == "boolean":
            return Variable(3, None, not self.value)
        else:
            raise TypeError ("Operation on incompatable value and operator was attempted.")
            return None
            
    def __abs__(self): # abs(a)
        if self.type == "number":
            return Variable(2, None, abs(self.value))
        else:
            raise TypeError ("Operation on incompatable value and operator was attempted.")
            return None
            
    def __bool__(self): # if a
        if self.value is None:
            return False
            
        match self.type:
            case "boolean":
                return self.value
            case "string":
                return self.value != ""
            case "number":
                return self.value != 0
    
    #Showing variable
    
    def __repr__(self):
        #return f"type: {self.type}\nname: {self.name}\nvalue: {self.value}\n"
        return str(self.value)
        
    def __str__(self):
        return str(self.value)
        
    def __float__(self):
        return float(self.value)