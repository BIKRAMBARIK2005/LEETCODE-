class Solution(object):
    def longestIncreasingPath(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: int
        """
        if not matrix or not matrix[0]:
            return 0
        rows = len(matrix)
        cols = len(matrix[0])
        memo = {}
        def dfs(r, c, prev_val):
            if (r < 0 or r >= rows or c < 0 or c >= cols or matrix[r][c] <= prev_val):
                return 0
            if (r, c) in memo:
                return memo[(r, c)]
            curr_val = matrix[r][c]
            res = 1
            res = max(res, 1 + dfs(r + 1, c, curr_val))
            res = max(res, 1 + dfs(r - 1, c, curr_val))
            res = max(res, 1 + dfs(r, c + 1, curr_val))
            res = max(res, 1 + dfs(r, c - 1, curr_val))
            memo[(r , c)] = res
            return res
        longest = 0
        for r in range(rows):
            for c in range(cols):
                longest = max(longest, dfs(r, c, float('-inf')))
        return longest
        