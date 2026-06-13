# Day-3 | Move Zeroes to End
# Approach: 2 Pointer | Time: O(n) Space: O(1)
# Logic: Non-zero elements ko aage laao, baaki zero

class Solution:
    def moveZeroes(self, nums):
        left = 0 # left points to position where next non-zero should go

        # Step 1: Saare non-zero left side le aao
        for right in range(len(nums)):
            if nums[right]!= 0:
                nums[left], nums[right] = nums[right], nums[left]
                left += 1

        # Step 2: Baaki bacha sab zero hi hoga automatically
        return nums

# Test: [0,1,0,3,12] → [1,3,12,0,0]
#Day-3 | Find Largest and Smallest Element in Array
# Approach: Single Traversal | Time: O(n) Space: O(1)
# Logic: Ek baar loop ghuma ke min-max dono nikaal do

class Solution:
    def getMinMax(self, arr):
        n = len(arr)

        # Edge case: Empty array
        if n == 0:
            return -1, -1

        # Shuru mein first element ko min aur max maan lo
        min_val = arr[0]
        max_val = arr[0]

        # Baaki array traverse karo
        for i in range(1, n):
            if arr[i] < min_val:
                min_val = arr[i] # Naya minimum mila
            if arr[i] > max_val:
                max_val = arr[i] # Naya maximum mila

        return min_val, max_val

# Test: [3, 5, 4, 1, 9] → (1, 9)
# Test: [22] → (22, 22)
