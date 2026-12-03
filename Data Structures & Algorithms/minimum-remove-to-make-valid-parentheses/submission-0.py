class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        l = 0
        n = len(s)

        visited_closed = set()
        res = []
        while l < n:
            if s[l] not in ('(', ')'):
                res.append(s[l])
            else:
                if s[l] == '(':
                    r = l + 1
                    found = False
                    while r < n:
                        if s[r] == ')' and r not in visited_closed:
                            visited_closed.add(r)
                            found = True
                            break

                        r += 1

                    if found:
                        res.append(s[l])
                    else:
                        pass # remove this paren

                elif s[l] == ')':
                    if l in visited_closed:
                        res.append(s[l])
                    else:
                        pass # remove paren

            l += 1

        return ''.join(res)