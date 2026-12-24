class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        words = set(wordList)
        if endWord not in words:
            return []
        words.discard(beginWord)

        parents = defaultdict(list)
        level = {beginWord}

        while level and endWord not in level:
            next_level = set()
            for word in level:
                for i in range(len(word)):
                    for c in ascii_lowercase:
                        candidate = word[:i] + c + word[i + 1:]
                        if candidate in words:
                            next_level.add(candidate)
                            parents[candidate].append(word)
            words -= next_level
            level = next_level

        result = []
        path = [endWord]

        def dfs(word: str) -> None:
            if word == beginWord:
                result.append(path[::-1])
                return
            for parent in parents[word]:
                path.append(parent)
                dfs(parent)
                path.pop()

        if level:
            dfs(endWord)
        return result
