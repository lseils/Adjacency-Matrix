



 #! python3
# r: numpy

import rhinoscriptsyntax as rs
import scriptcontext as sc
import math
import numpy 
import random

import System
import System.Collections.Generic
import Rhino
#import exampleconfig as config
import copy

# drawList function --------------------------------------------
def drawList(alist):
    for room in alist:
        cen = room[4]
        rectw = room[1]     

        rectpts = []
        recth = baywidth
        rectw2 = rectw / 2.0
        recth2 = recth / 2.0
        rectpts.append((cen[0] - rectw2,cen[1] - recth2, 0))
        rectpts.append((cen[0] + rectw2,cen[1] - recth2, 0))
        rectpts.append((cen[0] + rectw2,cen[1] + recth2, 0))
        rectpts.append((cen[0] - rectw2,cen[1] + recth2, 0))
        rectpts.append((cen[0] - rectw2,cen[1] - recth2, 0))

        r = rs.AddPolyline(rectpts)
        c = rs.ObjectColor(r,room[2])
        s = str(room[0] + str(j))
        t = rs.AddText(s, cen, 1.0)

#DATA--PART--------------------------------------------------------------------------------------------------------DATA--PART
#Inputing data about the rooms, and their qualities
plane = rs.WorldXYPlane()



baywidth = 25 #Will use this to create the depth of the rooms
corridor = 10 #Will use this to create the space between the 2 rows of rooms
drawBetterLists = False
drawWorseLists = False
iters = 3000

# MATRIX, etc ------------------------------------------------------------
Input = []
class Program:#allowing each quality to be called accoring to the kind of quality
    def __init__(self, Type, Abv, SF, Count, Color, Length):
        self.Type = Type
        self.Abv = Abv
        self.SF = SF
        self.Count = Count
        self.Color = Color
        self.Length = Length


CL = Program("Classroom", "CL", 625, 15, (100,0,200), 30) #All the data
BR = Program("Bathroom", "BR", 625, 2, (0,200,0), 10)
CF = Program("Cafeteria", "CF", 2040, 1, (0,200,200), 40)
KI = Program("Kitchen", "KI", 1500, 1, (0,100,200), 10)
FO = Program("Faculty Offices", "FO", 120, 8, (200,100,0), 10)

Input.append(CL) #Adding all data to list
Input.append(BR)
Input.append(CF)
Input.append(KI)
Input.append(FO)

Matrix = [
    [0,0,0,0,0],\
    [0,-10,0,0,0],\
    [0,0,0,20,0],\
    [0,0,20,0,0],\
    [0,0,0,0,10],\
    ]

#10 = Next to eachother

print(Matrix)

#ROOM-TYPE-INDEX-------------------------------------------------------------------------------------------ROOM-TYPE-INDEX
#Creating a list of all of the roomtypes so that you can call a room type
roomtypeindex = {}
Count = 0
for i in Input:
    roomtypeindex.update({i.Type:Count}) #Associating Type of room to a number
    Count = Count + 1 #to loop


#THE-ROOM-LIST--------------------------------------------------------------------------------------------------THE-ROOM-LIST

TheRoomList = [] # never changes, doesn't have the moved locations

for i in Input:
    for j in numpy.arange(i.Count):
        TheRoomList.append([str(i.Abv + str(j)), i.Length, i.Color, i.Type])

#ITERATION-------------------------------------------------------------------------------------------------------ITERATION

bestScore = 0
bestList = None
bestScore = 0

#ROOMIDS-----------------------------------------------------------------------------------------------------ROOMIDS
for attempt in range(iters):
    #roomlistscratch = TheRoomList.copy() 
    roomlisttemp = copy.deepcopy(TheRoomList) 
    #RANDOMROOMS---------------------------------------------------------------------------------------------------RANDOMROOMS
    #this shuffles the list: pops a random item out and pushes it to the end of the list. Does this as many times as there are items
    for _ in range(len(roomlisttemp)): roomlisttemp.append(roomlisttemp.pop(random.randint(0,len(roomlisttemp) - 1)))

    #yoffset = [-(baywidth + corridor / 2.0), (baywidth + corridor / 2.0)]#Moving the rooms the proper distance ralative to building dimensions

    dist = [0,0]
    Count = 0
    for h in roomlisttemp:
        if dist [0] < dist [1]:
            side = 0
        else: 
            side = 1
        offset = (corridor + baywidth) / 2.0
        if (side == 0): offset = 0 - offset    
        #a = random.randint(0,len(roomlistscratch) - 1)
        #h = roomlistscratch.pop(a)

        v2 = (dist[side] + h[1] / 2.0) * rs.CreateVector(1,0,0) 
        v3 = rs.CreateVector(0,1,0) * offset
        cen = v2 + v3 
        
        dist[side] = dist[side] + h[1]

        roomlisttemp[Count].append(cen) #appending centroid and type, but idk what [Count] means in this instance
        roomlisttemp[Count].append(h[3])
        Count = Count + 1



    #SCORE-------------------------------------------------------------------------------------------------------SCORE
    score = 0
    leng = len(roomlisttemp)


    for i in range(0, leng):
        for j in range(i+1, leng):
            iroom = roomlisttemp[i]
            jroom = roomlisttemp[j]
            p = iroom[4]#centroid point i
            p2 = jroom[4]#centroid point j
            #s = Matrix[roomtypeindex[roomlist[i]]]
            type1 = iroom[3]#room type i
            type2 = jroom[3]#room type j
            
            index1 = roomtypeindex[type1]#number associated with that room type
            index2 = roomtypeindex[type2]#number associated with that room type
            s = float(Matrix[index1][index2])
            if (s !=0):
                roomdistinv =  rs.Distance(p,p2) / s
                roomdist = 1 / roomdistinv
                score = score + roomdist
                #print("i:", i, " j:", j, " roomdistinv:", roomdistinv, " roomdist:", roomdist, " score:", score)



    print("old best", bestScore, "new try", score)
    if (score > bestScore):
        bestScore = score
        bestList = roomlisttemp
        if (drawBetterLists):
            sc.doc.Objects.Clear()
            drawList(roomlisttemp)
            rs.GetString("The new version is better!")
        else: print("The new version is better")
    else:
        if (drawWorseLists):
            sc.doc.Objects.Clear()
            drawList(roomlisttemp)
            rs.GetString("The new version isn't better")
        else: print("The new version isn't better")

drawList(bestList)    


