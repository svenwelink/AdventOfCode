import utils
import re

test =  [x.strip() for x in utils.importData("data/test.txt")]
data =  [x.strip() for x in utils.importData("data/day04.txt")]

def TrySolution(code:str, length:int):
    CodeKey = code[0:length]
    for StepId in range(length, len(code), length):
        CodeToCheck = code[StepId:StepId+length]
        if '.' in CodeKey and len(CodeToCheck) == len(CodeKey):
            CodeKey = UpdateWildcardInCode(CodeKey, CodeToCheck)

        if not FindMatchRegex(CodeKey, CodeToCheck):
            return False
    return True

def FindMatchRegex(CodeKey:str, CodeToSearch:str):
    if len(CodeKey) == len(CodeToSearch):
        if len(re.findall(CodeToSearch, CodeKey)) == 1:
            return True
        else:
            return False
    else: 
        SubstringCodeKey, CodeToSearch = UpdateCodesForLastStringPart(CodeKey, CodeToSearch)
        return FindMatchRegex(CodeToSearch, SubstringCodeKey)

def UpdateCodesForLastStringPart(CodeKey:str, CodeToSearch:str):
    SubstringCodeKey = CodeKey[0:len(CodeToSearch)]
    CodeToSearch = UpdateWildcardInCode(CodeToSearch, SubstringCodeKey)
    CodeToSearch = UpdateWildcardInCode(CodeToSearch, '-' * len(CodeToSearch))
    return SubstringCodeKey, CodeToSearch

def UpdateWildcardInCode(CodeOne:str, CodeTwo:str):
    CodeOne = list(CodeOne)
    for i in range(len(CodeOne)):
        if CodeOne[i] == '.':
            CodeOne[i] = CodeTwo[i]
    CodeOneString = ''.join(CodeOne)
    return CodeOneString

def FindLowestRepeatedSequence(code:str):
    for i in range(1, len(code) + 1):
        if TrySolution(code, i):
            return i

def RunPartOne(data, TotalSum=0):
    for row in data:
        RowRegexFriendly = row.replace('?', '.')
        TotalSum += FindLowestRepeatedSequence(RowRegexFriendly)
    return TotalSum

print(RunPartOne(data))

def CreateBigString(StringList:list):
    LongString = StringList[0]
    for i in range(1, len(StringList)):
        LongString += StringList[i]
    return LongString

def RunPartTwo(data):
    return RunPartOne([CreateBigString(data)])

print(RunPartTwo(data))