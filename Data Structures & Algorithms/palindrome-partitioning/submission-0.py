class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        def dfs(i, lst):
            if i >= len(s):
                res.append(lst.copy())
                return
            for j in range(i, len(s)):
                substring = s[i:j+1]
                if substring == substring[::-1]:
                    lst.append(substring)
                    dfs(j+1, lst)
                    lst.pop()
        dfs(0, [])
        return res
        