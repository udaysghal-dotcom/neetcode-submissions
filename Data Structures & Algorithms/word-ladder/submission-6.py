class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if endWord not in wordList:
            return 0

        # create dictionary with every possible regex match
        word_map = defaultdict(list)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i] + "*" + word[i+1:]
                word_map[pattern].append(word)
        
        q = collections.deque()
        q.append((beginWord, 1))
        visited = set()
        visited.add(beginWord)

        def bfs():
            while q:
                word, step = q.popleft()
                visited.add(word)
                for i in range(len(word)):
                    pattern = word[:i] + "*" + word[i+1:]

                    for w in word_map[pattern]:
                        if w in visited:
                            continue
                        if w == endWord:
                            return step + 1
                            
                        q.append((w, step+1))
            
            return 0

        return bfs()
