class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text1) >= len(text2):
            longest_word = text1
            smallest_word = text2
        else:
            longest_word = text2
            smallest_word = text1
        cols = len(smallest_word)
        rows = len(longest_word)
        memo = {}
        def dfs(r, c):
            if r == rows or c == cols:
                return 0
                            
            if (r, c) in memo:
                return memo[(r, c)]

            if longest_word[r] == smallest_word[c]:
                memo[(r, c)] = 1 + dfs(r + 1, c + 1)
            else: 
                memo[(r, c)] = max(dfs(r + 1, c), dfs(r, c + 1))
            return memo[(r, c)]
        return dfs(0, 0)

            
        