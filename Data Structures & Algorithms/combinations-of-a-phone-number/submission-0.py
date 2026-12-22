class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        keyLetterMap = {
                "2": ["a","b","c"],
                "3": ["d","e","f"],
                "4": ["g", "h","i"],
                "5": ["j","k","l"],
                "6": ["m","n","o"],
                "7": ["p","q","r","s"],
                "8": ["t","u","v"],
                "9": ["w","x","y","z"]
        }
        res = []
        subset = []
        if digits == "":
            return res
        letters = []
        for digit in digits:
            letters.append(keyLetterMap[digit])
        def backtracking(i):
            if len(subset) == len(digits):
                res.append("".join(subset.copy()))
                return
            for j in range(len(letters[i])):
                subset.append(letters[i][j])
                backtracking(i + 1)
                subset.pop()
        
        backtracking(0)
        return res
