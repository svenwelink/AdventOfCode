import utils
from itertools import product

data =  [x.strip('[]') for x in utils.importData("data/day05.txt")[0].split(" ")]

def EvaluateButton(value:int, button):
    if button == 'bksp':
        return RunBackspace(value)
    elif button == 'oct':
        return RunOtherNumberSystemRepresentation(value)
    elif button in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
        return int(str(value) + button)
    elif button[0] in ['/', '*']:
        return int(eval(str(value) + button))
    else : # '->'
        return int(str(value).replace(button[0], button[-1]))

def RunBackspace(value:int):
    StringValue = str(value)
    if len(StringValue) == 1:
        return 0
    return int(StringValue[:-1])

def RunOtherNumberSystemRepresentation(value:int, numberalSystem=8):
    if value == 0:
        return value
    result = '' 
    while value > 0:
        result = str(value % numberalSystem) + result
        value = value // numberalSystem
    return int(result)

def GetButtonInstructions(buttons:list, repeat:int):
    return [x.replace("'", '').split(', ') for x in [str(item).strip('()') for item in product(buttons, repeat=repeat)]]

def RunPartOne(data):
    InstructionList, ResultList = GetButtonInstructions(data, 3), []
    for instrucion in InstructionList:
        value = 0
        for button in instrucion:
            value = EvaluateButton(value, button)

        if value not in ResultList:
            ResultList.append(value)
    return sum(ResultList)

print(RunPartOne(data))

# bfs solution
def RunPartTwo(data):
    Results, StartingPoints = [], [0]
    while len(StartingPoints) > 0:
        NextStartingPoints = []

        for point in StartingPoints:
            for instruction in data:
                PossibleValue = EvaluateButton(point, instruction)
                if PossibleValue < 10000 and PossibleValue not in Results and PossibleValue not in StartingPoints and PossibleValue not in NextStartingPoints:
                    NextStartingPoints.append(PossibleValue)

        for point in StartingPoints:
            Results.append(point)
        StartingPoints = NextStartingPoints

    return sum(Results)

print(RunPartTwo(data))