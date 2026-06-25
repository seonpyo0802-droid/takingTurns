import tkinter as tk
import random

class monsters:
    def __init__(self,map):
        self.map=map
        self.x=random.randint(1,35)
        self.y=random.randint(1,35)