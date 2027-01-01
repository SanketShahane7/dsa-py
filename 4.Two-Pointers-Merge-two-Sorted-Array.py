# --- Merge the 2 arrays in single sorted array

class Solution:
    def mergeTwoArray(self, arr1, arr2):
        # code here
        i = 0
        j = 0
        a1len = len(arr1)
        a2len = len(arr2)
        finalArr = []
        while (i < a1len and j < a2len):            #--- Put condition for array 1 and 2 length sould be less than i and j
            if (arr1[i] < arr2[j]):                 #--- IF: arr1 i'th element is smaller
                finalArr.append(arr1[i])            #----- add that element in finalArray
                i += 1                              #--- Increase i by 1
            else:                                   #--- ELSE: arr2 j'th element is smaller
                finalArr.append(arr2[j])            #----- add that element in finalArray
                j += 1                              #--- Increase j by 1
        
        while (i < a1len):                          #--- Put condition for array 1 length
            finalArr.append(arr1[i])                #--- Add i'th element in finalArray
            i += 1                                  #--- Increase i by 1
        while (j < a2len):                          #--- Put condition for array 1 length
            finalArr.append(arr2[j])                #--- Add j'th element in finalArray
            j += 1                                  #--- Increase j by 1
        
        return finalArr                             #--- return finalArray


arr1 = [1, 3, 5, 7, 9]
arr2 = [2, 4, 6, 8]
sol = Solution()
result = sol.mergeTwoArray(arr1, arr2)
print("The final array will be as follows: ", result)
