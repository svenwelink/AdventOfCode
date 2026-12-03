import utils

test =  [x.strip() for x in utils.importData("data/test.txt")]
data =  [x.strip() for x in utils.importData("data/day03.txt")]

def GetCornerIds(data:list):
    CornerIds = [[i for i, x in enumerate(row) if x == "#"] for row in data]
    return CornerIds

def GetPairs(CornerPoints:list):
    pairs = [[CornerPoints[x],CornerPoints[y]] for x in range(len(CornerPoints)) for y in range(x+1, len(CornerPoints))]
    return pairs

def CheckIfSquareExists(data, pair, RowId):
    HorizontalDistance = pair[1] - pair[0]
    if RowId + HorizontalDistance < len(data):
        if pair in data[RowId + HorizontalDistance]:
            return True
    return False

def RunPartOne(data, SquareCounter = 0):
    DataPairs = [GetPairs(row) for row in GetCornerIds(data)]
    for RowId in range(len(data)):
        for pair in DataPairs[RowId]:
            if CheckIfSquareExists(DataPairs, pair, RowId):
                SquareCounter += 1
    return(SquareCounter)

print(RunPartOne(data))

def GetPossibleNextCornersClockWise(RowId, ColId, CornerPoints):
    CornersToCheck = []
    for RowX in range(RowId, len(CornerPoints)):
        for ColX in CornerPoints[RowX]:
            if ColX > ColId:
                CornersToCheck.append([RowX, ColX])
    return CornersToCheck

def GetOtherTwoPoints(PointOne:list, PointTwo:list):
    DeltaX = PointTwo[0] - PointOne[0]
    DeltaY = PointTwo[1] - PointOne[1]
    PointThree = [PointTwo[0] + DeltaY, PointTwo[1] - DeltaX]
    PointFour = [PointOne[0] + DeltaY,  PointOne[1] - DeltaX ]
    return PointThree, PointFour

def CheckIfPointsValid(PointX:list, nrows:int, ncols:int):
    if PointX[0] < 0 or PointX[1] < 0: 
        return False
    if PointX[0] >= nrows or PointX[1] >= ncols:
        return False
    return True

def CheckIfCornerPointExist(PointToCheck:list, nrows:int, ncols:int, CornerIds):
    if CheckIfPointsValid(PointToCheck, nrows, ncols):
        if PointToCheck[1] in CornerIds[PointToCheck[0]]:
            return True
    return False

def CheckIfSquareExists(FirstCorner:list, SecondCorner:list, CornerIds:list, MaxRowId:int, MaxRowLength:int):
    PointThree, PointFour = GetOtherTwoPoints(FirstCorner, SecondCorner)
    if CheckIfCornerPointExist(PointThree, MaxRowLength, MaxRowId, CornerIds):
        if CheckIfCornerPointExist(PointFour, MaxRowLength, MaxRowId, CornerIds):
            return True
    return False

def RunPartTwo(data, SquareCounter = 0):
    CornerIds = GetCornerIds(data)
    MaxRowId, MaxRowLength = len(data), len(data[0])
    for RowId in range(len(data)):
        for ColId in CornerIds[RowId]:
            PossibleSecondCorners = GetPossibleNextCornersClockWise(RowId, ColId, CornerIds)
            for SecondCorner in PossibleSecondCorners:
                if CheckIfSquareExists(FirstCorner=[RowId, ColId], SecondCorner=SecondCorner, CornerIds=CornerIds, MaxRowId=MaxRowId, MaxRowLength=MaxRowLength):
                    SquareCounter += 1
    return SquareCounter

print(RunPartTwo(data))