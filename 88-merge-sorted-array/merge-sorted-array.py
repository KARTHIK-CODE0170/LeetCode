class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        k = m + n -1
        # print(k)
        i,j = m - 1, n - 1
        # if m == 0:
        #     nums1 = nums2.copy()
        #     return
        while i >= 0 and j >= 0:
            if nums1[i] <= nums2[j]:
                nums1[k] = nums2[j]
                j -= 1
            else:
                nums1[k] = nums1[i]
                i -= 1
            k -= 1
        while j >= 0 and k >= 0:
            nums1[k] = nums2[j]
            j-= 1
            k-=1



        