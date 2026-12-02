import utils
from math import prod

test = utils.importData("data/test.txt")
input = utils.importData("data/day01.txt")

def GetIntergerList(dirtyList):
    return [int(x.strip()) for x in dirtyList]

def GetMostCommonItemFromList(lst):
    return max(set(lst), key=lst.count)

def GetXMostCommenItems(lst, iterations:int = 1):
    items = []
    for iter in range(iterations):
        MostCommonItem = (GetMostCommonItemFromList(lst))
        lst = [x for x in lst if x != MostCommonItem]
        items.append(MostCommonItem)
        
    return items

def RunPartOne(data):
    lst = GetIntergerList(data)
    items = GetXMostCommenItems(lst, iterations=3)
    return prod(items)

print(RunPartOne(input))
