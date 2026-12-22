class Solution(object):
    def countRangeSum(self, nums, lower, upper):
        """
        :type nums: List[int]
        :type lower: int
        :type upper: int
        :rtype: int
        """
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)
        def mergesort(arr):
            if len(arr) <= 1:
                return 0
            mid = len(arr)//2
            left = arr[:mid]
            right = arr[mid:]
            count = mergesort(left) + mergesort(right)
            j = k = 0
            for num in left:
                while j < len(right) and right[j] - num < lower:
                    j += 1
                while k < len(right) and right[k] - num <= upper:
                    k += 1
                count += (k - j)
            arr[:] = sorted(left + right)
            return count
        return mergesort(prefix)
        