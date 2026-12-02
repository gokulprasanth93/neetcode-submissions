class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sum_list = sum(nums)
        n = len(nums)
        value = (n*(n+1))//2
        result = value - sum_list
        return result
        