import utils
import fnmatch

test =  [x.strip() for x in utils.importData("data/test.txt")]
data =  [x.strip() for x in utils.importData("data/day04.txt")]

def TrySolution(code:str, length:int):
    CodeToCheck = code[0:length]
    for StepId in range(length, len(code), length):
        PartTwoToCheck = code[StepId:StepId+length]
        if '?' in CodeToCheck and len(CodeToCheck) == len(PartTwoToCheck):
            CodeToCheck = UpdateWildcardInCode(CodeToCheck, PartTwoToCheck)
    
        if len(fnmatch.filter([PartTwoToCheck], CodeToCheck)) != 1:
            if len(PartTwoToCheck) < len(CodeToCheck):
                if len(fnmatch.filter([PartTwoToCheck], CodeToCheck[0:len(PartTwoToCheck)])) == 1:
                    return True
            else: 
                return False
    return True

def UpdateWildcardInCode(CodeOne:str, CodeTwo:str):
    CodeOne = list(CodeOne)
    for i in range(len(CodeOne)):
        if CodeOne[i] == '?':
            CodeOne[i] = CodeTwo[i]
    CodeOneString = ''.join(CodeOne)
    return CodeOneString

def FindLowestRepeatedSequence(code:str):
    for i in range(1, len(code) + 1):
        if TrySolution(code, i):
            return i

def RunPartOne(data, TotalSum=0):
    for row in data:
        print(FindLowestRepeatedSequence(row))
        TotalSum += FindLowestRepeatedSequence(row)
    return TotalSum

FindLowestRepeatedSequence(test[4])
print(RunPartOne(test))
