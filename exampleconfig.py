#! python3

import rhinoscriptsyntax as rs
import scriptcontext as sc
import math
import numpy 
import random

import System
import System.Collections.Generic
import Rhino


Input = []
class Program:#allowing each quality to be called accoring to the kind of quality
    def __init__(self, Type, Abv, SF, Count, Color, Length):
        self.Type = Type
        self.Abv = Abv
        self.SF = SF
        self.Count = Count
        self.Color = Color
        self.Length = Length


CL = Program("Classroom", "CL", 625, 10, (100,0,200), 25) #All the data
BR = Program("Bathroom", "BR", 625, 2, (0,200,0), 25)


Input.append(CL) #Adding all data to list
Input.append(BR)



Matrix = [
    [0,0],\
    [0,1]]


#10 = Next to eachother

print(Matrix)