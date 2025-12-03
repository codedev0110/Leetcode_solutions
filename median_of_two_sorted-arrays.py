class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        
        m, n = len(nums1), len(nums2)
        total = m + n
        mid = total // 2
        i = j = 0  # İndekslər
        merged = []

        while i + j <= mid:
            if i < m and (j >= n or nums1[i] < nums2[j]):
                merged.append(nums1[i])
                i += 1
            else:
                merged.append(nums2[j])
                j += 1

        if total % 2 == 1:
            return float(merged[-1])
        else:
            return (merged[-1] + merged[-2]) / 2

    

        