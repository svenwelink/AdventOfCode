import utils
from collections import Counter

program =  utils.importData("data/day02.txt")[0]
waypoints = {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6}

def DistanceNextPoint(CurrentPoint:str, NextPoint:str):
    if CurrentPoint == NextPoint:
        return len(waypoints)
    
    PositionCurrentPoint, PositionNextPoint = waypoints[CurrentPoint], waypoints[NextPoint]
    if PositionCurrentPoint < PositionNextPoint:
        return PositionNextPoint - PositionCurrentPoint 
    else: 
        return len(waypoints) - (PositionCurrentPoint - PositionNextPoint)

def RunPartOne(program:str=program):
    CurrentPoint, DistanceTraveled = "r", 0

    for pos in range(len(program)):
        NextPoint = program[pos]
        DistanceTraveled += DistanceNextPoint(CurrentPoint, NextPoint)
        CurrentPoint = NextPoint
    return DistanceTraveled

print(RunPartOne())

def GetBestNewPoint(CurrentPoint, PosiblePoints):
    BestPoint, BestDistance = 'z', -1
    for PointX in PosiblePoints:
        DistanceX = DistanceNextPoint(CurrentPoint, PointX)
        if DistanceX > BestDistance:
            BestPoint, BestDistance = PointX, DistanceX
    return BestPoint

def RunPartTwo(program:str=program):
    CurrentPoint, DistanceTraveled, CounterList  = "r", 0, Counter(program)
    while len(CounterList) > 1:
        # CurrenPoints
        DistanceTraveled += (CounterList[CurrentPoint] * len(waypoints))
        CounterList.pop(CurrentPoint)

        # Move to nextpoint
        NewPoint = GetBestNewPoint(CurrentPoint, list(CounterList.keys()))
        DistanceTraveled += DistanceNextPoint(CurrentPoint, NewPoint)
        CurrentPoint = NewPoint
        CounterList[CurrentPoint] -= 1

    # Last point
    DistanceTraveled += (CounterList[CurrentPoint] * len(waypoints))

    return DistanceTraveled

print(RunPartTwo())