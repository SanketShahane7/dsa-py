class Solution:
    from typing import List
    
    def sortedSquares(self, arr: List[int]) -> List[int]:
        arrLen = len(arr)
        pos = []
        neg = []
        
        #--- Seperate the positives and negative
        for el in arr:
            if el < 0:
                neg.append(el)
            else:
                pos.append(el)
            
        #--- Only positives
        if len(neg) == 0:
            return [x * x for x in pos]
        #--- Only negatives
        if len(pos) == 0:
            return [x * x for x in neg][::-1]
        
        #--- Both are present then merge both array
        pos = [x * x for x in pos]
        neg = [x * x for x in neg][::-1]
        posLen, negLen = len(pos), len(neg)
        i = j = 0
        res = []
        
        while i < posLen and j < negLen:
            if neg[j] <= pos[i]:
                res.append(neg[j])
                j += 1
            else:
                res.append(pos[i])
                i += 1
            
        while i < posLen:
            res.append(pos[i])
            i += 1
        while j < negLen:
            res.append(neg[j])
            j += 1
        
        return res
    
    
# arr = [-6, -4, -1, 0, 3, 7, 9]
# arr = [2, 5, 8, 13]
arr = [-15, -13, -4, -1]

sol = Solution()
resp = sol.sortedSquares(arr)
print("Result of the square array is below \n")
print(resp)