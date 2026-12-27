class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        words = set(wordList)
        if endWord not in words:
            return 0
        
        from collections import deque
        d = deque([ [beginWord, 1] ])

        while d:
            node, dist = d.popleft()
            if node == endWord:
                return dist

            from string import ascii_lowercase as chars
            for i in range(len(node)):
                for char in chars:
                    tmp_word = node[:i] + char + node[i + 1:]
                    if tmp_word in words:
                        words.remove(tmp_word)
                        d.append( [tmp_word, dist + 1] )

        return 0