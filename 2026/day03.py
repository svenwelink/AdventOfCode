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

def GetPossibleNextCornersClockWise():
    # Slim maken door niet te ver te kijken, Diagonale lijn denkbaar toevoegen.
    return 

def GetDeltaDistance(PointOne:list, PointTwo:list):
    return

def CheckIfCornerPointExist(PointToCheck:list):
    if 1==1:
        return True
    return False

def CheckIfSquareExists(PointThree:list, PointFour:list):
    if CheckIfCornerPointExist(PointThree):
        if CheckIfCornerPointExist(PointFour):
            return True
    return False

print(GetCornerIds(test))
