# ----  Find the unique element from the given array 

class Solution:
    def deleteDuplicates(self, arr):
        # code here
        o = 0                           # --- Set the Offset to zero
        c = 1                           # --- Set the Checker on first places
        unique = 1                      # --- Set Unique counter to 1
        # final_arr = []
        # final_arr.append(arr[0])
        l = len(arr) - 1                # --- Get array length
        while (c <= l):                 # --- Put condition on Checker -> should be less than or equal to length of array
            if arr[c] == arr[c - 1]:    # --- If -> verify whether Checker is equal to previous element
                c += 1                  # --- Yes => then increase the Checker and continue while loop
                continue
            else:                       # --- Else -> Checker is not equal to next element
                                        # --- Put that element (Checker element) to next element of array
                arr[o + 1] = arr[c]
                o += 1                  # --- Increase the Offset by 1
                # final_arr.append(arr[o])
                unique += 1             # --- Increase the Unique by 1
                c += 1                  # --- Increase the Checker by 1 and continue while loop
                continue
        return unique                   # --- Once while loop is completed, return the Unique variable


nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
sol = Solution()
result = sol.deleteDuplicates(nums)
# print("The final output of the array is ", result, " of length ", len(result))
print("The unique values i n given array are ", result)
