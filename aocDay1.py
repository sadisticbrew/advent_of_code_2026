from collections import Counter

def calcAnswer(arr):
    ans = 1
    for i in arr:
        ans *= i
    return ans

with open("input_day1", "r") as f:
    nums = list(map(int, [line.rstrip("\n") for line in f.readlines()]))
    numCnt = dict(Counter(nums))
    sortedNumCnt = sorted(numCnt, key= lambda x: numCnt[x], reverse=True)
    top3 = sortedNumCnt[:3]
    least3 = sortedNumCnt[-2:]
    print(calcAnswer(top3))
    print(calcAnswer(least3))
