class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        maps = {
            2: "abc",
            3: "def",
            4: "ghi",
            5: "jkl",
            6: "mno",
            7: "pqrs",
            8: "tuv",
            9: "wxyz"
        }

        res = []

        def _combs(i: int, ls: list[str]):

            if i == len(digits):
                # if d == len( maps[int(digits[i])] ):
                res.append(ls.copy()) 
                return

            for digit in maps[int(digits[i])]:
                ls.append(digit)
                _combs(i + 1, ls)
                ls.pop()

        _combs(0, [])
        return  [ ''.join(x) for x in res ]