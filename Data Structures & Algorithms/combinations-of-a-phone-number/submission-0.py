class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        map = {2: 'abc', 3: 'def', 4: 'ghi', 5: 'jkl', 6: 'mno', 7: 'pqrs', 8: 'tuv', 9: 'wxyz'}
        res = []
        input = [map[int(num)] for num in digits]
        if not digits:
            return []
        def dfs(i, lst):
            if i == len(digits):
                res.append("".join(lst))
                return
            for letter in input[i]:
                lst.append(letter)
                dfs(i+1, lst)
                lst.pop()
        dfs(0, [])
        return res

        