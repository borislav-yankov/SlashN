from ..variables import *
from ..control import *

booleanTypeIndex = 3

def EQ(value1, value2):
    return Variable(booleanTypeIndex, None, COMMAND_USE(value1) == COMMAND_USE(value2))
    
def NEQ(value1, value2):
    return Variable(booleanTypeIndex, None, COMMAND_USE(value1) != COMMAND_USE(value2))
    
def LT(value1, value2):
    return Variable(booleanTypeIndex, None, COMMAND_USE(value1) < COMMAND_USE(value2))
    
def GT(value1, value2):
    return Variable(booleanTypeIndex, None, COMMAND_USE(value1) > COMMAND_USE(value2))
    
def LTEQ(value1, value2):
    return Variable(booleanTypeIndex, None, COMMAND_USE(value1) <= COMMAND_USE(value2))
    
def GTEQ(value1, value2):
    return Variable(booleanTypeIndex, None, COMMAND_USE(value1) >= COMMAND_USE(value2))
    
def ADD(value1, value2):
    return COMMAND_USE(value1) + COMMAND_USE(value2)
    
def SUB(value1, value2):
    return COMMAND_USE(value1) - COMMAND_USE(value2)
    
def MUL(value1, value2):
    return COMMAND_USE(value1) * COMMAND_USE(value2)
    
def DIV(value1, value2):
    return COMMAND_USE(value1) / COMMAND_USE(value2)