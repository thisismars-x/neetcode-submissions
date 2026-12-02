class Solution:
    def countSeniors(self, details: List[str]) -> int:
        return len(list(int(x[11:13]) for x in details if int(x[11:13]) > 60))