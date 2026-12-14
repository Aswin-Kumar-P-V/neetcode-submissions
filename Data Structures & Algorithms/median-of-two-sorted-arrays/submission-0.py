class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #B= 1, 2, 3, 4, 5, 6,7, 8, 
        #A = 1, 2, 3, 5 # 2
        A, B = nums1, nums2
        if len(B) < len(A):
            A, B = B, A
        total = len(A) + len(B) #12
        half = total // 2 # 6
        l, r = 0, len(A) - 1
        while True:
            i = l + (r - l) // 2 # Mid of A
            j = half - i - 2
            Amid = A[i] if i >= 0 else float("-inf")
            Bmid = B[j] if j >= 0 else float("-inf")
            Aright = A[i + 1] if i+1 < len(A) else float("inf")
            Bright = B[j + 1] if j+1 < len(B) else float("inf")

            if Amid <= Bright and Bmid <= Aright:
                if total % 2 != 0:
                    return min(Aright, Bright)
                else:
                    return (max(Amid, Bmid) + min(Aright, Bright)) / 2
            elif Bmid > Aright:
                l = i + 1
            else:
                r = i - 1




        