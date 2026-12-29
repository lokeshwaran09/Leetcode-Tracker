# Last updated: 12/29/2026, 10:14:18 AM
1class Solution(object):
2    def removeDuplicates(self, nums):
3        nums[:] = sorted(set(nums))
4        return len(nums)      