from .. import *
import os

MODULE_SCOPE = {}
MODULE_NAMES = []

DIR = os.path.dirname(__file__)
MASTER_DIR = os.path.dirname(os.path.dirname(DIR))
MODULE_DIR = os.path.join(MASTER_DIR, "modules")

def LOAD():
    pass #I will do it later

def INCLUDE(moduleName):
    if moduleName in MODULE_NAMES:
        raise ImportError ("Module already imported.")
        
    