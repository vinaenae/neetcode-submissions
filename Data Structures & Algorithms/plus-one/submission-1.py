class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # stringified = "".join(map(str, digits))
        # print(stringified)
        # num = int(stringified)
        # num += 1
        # output = list(str(num))
        # return output
        for i in range(len(digits)-1, -1, -1):
            if digits[i] != 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits