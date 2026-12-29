# Last updated: 12/29/2026, 10:11:46 AM
1class Solution(object):
2    def merge(self, nums1, m, nums2, n):
3        nums1[m:] = nums2
4        nums1.sort()