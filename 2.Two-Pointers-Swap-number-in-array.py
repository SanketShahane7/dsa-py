# --- Segregate the 0 to left side and 1 to right side of given array

class Solution:
    def segregate0and1(self, arr):
        # code here
        left = 0                                                #--- Set Left variable to zero
        right = len(arr) - 1                                    #--- Set Right variable to length of array
        while left < right:                                     #--- Put condition: variable Left should be less than Right
            if arr[left] == 0 and arr[right] == 0:              #--- If: Left element and right element is equal to Zero (0)
                left += 1                                       #----- Increase Left with 1
            elif arr[left] == 1 and arr[right] == 1:            #--- If: Left element and right element is equal to One (1)
                right -= 1                                      #----- Increase Right with 1
            elif arr[left] == 1 and arr[right] == 0:            #--- If: Left element is 1 and right is 0 (this is invalid for our output)
                arr[left], arr[right] = arr[right], arr[left]   #----- interchange them with their positions    
            else:                                               #--- Else: Left is 0 and Right is 1 (this is the valid condition) 
                left += 1                                       #----- Increase both Left and Right
                right -= 1
        return arr                                              #--- Return the array


arr = [0, 1, 0, 1, 0, 0, 1, 1, 1, 0]
# arr = [1, 1, 1]
sol = Solution()
result = sol.segregate0and1(arr)
print("Result array is: ", result)
