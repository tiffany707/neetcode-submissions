class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        total = len(nums1) + len(nums2)
        if total % 2 == 1:
            half = total // 2 + 1
        else:
            half = total // 2

        A, B = nums1, nums2

        #A is always smaller
        if len(B) < len(A):
            A, B = B, A

        l, r = 0, len(A)

        while l <= r:
            i = (l + r) // 2
            j = half - i

            l1 = A[i - 1] if i > 0 else float("-Inf")
            l2 = B[j - 1] if j > 0 else float("-Inf")

            r1 = A[i] if i < len(A) else float("Inf")
            r2 = B[j] if j < len(B) else float("Inf")

            if l1 <= r2 and l2 <= r1:
                break
            elif l1 > r2:
                r = i - 1
            else:
                l = i + 1
       
        
        if total % 2 == 1:
            return l1 if l1 > l2 else l2
        else:
            return round((max(l1, l2) + min(r1, r2))/2, 1)

