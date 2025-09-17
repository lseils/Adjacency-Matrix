#! python3

import rhinoscriptsyntax as rs
import scriptcontext as sc
import math
import numpy 
import random

import System
import System.Collections.Generic
import Rhino
import Config as Config

Input = []
class Program:#allowing each quality to be called accoring to the kind of quality
    def __init__(self, Type, Abv, SF, Count, Color, Length):
        self.Type = Type
        self.Abv = Abv
        self.SF = SF
        self.Count = Count
        self.Color = Color
        self.Length = Length

baywidth = 25 #Will use this to create the depth of the rooms
corridor = 00 #Will use this to create the space between the 2 rows of rooms

CL = Program("Classroom", "CL", 1200, 6, (100,0,200), 48) #All the data
EL = Program("Entry Lobby", "EL", 1600, 1, (0,200,0), 64)
CF = Program("Cafeteria", "CF", 2040, 1, (0,200,200), 81.6)
KI = Program("Kitchen", "KI", 1500, 1, (0,100,200), 60)
PO = Program("Principle's Office", "PO", 300, 1, (200,0,0), 12)
FO = Program("Faculty Offices", "FO", 120, 15, (200,100,0), 4.8)

Input.append(CL) #Adding all data to list
Input.append(EL)
Input.append(CF)
Input.append(KI)
Input.append(PO)
Input.append(FO)


Matrix = [
    [0,4,4,0,0,0],\
    [4,0,0,0,0,0],\
    [4,0,0,5,4,0],\
    [0,0,5,0,0,0],\
    [0,0,4,0,0,5],\
    [0,0,0,0,5,0]]
#5 = Next to eachother
#4 = Near eachother

print(Matrix)