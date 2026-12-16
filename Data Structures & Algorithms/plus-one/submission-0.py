class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        stringified = "".join(map(str, digits))
        print(stringified)
        num = int(stringified)
        num += 1
        output = list(str(num))
        return output
        