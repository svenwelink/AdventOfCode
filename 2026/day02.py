import utils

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

def RunPartOne(program=program):
    CurrentPoint, DistanceTraveled = "r", 0

    for pos in range(len(program)):
        NextPoint = program[pos]
        DistanceTraveled += DistanceNextPoint(CurrentPoint, NextPoint)
        CurrentPoint = NextPoint
    return DistanceTraveled

print(RunPartOne())