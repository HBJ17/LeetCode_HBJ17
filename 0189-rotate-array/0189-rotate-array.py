class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        def reverse(nums,left,right):
            while(left < right):
                temp = nums[left]
                nums[left] = nums[right]
                nums[right] = temp

                left+=1
                right-=1
        
        k = k %len(nums)
        reverse(nums,0,len(nums)-1)
        reverse(nums,0,k-1)
        reverse(nums,k,len(nums)-1)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna