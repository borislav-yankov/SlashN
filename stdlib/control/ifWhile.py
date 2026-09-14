from .blocks import *

def IF(conditions, blocks):
    for condition, block in zip(conditions, blocks):
        if condition is None or COMMAND_USE(condition):
            return block.execute()

def BREAK():
    return Break()
    
def CONTINUE():
    return Continue()
            
def WHILE(condition, block, continueExec = None):
    while condition.call():
        command = block.execute()
          
        if isinstance(command, Break):
            break   
        elif isinstance(command, Continue):
            if continueExec is not None:
                continueExec.call()
            continue
            
        if continueExec is not None:
                continueExec.call()
            
def FOR(init, condition, increment, block):
    init.call()
    WHILE(condition, block, increment)
    
    